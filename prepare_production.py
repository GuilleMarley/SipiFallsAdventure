"""Generate separate indexable production files; run only after owner approves."""
import shutil,re
from pathlib import Path
from xml.sax.saxutils import escape
root=Path(__file__).parent; out=root/'production'
out.mkdir(exist_ok=True); base='https://sipifallsadventure.com/'
urls=[]
for f in root.rglob('index.html'):
 if out in f.parents:continue
 rel=f.relative_to(root); target=out/rel; target.parent.mkdir(parents=True,exist_ok=True)
 url=base+('' if rel.parent==Path('.') else rel.parent.as_posix()+'/')
 s=f.read_text().replace('noindex,follow','index,follow').replace('<!-- production-canonical -->',f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">')
 s=re.sub(r'(<meta property="og:image" content=")(?:\./|\.\./)assets/',r'\1'+base+'assets/',s)
 target.write_text(s); urls.append(url)
for f in ['style.css','app.js','.nojekyll']:shutil.copy2(root/f,out/f)
shutil.copytree(root/'assets',out/'assets',dirs_exist_ok=True)
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
(out/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join('<url><loc>'+escape(u)+'</loc></url>' for u in sorted(urls))+'</urlset>')
print('Created',len(urls),'production pages; deploy only after approval.')
