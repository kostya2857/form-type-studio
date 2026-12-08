"""Convert the existing FORM TYPE sources to a buildless GitHub Pages site."""
import argparse,json,re,shutil
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source',type=Path,required=True,help='Folder with the original Tilda manifest and assets')
SOURCE=parser.parse_args().source.resolve()
mapping={'form-type':'index','form-studio':'studio','form-fonts':'fonts','form-volume':'volume','form-licenses':'licenses','form-checkout':'checkout','form-account':'account'}
manifest=json.loads((SOURCE/'tilda-manifest.json').read_text('utf-8'))
cdn=json.loads((SOURCE/'assets/cdn.json').read_text('utf-8'))
assetdir=ROOT/'assets';assetdir.mkdir(exist_ok=True)
for key in cdn:shutil.copy2(SOURCE/f'assets/letter-{key}.png',assetdir/f'letter-{key}.png')
for name in ['form-volume.glb','Form-Volume-A-demo.obj','form-volume-studio.blend','mesh.json']:
 shutil.copy2(SOURCE/'assets'/name,assetdir/name)
def transform(code):
 # Replace asset URLs before route slugs: /form-volume also occurs in filenames.
 for key,url in cdn.items():code=code.replace(url,'assets/letter-'+key+'.png')
 for slug,target in mapping.items():
  code=code.replace('/'+slug,target+'.html')
  code=code.replace('data-page="'+slug+'"','data-page="'+target+'"')
 code=code.replace("root.querySelectorAll('a[href^=\"/form-\"],a[href^=\"form-\"]')", "root.querySelectorAll('a[href*=\".html\"]')")
 code=code.replace("location.pathname.replace(/\\.html$/,'').endsWith(a.dataset.page)","(location.pathname.endsWith('/')?'index':location.pathname.split('/').pop().replace(/\\.html$/,'')).endsWith(a.dataset.page)")
 for a,b in {
  'Учебный проект.':'',
  'Условия ниже относятся к концепции учебного продукта.':'Сравните применение и масштаб лицензий.',
  'Учебная модель подписки. Реальные списания отключены.':'Демо подписки. Реальные списания отключены.',
  'Демонстрация покупки для защиты.':'Демонстрация покупки.',
  'учебными условиями лицензии':'условиями лицензии',
 }.items():code=code.replace(a,b)
 return code
styles=[];scripts=[];bodies=[]
for b in manifest['blocks']:
 code=transform(b['code'])
 for css in re.findall(r'<style>(.*?)</style>',code,re.S):
  if css not in styles:styles.append(css)
 for js in re.findall(r'<script>(.*?)</script>',code,re.S):
  if js not in scripts:scripts.append(js)
 bodies.append(re.sub(r'<(style|script)>.*?</\1>','',code,flags=re.S))
reset='''/* Shared page rules. Section styles preserve the original Tilda design. */
html { scroll-behavior: smooth; background: #161715; }
body { margin: 0; }
main { display: block; }
select { appearance: none; background-image: linear-gradient(45deg, transparent 50%, currentColor 50%), linear-gradient(135deg, currentColor 50%, transparent 50%); background-position: calc(100% - 19px) 50%, calc(100% - 14px) 50%; background-size: 5px 5px; background-repeat: no-repeat; padding-right: 40px !important; }
@media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } }
'''
(ROOT/'style.css').write_text(reset+'\n\n'.join(styles),'utf-8')
(ROOT/'script.js').write_text('// FORM TYPE: theme, catalog, 3D viewer, demo checkout and account.\n\n'+'\n\n'.join(scripts)+'\n','utf-8')
for page in manifest['pages']:
 ids=page['blocks'];content=bodies[ids[0]]+'<main>'+''.join(bodies[i] for i in ids[1:-1])+'</main>'+bodies[ids[-1]]
 filename=mapping[page['slug']]+'.html'
 document=f'''<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="FORM TYPE: независимая студия объёмной типографики. Шрифты, материалы и интерактивные 3D-образцы.">
  <meta name="theme-color" content="#161715">
  <title>{page['title']} — FORM / TYPE</title>
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="style.css">
  <script src="script.js" defer></script>
</head>
<body>
{content}
</body>
</html>
'''
 (ROOT/filename).write_text(document,'utf-8')
(ROOT/'.nojekyll').write_text('','utf-8')
(ROOT/'favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#161715"/><path fill="#d5ff45" d="M13 13h38v10H24v9h22v10H24v14H13z"/></svg>','utf-8')
print('Prepared 7 pages, shared style.css/script.js and local 3D assets.')
