"""Check static links, assets, semantics and GitHub Pages path portability."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
import re,subprocess
ROOT=Path(__file__).resolve().parents[1]
class Parser(HTMLParser):
 def __init__(self):super().__init__();self.links=[];self.h1=0;self.mains=0;self.ids=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='h1':self.h1+=1
  if tag=='main':self.mains+=1
  if 'id' in a:self.ids.append(a['id'])
  for k in ['href','src']:
   if k in a:self.links.append(a[k])
errors=[];pages=sorted(ROOT.glob('*.html'))
for path in pages:
 p=Parser();text=path.read_text('utf-8');p.feed(text)
 if p.h1!=1:errors.append(f'{path.name}: expected one h1, got {p.h1}')
 if p.mains!=1:errors.append(f'{path.name}: expected one main')
 if len(p.ids)!=len(set(p.ids)):errors.append(f'{path.name}: duplicate IDs')
 for url in p.links:
  parts=urlsplit(url)
  if parts.scheme:
   if 'tildacdn.com' in parts.netloc:errors.append(f'{path.name}: external Tilda asset {url}')
   continue
  if not parts.path:continue
  if parts.path.startswith('/'):errors.append(f'{path.name}: absolute site path {url}')
  if not (ROOT/unquote(parts.path)).is_file():errors.append(f'{path.name}: missing {url}')
 if re.search(r'<style>|<script>(?!\s*</script>)',text):errors.append(f'{path.name}: inline code instead of shared files')
 if re.search(r'учеб|для защиты',text,re.I):errors.append(f'{path.name}: outdated presentation wording')
if len(pages)<7:errors.append('Expected seven pages')
result=subprocess.run(['node','--check',str(ROOT/'script.js')],capture_output=True,text=True)
if result.returncode:errors.append(result.stderr)
if errors:raise SystemExit('\n'.join(errors))
print(f'PASS: {len(pages)} pages, internal links/assets, unique IDs, h1/main, portable paths, JS syntax.')
