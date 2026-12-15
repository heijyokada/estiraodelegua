# Servidor local SEM cache: python serve.py  (porta 8765)
# + POST /api/grafico: PDF, AI, EPS e TIFF viram SVG/PNG para 'Meus gráficos'
# + POST /api/pdf-camadas: imprime cada camada em VETOR com o Edge (sem janela) e monta um PDF
#   com camadas nomeadas (Optional Content), que o Illustrator abre como camadas.
import http.server, socketserver, sys, os, json, tempfile, subprocess, shutil, pathlib

def navegador():
    c = [r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
         r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
         r'C:\Program Files\Google\Chrome\Application\chrome.exe',
         r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
         os.path.expandvars(r'%LOCALAPPDATA%\Google\Chrome\Application\chrome.exe')]
    for x in c:
        if os.path.exists(x): return x
    return shutil.which('msedge') or shutil.which('chrome') or shutil.which('chromium')

def pdf_camadas(req):
    import pymupdf
    tmp = tempfile.mkdtemp(prefix='bnp_pdf_')
    try:
        html = os.path.join(tmp, 'camadas.html'); out = os.path.join(tmp, 'camadas.pdf')
        open(html, 'w', encoding='utf-8').write(req['html'])
        nav = navegador()
        if not nav: raise RuntimeError('Edge/Chrome não encontrado')
        subprocess.run([nav, '--headless', '--disable-gpu', '--no-first-run', '--no-default-browser-check',
                        '--user-data-dir=' + os.path.join(tmp, 'perfil'), '--no-pdf-header-footer',
                        '--virtual-time-budget=8000', '--run-all-compositor-stages-before-draw',
                        '--print-to-pdf=' + out, pathlib.Path(html).as_uri()],
                       timeout=240, capture_output=True)
        if not os.path.exists(out): raise RuntimeError('o navegador não gerou o PDF')
        src = pymupdf.open(out); dst = pymupdf.open(); ocg = {}; k = 0
        for pg in req['paginas']:
            w, h = pg['wi'] * 72, pg['hi'] * 72
            page = dst.new_page(width=w, height=h)
            for nome in pg['camadas']:          # de baixo para cima
                if nome not in ocg: ocg[nome] = dst.add_ocg(nome, on=True)
                if k < len(src): page.show_pdf_page(page.rect, src, k, oc=ocg[nome])
                k += 1
        # painel de camadas: de cima para baixo (como no Illustrator/Acrobat)
        try: dst.set_layer(-1, on=list(ocg.values()), order=list(reversed(list(ocg.values()))))
        except Exception: pass
        dst.set_metadata({'title': req.get('nome', 'BNP'), 'creator': 'Key Visual BNP', 'producer': 'Key Visual BNP'})
        b = dst.tobytes(garbage=3, deflate=True)
        return b
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def ghostscript():
    import glob
    for n in ('gswin64c', 'gswin32c', 'gs'):
        x = shutil.which(n)
        if x: return x
    for x in sorted(glob.glob(r'C:\Program Files*\gs\*\bin\gswin*c.exe'), reverse=True):
        return x
    return None

def eps_previa(b):
    # EPS do Windows/Illustrator costuma trazer uma prévia TIFF no cabeçalho binário
    import struct, io
    if b[:4] != b'\xc5\xd0\xd3\xc6': return None
    off, n = struct.unpack('<II', b[20:28])
    if not off or not n: return None
    from PIL import Image
    return Image.open(io.BytesIO(b[off:off + n]))

def grafico(nome, b):
    """converte PDF, AI, EPS/PS e TIFF para algo que o navegador desenha (SVG vetorial ou PNG)"""
    import pymupdf, base64, io
    ext = os.path.splitext(nome.lower())[1]
    def png(im):
        im = im.convert('RGBA'); k = min(1, 2400 / max(im.size))
        if k < 1: im = im.resize((round(im.width * k), round(im.height * k)))
        o = io.BytesIO(); im.save(o, 'PNG')
        return {'png': 'data:image/png;base64,' + base64.b64encode(o.getvalue()).decode(), 'w': im.width, 'h': im.height}
    if ext in ('.eps', '.ps'):
        gs = ghostscript()
        if gs:
            tmp = tempfile.mkdtemp(prefix='bnp_eps_')
            try:
                src = os.path.join(tmp, 'in' + ext); out = os.path.join(tmp, 'out.pdf')
                open(src, 'wb').write(b)
                subprocess.run([gs, '-q', '-dNOPAUSE', '-dBATCH', '-dSAFER', '-dEPSCrop', '-sDEVICE=pdfwrite', '-o', out, src], timeout=120, capture_output=True)
                if os.path.exists(out): b = open(out, 'rb').read(); ext = '.pdf'
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
        if ext != '.pdf':
            im = eps_previa(b)
            if im is not None:
                r = png(im); r['aviso'] = 'EPS entrou pela prévia (imagem). Para vetor, instale o Ghostscript ou salve como SVG/PDF.'; return r
            raise RuntimeError('EPS sem prévia: instale o Ghostscript (gratuito) ou salve o arquivo como SVG, PDF ou AI')
    if ext in ('.pdf', '.ai'):
        try: doc = pymupdf.open(stream=b, filetype='pdf')
        except Exception: raise RuntimeError('este AI não é compatível com PDF; no Illustrator salve com "Criar arquivo compatível com PDF" ou exporte SVG')
        pg = doc[0]; r = pg.rect
        try:
            bb = pymupdf.Rect()
            for d in pg.get_drawings(): bb |= d['rect']
            for blk in pg.get_text('dict')['blocks']: bb |= pymupdf.Rect(blk['bbox'])
            for im in pg.get_image_info(): bb |= pymupdf.Rect(im['bbox'])
            if not bb.is_empty and bb.width > 2 and bb.height > 2: pg.set_cropbox(bb & pg.mediabox)
        except Exception: pass
        svg = pg.get_svg_image(text_as_path=True)
        return {'svg': svg}
    from PIL import Image
    return png(Image.open(io.BytesIO(b)))

class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cache-Control','no-store, no-cache, must-revalidate, max-age=0')
        self.send_header('Pragma','no-cache'); self.send_header('Expires','0')
        super().end_headers()
    def send_header(self, k, v):
        if k in ('Last-Modified','ETag'): return
        super().send_header(k, v)
    def do_POST(self):
        if self.path.split('?')[0].endswith('/api/pdf-camadas'):
            try:
                req = json.loads(self.rfile.read(int(self.headers['Content-Length'])).decode('utf-8'))
                b = pdf_camadas(req)
                self.send_response(200); self.send_header('Content-Type','application/pdf'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
            except Exception as e:
                m = ('Erro ao gerar PDF: %s' % e).encode('utf-8')
                self.send_response(500); self.send_header('Content-Type','text/plain; charset=utf-8'); self.end_headers(); self.wfile.write(m)
            return
        if self.path.split('?')[0].endswith('/api/grafico'):
            from urllib.parse import unquote
            try:
                b = self.rfile.read(int(self.headers['Content-Length']))
                r = grafico(unquote(self.headers.get('X-Nome', 'arquivo')), b)
            except Exception as e:
                r = {'erro': str(e)}
            m = json.dumps(r).encode('utf-8')
            self.send_response(200); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Content-Length',str(len(m))); self.end_headers(); self.wfile.write(m)
            return
        self.send_response(404); self.end_headers()

socketserver.TCPServer.allow_reuse_address=True
class T(socketserver.ThreadingMixIn, socketserver.TCPServer): daemon_threads = True
with T(('',int(sys.argv[1]) if len(sys.argv)>1 else 8765),H) as s: s.serve_forever()
