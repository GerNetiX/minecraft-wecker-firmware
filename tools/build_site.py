from pathlib import Path
import shutil
import subprocess
import sys
root = Path(__file__).resolve().parents[1]
if '--skip-npm' not in sys.argv:
    subprocess.run(['npm', 'run', 'build:web'], cwd=root, check=True)
if not (root/'site/assets/install.js').is_file():
    raise SystemExit('Bitte zuerst npm ci und npm run build:web ausfuehren.')
target = root/'build/site'
if target.exists():
    shutil.rmtree(target)
shutil.copytree(root/'site', target, ignore=shutil.ignore_patterns('installer.js'))
shutil.copytree(root/'firmware', target/'firmware')
(target/'.nojekyll').write_text('')
print(target)
