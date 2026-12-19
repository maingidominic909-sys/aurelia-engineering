"""Minimal static preview server with six-page route fallback. Run: python server.py"""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent

class SiteHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def do_GET(self):
        requested = self.translate_path(self.path.split('?', 1)[0])
        if not Path(requested).exists() and not Path(requested).suffix:
            self.path = '/index.html'
        return super().do_GET()

if __name__ == '__main__':
    print('Aurelia website preview at http://0.0.0.0:8000')
    ThreadingHTTPServer(('0.0.0.0', 8000), SiteHandler).serve_forever()
