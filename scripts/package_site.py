"""Create a static Pages artifact without Git metadata or runtime state."""
from pathlib import Path
import shutil
P=Path(__file__).resolve().parents[1];out=P/'_site'
if out.exists():shutil.rmtree(out)
out.mkdir()
for f in P.iterdir():
    if f.name.startswith('.') or f.name in ['_site','scripts','__pycache__']:continue
    if f.is_dir():shutil.copytree(f,out/f.name,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    else:shutil.copy2(f,out/f.name)
(out/'.nojekyll').touch()
print('Prepared static _site artifact')
