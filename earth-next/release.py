"""Copies the tested working copy to the shared game in earth/.  python earth-next/release.py

The name, icons and artwork sources of the working copy stay behind. Saves and offline copies are told apart by address, so the same files serve both."""
from pathlib import Path
import re,shutil
here=Path(__file__).resolve().parent;out=here.parent/'earth';own={'manifest.json','192.png','512.png','release.py'}
number=lambda p:int(re.search(r"version=prefix\+'(\d+)'",p.read_text())[1])
if number(here/'sw.js')<=number(out/'sw.js'):raise SystemExit('Raise the version in earth-next/sw.js first')
names={p.name for p in here.iterdir() if p.is_file()}-own
for n in sorted(names):shutil.copyfile(here/n,out/n)
print('Copied',len(names),'files. Not in the working copy:',sorted({p.name for p in out.iterdir() if p.is_file()}-names-own) or 'none')
