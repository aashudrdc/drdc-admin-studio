"""Build the chat skill and Claude Code plugin from reviewable local files."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'downloads'
PLUGIN = ROOT/'plugins/drdc'
ADMIN = PLUGIN/'skills/admin'

def pack(path, items):
    if path.is_symlink():
        raise ValueError('Unexpected linked archive')
    with NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        stage = Path(tmp.name)
    try:
        with ZipFile(stage, 'w', compression=ZIP_DEFLATED) as z:
            for name, data in sorted(items.items()):
                info = ZipInfo(name, (2026,12,22,0,0,0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                z.writestr(info, data, compress_type=ZIP_DEFLATED, compresslevel=9)
        with ZipFile(stage) as z:
            if z.testzip():
                raise ValueError('Archive failed verification')
        stage.chmod(0o644)
        stage.replace(path)
        print(path.name, len(items), 'files')
    finally:
        stage.unlink(missing_ok=True)

def read(p):
    if p.is_symlink() or not p.is_file() or ROOT not in p.resolve().parents:
        raise ValueError('Unsafe or missing source: ' + str(p))
    return p.read_bytes()

def main():
    if OUT.is_symlink() or not OUT.is_dir():
        raise ValueError('Check downloads directory')
    skills = ['admin','admin-cms','admin-multi-ventor','admin-multi-vendor',
              'admin-design','admin-upgrade','admin-security','admin-test']
    agents = ['cms','guard','map','qa','ui','vendor']
    refs = ['catalog','cms','design','interview','vendor','verification','website']
    files = ['.claude-plugin/plugin.json']
    files.extend('agents/drdc-'+a+'.md' for a in agents)
    files.extend('skills/'+s+'/SKILL.md' for s in skills)
    files.extend('skills/admin/references/'+r+'.md' for r in refs+['coordinator'])
    files.extend('skills/admin/'+s for s in ['assets/profiles.json','assets/studio.html',
                                            'scripts/profile.py','scripts/site_outline.py'])
    plugin = {name:read(PLUGIN/name) for name in files}
    chat = {'drdc-admin/SKILL.md':read(ROOT/'portable/SKILL.md'),
            'drdc-admin/references/quickstart.md':read(OUT/'DRDC-Project-Instructions.txt'),
            'drdc-admin/assets/profiles.json':read(ADMIN/'assets/profiles.json')}
    for name in refs:
        content = read(ADMIN/'references'/(name+'.md'))
        if name=='website':
            content = b''.join(line for line in content.splitlines(True) if not line.startswith(b'For a supplied HTML file'))
        chat['drdc-admin/references/'+name+'.md'] = content
    pack(OUT/'drdc-admin.zip', chat)
    pack(OUT/'drdc-claude-code.zip', plugin)

if __name__ == '__main__':
    main()
