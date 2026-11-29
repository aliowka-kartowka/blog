from pathlib import Path
from bs4 import BeautifulSoup, Comment
import re,html,json,shutil,datetime
ROOT=Path(__file__).resolve().parent
SRC=ROOT.parent/'restored-blog-clean'; OUT=ROOT/'dist'; OUT.mkdir(exist_ok=True)
esc=html.escape
posts=[]
for p in SRC.glob('*/*/*/index.html'):
 if not p.parts[-4].isdigit() or p.parts[-2].isdigit(): continue
 s=BeautifulSoup(p.read_text(),'html.parser'); d=s.select_one('div.post')
 if not d or not d.h1: continue
 title=d.h1.get_text(' ',strip=True); date=d.select_one('.date').get_text(' ',strip=True)
 cats=[c.removeprefix('category-') for c in d.get('class',[]) if c.startswith('category-')]
 topic='Data systems' if 'ssdb' in cats else 'Algorithms' if any(x in cats for x in ['algorithms','optimization']) else 'Python' if any(x in cats for x in ['python','lua','networking','scalability']) else 'Experiments'
 for el in d.select('h1,.date,.post-title,.addtoany_share_save_container,.clear,#comments,script,style,iframe,form'): el.decompose()
 for el in d.select('.crayon-syntax'):
  raw=el.select_one('textarea'); pre=s.new_tag('pre'); code=s.new_tag('code'); code.string=raw.get_text() if raw else el.get_text('\n'); pre.append(code); el.replace_with(pre)
 for c in d.find_all(string=lambda x:isinstance(x,Comment)): c.extract()
 for el in d.find_all(True):
  for a in list(el.attrs):
   if a not in ['href','src','alt','title','id','colspan','rowspan']: del el[a]
  for attr in ['href','src']:
   if not el.has_attr(attr): continue
   u=re.sub(r'^(?:https?:)?//web\.archive\.org/web/[^/]+/(https?://)',r'\1',el[attr])
   u=re.sub(r'^https?://(?:www\.)?alexeyvishnevsky\.com','',u)
   if 'wp-content/uploads/' in u: u='/wp-content/uploads/'+u.split('wp-content/uploads/',1)[1]
   if u.endswith(('.gif/index.html','.png/index.html','.jpg/index.html')): u=u.removesuffix('/index.html')
   if u.startswith(('blog.gregorybegelman.com','gregorybegelman.com')): u='https://'+u
   if u.startswith('javascript:'): u='#'
   el[attr]=u
 text=d.get_text(' ',strip=True)
 posts.append(dict(title=title,date=date,iso=datetime.datetime.strptime(date,'%B %d, %Y').date().isoformat(),url='/'+str(p.relative_to(SRC).parent)+'/',topic=topic,body=''.join(map(str,d.contents)),excerpt=text[:220].rsplit(' ',1)[0]+'…',minutes=max(1,round(len(text.split())/220))))
posts.sort(key=lambda p:p['iso'],reverse=True)
def shell(title,desc,body,path='/'):
 return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{esc(title)} · Alexey Vishnevsky</title><meta name="description" content="{esc(desc,quote=True)}"><meta property="og:title" content="{esc(title,quote=True)}"><meta property="og:description" content="{esc(desc,quote=True)}"><meta property="og:type" content="{'website' if path=='/' else 'article'}"><link rel="canonical" href="https://alexeyvishnevsky.com{path}"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="alternate" type="application/rss+xml" title="Alexey Vishnevsky" href="/feed.xml"><link rel="stylesheet" href="/style.css"><script src="/app.js" defer></script></head><body><a class="skip" href="#main">Skip to content</a><header><a class="brand" href="/"><span class="mark">av<span>.</span></span><span>Alexey Vishnevsky</span></a><nav aria-label="Main navigation"><a href="/blog/">Writing</a><a href="/about/">About</a><a href="https://github.com/aliowka-kartowka">GitHub ↗</a><button id="theme" aria-label="Toggle color theme">◐</button></nav></header>{body}<footer><a class="brand" href="/">av<span class="accent">.</span></a><p>There is always one more bug to fix.</p><a href="/feed.xml">RSS feed</a><span>© {datetime.date.today().year} Alexey Vishnevsky</span></footer></body></html>'''
def write(path,txt):
 p=OUT/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(txt)
def card(p): return f'''<a class="post-card" href="{p['url']}" data-topic="{p['topic']}"><div class="card-meta"><span>{p['topic']}</span><time datetime="{p['iso']}">{p['date']}</time></div><h3>{esc(p['title'])}</h3><p>{esc(p['excerpt'])}</p><div class="card-bottom"><span>{p['minutes']} min read</span><span class="read">Read story</span></div></a>'''
feature=next(p for p in posts if 'ssdb-redis' in p['url'])
hero='''<section class="hero"><div class="eyebrow"><span class="line"></span> THE ENGINEERING NOTEBOOK</div><h1>Curiosity.<br>Code.<br><em>One more bug.</em></h1><div class="hero-bottom"><p>Notes from the workbench — on Python, data systems, and the pleasure of figuring things out.</p><a class="text-link" href="#writing">Explore the writing <span>↓</span></a></div><div class="orb" aria-hidden="true"><div class="orb-grid"></div><span class="orb-caption">while curious:<br>&nbsp; build_something()</span></div></section>'''
featured=f'''<section class="featured"><div class="feature-art" aria-hidden="true"><span class="eyebrow">UNDER THE HOOD</span><div class="stack"><i>memory</i><i>sorted strings</i><i>disk</i></div><span>LESS MEMORY. MORE POSSIBILITY.</span></div><div class="feature-copy"><div class="eyebrow">FROM THE ARCHIVE · DATA SYSTEMS</div><h2><a href="{feature['url']}">Redis performance.<br>A different price tag.</a></h2><p>An exploration of SSDB, disk-based storage, and what happens when you rethink the cost of keeping data fast.</p><a class="text-link" href="{feature['url']}">Read the SSDB story</a><div class="subtle">{feature['date']} · {feature['minutes']} min read</div></div></section>'''
def listing():return '''<section id="writing" class="writing"><div class="section-heading"><div><div class="eyebrow">IDEAS, EXPERIMENTS & LESSONS</div><h2>The notebook<span class="accent">.</span></h2></div><span class="subtle">9 stories · 2013–2018</span></div><div class="filters"><div class="topics" aria-label="Filter by topic">'''+''.join(f'<button data-filter="{t}" aria-pressed="{str(t=="All").lower()}">{t}</button>' for t in ['All','Python','Data systems','Algorithms','Experiments'])+'''</div><label class="search"><span>⌕</span><input id="search" type="search" aria-label="Search articles" placeholder="Find a story…"></label></div><div class="post-grid">'''+''.join(card(p) for p in posts)+'''</div><p id="empty" hidden>No stories match. Try another search or topic.</p><p class="archive-note">A restored collection of original writing. Articles retain their original publication dates and reflect the tools and services of their time.</p></section>'''
write('index.html',shell('The engineering notebook','Notes on Python, data systems, algorithms, and the pleasure of figuring things out.','<main id="main">'+hero+featured+listing()+'</main>'))
write('blog/index.html',shell('Writing','Explore the engineering notebook.','<main id="main">'+listing()+'</main>','/blog/'))
for i,p in enumerate(posts):
 nextp=posts[(i+1)%len(posts)]
 body=f'''<main id="main" class="article"><a class="back" href="/blog/">All writing</a><div class="eyebrow">{p['topic']}</div><h1>{esc(p['title'])}</h1><div class="article-meta"><span>Alexey Vishnevsky</span><time datetime="{p['iso']}">{p['date']}</time><span>{p['minutes']} min read</span></div><aside class="notice">From the archive · Originally published in {p['iso'][:4]}. Tools, benchmarks, and service availability may have changed.</aside><div class="prose">{p['body']}</div><a class="next-story" href="{nextp['url']}"><span class="eyebrow">KEEP READING</span><h2>{esc(nextp['title'])}</h2></a></main>'''
 write(p['url'].strip('/')+'/index.html',shell(p['title'],p['excerpt'],body,p['url']))
write('about/index.html',shell('About','Alexey Vishnevsky — software engineer and curious builder.','''<main id="main" class="about"><div class="eyebrow">THE PERSON BEHIND THE NOTEBOOK</div><h1>Hello, I’m Alexey<span class="accent">.</span></h1><p class="intro">Software engineer.<br>Curious by default.</p><div class="prose"><p>This notebook is where I share things I’ve built, problems I’ve chased, and ideas that deserved a closer look.</p><p>The archive spans Python performance, scraping, data storage, sorting algorithms, and a few experiments with chess computers. The common thread: getting past the surface and understanding how things really work.</p><p>These are the original articles, restored and given a new home. Some details belong to an earlier era of the web; the curiosity behind them still feels familiar.</p><a class="text-link" href="/blog/">Browse the notebook</a><p><a href="https://github.com/aliowka-kartowka">Find me on GitHub</a></p></div></main>''','/about/'))
write('404.html',shell('Page not found','This page could not be found.','<main id="main" class="about"><div class="eyebrow">404</div><h1>A missing piece.</h1><p>This page isn’t in the restored archive.</p><a class="text-link" href="/">Back to the notebook</a></main>'))
# Keep legacy taxonomy and date URLs useful without publishing corrupt cached pages.
for p in SRC.rglob('index.html'):
 rel=p.relative_to(SRC)
 if (OUT/rel).exists() or rel.parts[0] in ['wp-content','wp-admin','robots.txt']: continue
 if rel.parts[0] in ['category','tag','author'] or rel.parts[0].isdigit(): write(str(rel),shell('Archive','The restored engineering notebook.','<main id="main">'+listing()+'</main>','/'+str(rel.parent)+'/'))
shutil.copytree(SRC/'wp-content/uploads',OUT/'wp-content/uploads',dirs_exist_ok=True)
write('favicon.svg','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80"><rect width="80" height="80" rx="18" fill="#12211d"/><text x="10" y="52" font-size="39" font-family="monospace" fill="#c9f56b">av.</text></svg>')
write('robots.txt','User-agent: *\nAllow: /\nSitemap: https://alexeyvishnevsky.com/sitemap.xml\n')
urls=['/','/about/','/blog/']+[p['url'] for p in posts]
write('sitemap.xml','<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>https://alexeyvishnevsky.com'+u+'</loc></url>' for u in urls)+'</urlset>')
write('feed.xml','<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Alexey Vishnevsky</title><link>https://alexeyvishnevsky.com</link><description>The engineering notebook</description>'+''.join(f'<item><title>{esc(p["title"])}</title><link>https://alexeyvishnevsky.com{p["url"]}</link><guid>https://alexeyvishnevsky.com{p["url"]}</guid><description>{esc(p["excerpt"])}</description></item>' for p in posts)+'</channel></rss>')
print(f'Built {len(posts)} articles; preserved original URLs.')
