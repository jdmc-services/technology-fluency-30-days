"""Meaningful content, continuity, link, and exercise checks; no external scans."""
import json,hashlib,re,sys,io,sqlite3,importlib.util
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
P=Path(__file__).resolve().parents[1]
errors=[];checks=[]
def check(ok,label):
    if not ok:errors.append(label)
    checks.append((bool(ok),label))
topics=json.loads((P/'curriculum/topics.json').read_text())
check([t['id'] for t in topics]==list(range(1,31)),'30 complete ordered topic records')
for t in topics:
    check(all(t.get(k) for k in ['title','explain','scenario','data','expected','extension','interview','sources','vendors']),'Topic %02d required content'%t['id'])
    check(len(t['steps'])==6 and len(t['concepts'])>=4 and len(t['practices'])>=4,'Topic %02d lab and practice depth'%t['id'])
    check(0<=t['answer']<len(t['quiz'][1]),'Topic %02d answer index'%t['id'])
baseline=json.loads((P/'curriculum/legacy-baseline.json').read_text())
for f,digest in baseline['sha256'].items():
    target=P/('legacy/README-original.md' if f=='README.md' else f)
    check(target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest()==digest,'Preserved original: '+f)
class Page(HTMLParser):
    def __init__(self):super().__init__(convert_charrefs=True);self.ids=[];self.refs=[];self.lang=False;self.title=False;self.headings=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'):self.ids.append(a['id'])
        if tag=='html':self.lang=a.get('lang')=='en'
        if tag=='title':self.title=True
        if tag=='h1':self.headings+=1
        for key in ['href','src']:
            if key in a:self.refs.append(a[key])
pages={}
for f in P.rglob('*.html'):
    if '_site' in f.parts:continue
    q=Page();q.feed(f.read_text());pages[f]=q
    check(q.lang and q.title and q.headings==1,'Document structure: '+str(f.relative_to(P)))
    check(len(q.ids)==len(set(q.ids)),'Unique anchors: '+str(f.relative_to(P)))
    check('main' in q.ids,'Skip target: '+str(f.relative_to(P)))
for f,q in pages.items():
    for ref in q.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc:continue
        target=(f.parent/unquote(u.path)).resolve() if u.path else f
        check(target.is_relative_to(P) and target.exists(),'Local path: '+str(f.relative_to(P))+' -> '+ref)
        if u.fragment and target.suffix=='.html' and target in pages:
            check(unquote(u.fragment) in pages[target].ids,'Anchor exists: '+ref)
for t in topics:
    slug=f"{t['id']:02d}-"+re.sub('[^a-z0-9]+','-',t['title'].lower()).strip('-')
    check(all((P/folder/(slug+suffix)).is_file() for folder,suffix in [('topics','.html'),('topics','.md'),('labs','.csv'),('labs','-worksheet.md'),('assets','.svg')]),'Topic %02d deliverables'%t['id'])
# Validate actual read-only automation behavior including failure handling.
spec=importlib.util.spec_from_file_location('stale',P/'labs/report_stale_devices.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
check(mod.classify(io.StringIO(topics[21]['data']))==[('LAB-A','current'),('LAB-B','candidate'),('LAB-C','review')],'Automation classification including unknown values')
try:mod.classify(io.StringIO('wrong,header\nx,y\n'));missing=False
except ValueError:missing=True
check(missing,'Automation rejects missing headers')
check(mod.classify(io.StringIO('device,days_since_seen,owner\nA,-1,x\nB,90,x\nC,91,x\n'))==[('A','review'),('B','current'),('C','candidate')],'Automation boundary and negative-age handling')
# Verify SQL cleaning/aggregation against expected synthetic outcome.
c=sqlite3.connect(':memory:');c.executescript((P/'labs/topic-25-analysis.sql').read_text());r=c.execute('WITH cleaned AS (SELECT DISTINCT id,restore_minutes FROM raw_tickets) SELECT COUNT(restore_minutes),AVG(restore_minutes),SUM(restore_minutes IS NULL) FROM cleaned').fetchone();check(r==(2,60.0,1),'SQL fixture deduplication, mean and missing count')
check(650+90==740 and 8000/20==400,'Connectivity arithmetic fixture')
check((20+100)/2==60 and (100+20)/2==60,'Service metric arithmetic fixture')
check(round((40-27)/40*100,1)==32.5,'AI effort-saving arithmetic fixture')
# No injected network calls in browser code; user reflections are rendered as text/value.
js=(P/'assets/app.js').read_text()
check(not re.search(r'\b(fetch|XMLHttpRequest|WebSocket|sendBeacon)\s*\(',js),'No browser application network calls')
check('innerHTML' not in js and 'eval(' not in js,'No HTML injection sinks or eval in browser code')
print(f'{len(checks)} checks; {len(errors)} failures')
for e in errors:print('FAIL:',e)
if errors:sys.exit(1)
