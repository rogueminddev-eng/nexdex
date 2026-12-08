# Rebase the compiled NexDex site from "/" to "/nexdex/".  usage: rebase.py <site_dir>
import os, re, sys, glob
B = '/nexdex'
root = sys.argv[1]
HOST = 'https://rogueminddev-eng.github.io'
WORDS = 'products|category|compare|wishlist|methodology|terms|search|privacy|logos|data|contact|about|assets'
n = {}
def bump(k, c): n[k] = n.get(k, 0) + c
for p in glob.glob(os.path.join(root, '**/*'), recursive=True):
    if os.path.isdir(p): continue
    ext = p.rsplit('.', 1)[-1]
    if ext not in ('html', 'js', 'json', 'xml', 'txt', 'css', 'webmanifest'): continue
    s = open(p, encoding='utf-8').read(); o = s
    s = s.replace(HOST + '/', HOST + B + '/')                      # absolute site URLs
    if ext == 'html':
        s = re.sub(r'((?:href|src|content|action)=")/(?!/)', r'\1' + B + '/', s)
    if ext == 'js':
        s = re.sub(r'`/(' + WORDS + r')\b', r'`' + B + r'/\1', s)
        for a, b in (('href:`/`', 'href:`'+B+'/`'), ('n(`/`)', 'n(`'+B+'/`)'), ('location.assign(`/`)', 'location.assign(`'+B+'/`)')):
            bump('js-home', s.count(a)); s = s.replace(a, b)
        s, k = re.subn(r'function (\w+)\((\w+)\)\{let (\w+);try\{\3=\2\.split\(`/`\)',
                      lambda m: 'function %s(%s){%s=%s.replace(/^\\/nexdex(?=\\/|$)/,``);let %s;try{%s=%s.split(`/`)' % (m[1], m[2], m[2], m[2], m[3], m[3], m[2]), s)
        bump('router', k)
    if ext == 'json':
        s = re.sub(r'"/(' + WORDS + r')/', r'"' + B + r'/\1/', s)
    if ext == 'css':
        s = re.sub(r'url\(/(?!/)', 'url(' + B + '/', s)
    if ext == 'txt' and p.endswith('robots.txt'):
        s = re.sub(r'^(Disallow|Allow): /', r'\1: ' + B + '/', s, flags=re.M)
    if s != o:
        open(p, 'w', encoding='utf-8').write(s); bump(ext, 1)
print(n)
# Fail loudly if the build changed shape, rather than publishing a broken site.
if n.get('router') != 1 or n.get('js-home', 0) < 1 or n.get('html', 0) < 1:
    sys.exit('rebase.py: the NexDex build no longer matches what this script expects. '
             'Build NexDex with base "/nexdex/" instead (see README).')
