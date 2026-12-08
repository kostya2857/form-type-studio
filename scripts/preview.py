"""Serve the site under its GitHub Pages project prefix for local checks."""
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
class Handler(SimpleHTTPRequestHandler):
 def do_GET(self):
  if self.path.startswith('/form-type-studio/'):
   self.path=self.path[len('/form-type-studio'):]
  super().do_GET()
print('Preview: http://localhost:8080/form-type-studio/',flush=True)
ThreadingHTTPServer(('127.0.0.1',8080),Handler).serve_forever()
