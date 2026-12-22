"""Copy DRDC skills and agents into a personal or project Claude Code folder. No downloads."""
import argparse
import os
from pathlib import Path
from shutil import copytree, copy2, rmtree
SOURCE=Path(__file__).resolve().parent/'plugins'/'drdc'
def sources():
    return sorted((SOURCE/'skills').iterdir())+sorted((SOURCE/'agents').glob('drdc-*.md'))
def check_tree(s):
    if s.is_symlink() or any(p.is_symlink() for p in s.rglob('*')):raise SystemExit('Symlinks are not supported.')
    if s.is_dir() and not (s/'SKILL.md').is_file():raise SystemExit('Missing SKILL.md in '+s.name)
def same(a,b):
    if a.is_file():return b.is_file() and a.read_bytes()==b.read_bytes()
    if not b.is_dir():return False
    def contents(p):return {x.relative_to(p):x.read_bytes() for x in p.rglob('*') if x.is_file()}
    return contents(a)==contents(b)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--user',action='store_true',help='All local projects on this computer')
    g.add_argument('--project',type=Path,help='One existing project directory')
    p.add_argument('--dry-run',action='store_true',help='Print the plan without writes')
    args=p.parse_args()
    if args.project and not args.project.is_dir():p.error('Project path must be an existing folder.')
    dest=Path(os.environ.get('CLAUDE_CONFIG_DIR') or Path.home()/'.claude') if args.user else args.project.resolve()/'.claude'
    todo=[]
    for d in [dest,dest/'skills',dest/'agents',dest/'commands']:
        if d.is_symlink() or (d.exists() and not d.is_dir()):p.error('Check destination: '+str(d))
    files=sources()
    if len(files)!=14:p.error('Package incomplete. Expect 8 skills including the alias and 6 agents.')
    for src in files:
        check_tree(src)
        target=dest/src.parent.name/src.name
        if target.is_symlink():p.error('Refusing linked path: '+str(target))
        if src.is_dir() and (dest/'commands'/(src.name+'.md')).exists():p.error('Existing command conflict: '+src.name)
        if target.exists():
            check_tree(target)
            if same(src,target):continue
            p.error('Existing files differ. Nothing overwritten. Review '+str(target))
        todo.append((src,target))
    if not todo:print('Already installed.');return
    print('DRDC Admin Studio ->',dest)
    for _,t in todo:print(' Add',t.relative_to(dest))
    if args.dry_run:return
    done=[]
    try:
        for src,t in todo:
            t.parent.mkdir(exist_ok=True,parents=True)
            if src.is_dir():copytree(src,t)
            else:
                with t.open('xb') as f:f.write(src.read_bytes())
            done.append((src,t))
            if not same(src,t):raise OSError('Copy verification failed: '+str(t))
    except Exception:
        for src,t in reversed(done):
            if same(src,t):
                if t.is_dir():rmtree(t)
                else:t.unlink()
        raise
    print('Installed. Open a new Claude Code session in your project and type /admin')
if __name__=='__main__':main()
