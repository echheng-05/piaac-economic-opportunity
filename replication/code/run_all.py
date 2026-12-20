"""Master, regenerates all technical outputs. Only fit the proposed models when selected."""
from pathlib import Path
import argparse,subprocess,sys
p=Path(__file__).resolve().parent
a=argparse.ArgumentParser()
a.add_argument('--models',action='store_true',help='Fit the proposed six-predictor specification after student confirmation')
a.add_argument('--download',action='store_true',help='Download official files if not already present')
args=a.parse_args()
steps=(['01_download.py'] if args.download else [])+['02_prepare.py','03_validate.py','04_explore.py','05_figures.py']+(['06_models.py'] if args.models else [])+['07_embed_html.py','08_report.py']
for script in steps:
    print('Running',script,flush=True)
    subprocess.run([sys.executable,str(p/script)],check=True,cwd=p.parent)
print('Technical output build finished.')
