"""Build the live site (index.html at the repo root) from src.html.

Usage, from anywhere:  python3 _src/v3/build.py
Fills in the images src.html uses (from img.json) and the résumé PDF,
then wraps the page in a full HTML document.
"""
import base64, json, pathlib, re

here = pathlib.Path(__file__).resolve().parent
root = here.parent.parent
s = (here / 'src.html').read_text()
img = json.loads((here / 'img.json').read_text())

used = set(re.findall(r"['\"]((?:SD|BV|BK|RS|RX|PH)\.[\w.]+)['\"]", s)) | set(re.findall(r'data-img="([\w.]+)"', s))
missing = sorted(k for k in used if k not in img)
assert not missing, f'images missing from img.json: {missing}'
sub = {k: img[k] for k in sorted(used)}
pdf = base64.b64encode((here / 'Shaik-Roshini-Resume.pdf').read_bytes()).decode()
s = s.replace('/*@@IMG@@*/{}', json.dumps(sub)).replace('/*@@B64@@*/', pdf)

i = s.index('</style>') + len('</style>')
head, body = s[:i], s[i:]
head = head.replace('<title>Roshini portfolio v3</title>',
                    '<title>Shaik Roshini · Visual and brand designer</title>\n'
                    '<meta name="description" content="Shaik Roshini is a visual and brand designer in Bangalore: brand identity, packaging, print and websites.">')
out = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
       '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
       + head + '\n</head>\n<body>\n' + body.strip() + '\n</body>\n</html>\n')
(root / 'index.html').write_text(out)
print(f'index.html: {len(out) // 1024} KB, {len(sub)} images')
