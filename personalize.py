"""For the publisher. Customise the public README locally, without Git or network access."""
import argparse
import re
from pathlib import Path

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('username', nargs='?', help='GitHub login without a password or token')
    args = p.parse_args()
    user = (args.username or input('Your public GitHub username (no password): ')).strip().lstrip('@')
    if not re.fullmatch(r'[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?',user) or '--' in user:
        p.error('Use a GitHub username such as your public handle, without the URL.')
    root = Path(__file__).resolve().parent
    readme = root/'README.md'
    if readme.is_symlink() or not readme.is_file():
        p.error('Missing or linked README.md.')
    original = readme.read_text(encoding='utf-8')
    marker = 'Built and maintained by **DRDC**.'
    if marker not in original or 'YOUR-USERNAME/drdc-admin-studio' not in original:
        p.error('Already personalised or edited. Check README.md before changing your account.')
    profile = f'https://github.com/{user}'
    repo = profile + '/drdc-admin-studio'
    credit = f'Built by [@{user}]({profile}) for **DRDC**. [Follow the developer]({profile})'
    updated = original.replace(marker,credit,1).replace('YOUR-USERNAME/drdc-admin-studio',user+'/drdc-admin-studio')
    updated = updated.replace('Replace `YOUR-USERNAME` with the repository owner if needed.',f'The source is [{user}/drdc-admin-studio]({repo}).')
    profile_file = root.parent/'DRDC-Profile-README.md'
    if profile_file.exists() or profile_file.is_symlink():
        p.error('A profile draft already exists next to the repository. Preserve or move it first.')
    with profile_file.open('x', encoding='utf-8') as f:
        f.write(f"""# Hi, I’m @{user}

I build tools for developers who turn real business workflows into websites and admin panels.

## Featured project

[**DRDC Admin Studio**]({repo}) helps teams plan a custom CMS, a sales dashboard or a seller portal. Start with `/admin` in Claude Code, or use the portable workflow in chat.

[Explore 100 workflows]({repo}/blob/main/plugins/drdc/skills/admin/references/catalog.md) · [Request a profile]({repo}/issues/new/choose) · [Try the toolkit]({repo}#choose-your-installation)

Follow me for new admin workflows, installation guides and project examples. Please use fictional records in public issues.
""")
    readme.write_text(updated, encoding='utf-8')
    print('Updated README.md. Check your profile link:', profile)
    print('Optional profile draft outside this repository:', profile_file)
    print('No files were uploaded.')

if __name__=='__main__':
    main()
