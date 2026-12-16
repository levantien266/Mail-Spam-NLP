"""Đóng gói giao diện, trọng số và kết quả thành một tệp HTML dùng ngoại tuyến."""
import base64
import csv
import gzip
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
WEB = ROOT / "web"


def render(source):
    """Dùng mẫu giao diện hiện tại với mô hình đã có, không thay đổi tệp kết quả."""
    source = Path(source)
    summary = json.loads((source / 'summary.json').read_text(encoding='utf8'))
    models = (source / 'models.json').read_bytes()
    if hashlib.sha256(models).hexdigest() != summary['model_sha256']:
        raise ValueError('Model mismatch')
    with (source / 'validation.csv').open(encoding='utf-8-sig') as f:
        cv = list(csv.DictReader(f))
    samples = json.loads((WEB / 'samples.json').read_text(encoding="utf8"))
    payload = json.dumps({'summary': summary, 'cv': cv, 'samples': samples}, ensure_ascii=False).replace('<', r'\u003c')
    # Gzip và base64 giúp mở với file:// mà không cần request, CDN hoặc Python.
    blob = base64.b64encode(gzip.compress(models, compresslevel=5,mtime=0)).decode('ascii')
    page = (WEB / 'index.html').read_text(encoding='utf8')
    for tag, filename in [('STYLE','style.css'),('ENGINE','engine.js'),('APP','app.js')]:
        code = (WEB / filename).read_text(encoding='utf8')
        page = page.replace('/*'+tag+'*/', code)
    for name in ['regular','bold']:
        page = page.replace('__FONT_'+name.upper()+'__', base64.b64encode(
            (WEB / (name+'.woff2')).read_bytes()).decode('ascii'))
    page = page.replace('__REPORT__', payload).replace('__WEIGHTS__',blob)
    page = page.replace('</body>', '<!-- Inter font license\n' + (WEB / 'OFL.txt').read_text(encoding='utf8').replace('--','- -') + '\n--></body>')
    return page


def build(source, dest):
    page = render(source)
    dest = Path(dest)
    dest.write_text(page,encoding='utf8')
    print('Generated', dest, dest.stat().st_size, 'bytes')


if __name__ == '__main__':
    src = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'reference'
    build(src, Path(sys.argv[2]) if len(sys.argv)>2 else ROOT/'MailScope.html')
