from pathlib import Path
import subprocess as sp,sys,os,time,concurrent.futures as cf
os.chdir('decks')
lt=Path(os.environ.get('LTEXE', Path.home() / 'AppData/Local/Programs/ADI/LTspice/LTspice.exe'))
def run(p):
    t=time.time()
    log=p.with_suffix('.log')
    if log.exists() and log.stat().st_mtime>p.stat().st_mtime and 'Total elapsed time' in log.read_text(errors='replace') and p.with_suffix('.raw').exists():return
    s=sp.run([str(lt),'-b',p.name],creationflags=sp.CREATE_NO_WINDOW,timeout=240)
    print(p.name,s.returncode,round(time.time()-t,2),flush=True)
files=sorted(set(p for pat in sys.argv[1:] for p in Path('.').glob(pat+'.cir')))
with cf.ThreadPoolExecutor(3) as ex:list(ex.map(run,files))

