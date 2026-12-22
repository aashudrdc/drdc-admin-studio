"""Offline smoke checks. All installation and personalisation writes go to temporary paths."""
import csv
import json
import os
import re
import shutil
import subprocess
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/'plugins/drdc'
ADMIN = PLUGIN/'skills/admin'

def read(p):
    return p.read_text(encoding='utf-8')

def run(script, *args, ok=True, env=None):
    child = subprocess.run([sys.executable, '-B', str(script), *map(str, args)],
                           text=True, encoding='utf-8', stdout=subprocess.PIPE,
                           stderr=subprocess.PIPE, env={**os.environ,'PYTHONUTF8':'1',**(env or {})})
    assert (child.returncode==0)==ok, (child.stdout,child.stderr)
    return child.stdout if ok else child.stderr

def check_package():
    reg = json.loads(read(ROOT/'.claude-plugin/marketplace.json'))
    plug = json.loads(read(PLUGIN/'.claude-plugin/plugin.json'))
    assert reg['name']=='drdc-tools' and reg['plugins'][0]['name']==plug['name']=='drdc'
    assert (ROOT/reg['plugins'][0]['source']).resolve()==PLUGIN
    commands = {'admin','admin-multi-ventor','admin-multi-vendor','admin-cms',
                'admin-design','admin-upgrade','admin-security','admin-test'}
    assert {p.parent.name for p in PLUGIN.glob('skills/*/SKILL.md')}==commands
    for cmd in commands:
        source = read(PLUGIN/'skills'/cmd/'SKILL.md')
        assert source.startswith('---\nname: '+cmd+'\n')
        for expected in ('disable-model-invocation: true','$ARGUMENTS','coordinator.md','support@drdc.in'):
            assert expected in source
    assert 'Never modify files' in read(PLUGIN/'skills/admin-security/SKILL.md')
    agent_names = {'drdc-'+s for s in ['map','guard','cms','ui','vendor','qa']}
    assert {x.stem for x in PLUGIN.glob('agents/*.md')}==agent_names
    for x in PLUGIN.glob('agents/*.md'):
        source = read(x)
        assert 'name: '+x.stem+'\n' in source
        tools = set(re.search(r'^tools: (.*)$', source, re.M)[1].split(', '))
        assert tools <= {'Read','Grep','Glob','Write','Edit'}
        if x.stem in {'drdc-map','drdc-guard'}:
            assert tools=={'Read','Grep','Glob'}
    for archive in ['drdc-admin.zip','drdc-claude-code.zip']:
        with ZipFile(ROOT/'downloads'/archive) as z:
            assert z.testzip() is None
            assert not any(n.startswith('/') or '..' in n.split('/') for n in z.namelist())
            if archive=='drdc-admin.zip':
                assert z.read('drdc-admin/SKILL.md')==(ROOT/'portable/SKILL.md').read_bytes()
                assert z.read('drdc-admin/assets/profiles.json')==(ADMIN/'assets/profiles.json').read_bytes()
                assert z.read('drdc-admin/references/quickstart.md')==(ROOT/'downloads/DRDC-Project-Instructions.txt').read_bytes()
                for name in re.findall(r'\]\(([^)]+)\)',z.read('drdc-admin/SKILL.md').decode()):
                    assert 'drdc-admin/'+name in z.namelist()
                assert all(n.endswith(('.md','.json')) for n in z.namelist())
            else:
                assert len(z.namelist())==27 and '.claude-plugin/plugin.json' in z.namelist()
                for name in z.namelist():
                    assert z.read(name).replace(b'\r\n',b'\n')==(PLUGIN/name).read_bytes().replace(b'\r\n',b'\n'), name
    print('PASS manifests, 7 commands, 1 alias, 6 specialist tool lists, 2 ZIPs')

def check_profiles():
    rows = json.loads(read(ADMIN/'assets/profiles.json'))
    assert [x['id'] for x in rows]==[str(n).zfill(3) for n in range(1,101)]
    groups = Counter(r['group'] for r in rows)
    assert len(groups)==10 and set(groups.values())=={10} and groups['Default']==10
    for field in ['question','name','stages']:
        assert len(set(str(row[field]) for row in rows))==100
    catalog = read(ADMIN/'references/catalog.md')
    for row in rows:
        assert '| '+row['id']+' | '+row['name']+' |' in catalog
        assert 1<=row['view']<=10 and len(row['fields'])>=2 and len(row['stages'])>=3
    chooser = ADMIN/'scripts/profile.py'
    assert len(run(chooser,'default').splitlines())==10
    assert json.loads(run(chooser,'multi ventor'))[0]['id']=='021'
    assert json.loads(run(chooser,'11'))[0]['name']=='Residential plots'
    with (ROOT/'docs/design-sample.csv').open(encoding='utf-8',newline='') as source:
        refs = list(csv.DictReader(source))
    assert len(refs)==len({r['source_url'] for r in refs})==1000
    print('PASS 100 profiles, 10 defaults, 90 category workflows, 1000 reference URLs')

def check_install(base):
    fixture = base/'sample.html'
    fixture.write_text('<main><h1>Sample homes</h1><script>private</script><a href="/plots?q=private">View</a><form><input value="private"></form></main>',encoding='utf-8')
    result = run(ADMIN/'scripts/site_outline.py',fixture)
    assert 'private' not in result and json.loads(result)['paths']==['/plots'] and json.loads(result)['forms']==1
    script = ROOT/'install.py'
    proj = base/'project with spaces'
    proj.mkdir()
    target = proj/'.claude'
    run(script,'--project',proj,'--dry-run')
    assert not target.exists()
    run(script,'--project',proj)
    assert len(list(target.glob('skills/*/SKILL.md')))==8
    assert 'Already installed.' in run(script,'--project',proj)
    keep = target/'skills/admin/SKILL.md'
    keep.write_text('custom', encoding='utf-8')
    (target/'agents/drdc-map.md').unlink()
    assert 'Existing files differ' in run(script,'--project',proj,ok=False)
    assert read(keep)=='custom' and not (target/'agents/drdc-map.md').exists()
    private = base/'personal'
    run(script,'--user',env={'CLAUDE_CONFIG_DIR':str(private)})
    assert len(list(private.glob('agents/*.md')))==6
    assert len(list(private.glob('skills/*/SKILL.md')))==8
    print('PASS local HTML outline, dry run, project, repeat, conflict and personal install')

def check_publisher(base):
    work = base/'repo'
    work.mkdir()
    tool = work/'personalize.py'
    shutil.copy2(ROOT/'personalize.py',tool)
    readme = work/'README.md'
    readme.write_text('Built and maintained by **DRDC**. YOUR-USERNAME/drdc-admin-studio',encoding='utf-8')
    run(tool,'bad/name',ok=False)
    run(tool,'Example-User')
    assert 'https://github.com/Example-User' in read(readme)
    assert 'Example-User/drdc-admin-studio' in read(base/'DRDC-Profile-README.md')
    run(tool,'Different-User',ok=False)
    assert 'Different-User' not in read(readme)
    print('PASS publisher attribution and overwrite protection')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run Python without optimisation for assertion-based tests.')
    check_package()
    check_profiles()
    with TemporaryDirectory() as tmp:
        check_install(Path(tmp))
        check_publisher(Path(tmp))
