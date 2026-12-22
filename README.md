![DRDC Admin Studio, a guided toolkit for Claude Code, ChatGPT and Codex](docs/social-preview.png)

# DRDC Admin Studio

Built by [@aashu1356-netizen](https://github.com/aashu1356-netizen) for **DRDC**. [Follow the developer](https://github.com/aashu1356-netizen) [Support](mailto:support@drdc.in)

Start with `/admin`. Describe the company, its website and the work the team does every day. The assistant asks up to three questions at a time, picks a matching workflow and uses the answers to build in your project. You can answer in English, Hindi or Hinglish.

**100 project profiles** · **10 default layouts** · **7 workflows** · **6 Claude Code specialists**

[Browse all profiles](plugins/drdc/skills/admin/references/catalog.md) · [Explore design references](docs/research.md) · [See the interview](plugins/drdc/skills/admin/references/interview.md)

## Choose your installation

| Where you work | Start here |
|---|---|
| Claude Code, all local projects | Download this repository using **Code → Download ZIP**. Extract it. Run `Install-Windows.cmd` on Windows or `python3 install.py --user` in the extracted folder on macOS or Linux. Open a new Claude Code session in the project and type `/admin`. |
| Claude Code, single session | Download [drdc-claude-code.zip](downloads/drdc-claude-code.zip). Run `claude --plugin-dir ./drdc-claude-code.zip` from its directory, or pass the full path from your project. Type `/drdc:admin`. |
| Claude.ai | Download [drdc-admin.zip](downloads/drdc-admin.zip). In Plugins, choose Add → Upload plugin. Upload this small ZIP intact and enable it. Older interfaces may show Customize → Skills → Upload a skill. Start with “Use drdc-admin to plan my admin panel.” |
| ChatGPT with Skills enabled | Download [drdc-admin.zip](downloads/drdc-admin.zip). Choose Plugins → Skills → Add → Upload from your computer. After review, type `@` and select `drdc-admin`. Follow it with your request. Availability depends on workspace and plan. |
| ChatGPT Project or Claude Project | Copy [the instructions](downloads/DRDC-Project-Instructions.txt) into the project's instructions and add [profiles.json](plugins/drdc/skills/admin/assets/profiles.json) as a project file. Type “Use /admin for my website” in that project. |
| Codex CLI or IDE | Extract [drdc-admin.zip](downloads/drdc-admin.zip) so the file is at `~/.agents/skills/drdc-admin/SKILL.md`. Keep its assets and references together. Open a new session and type `$drdc-admin` followed by your request. |

On GitHub, open a linked ZIP or JSON and use **Download raw file** if the download does not start. Review any downloaded code before installing. Select one installation route per host. The small chat ZIP contains the interview, catalogue and reference guides. In chat, slash labels work as natural-language cues. The separate Claude Code package registers actual commands and specialist agents.

### Claude Code installation from GitHub

Run these commands in a terminal. The source is [aashu1356-netizen/drdc-admin-studio](https://github.com/aashu1356-netizen/drdc-admin-studio).

```sh
claude plugin marketplace add aashu1356-netizen/drdc-admin-studio
claude plugin install drdc@drdc-tools
```

Start Claude Code again and run `/drdc:admin`. The `drdc:` prefix applies to all plugin commands. Choose the local installer above if you prefer the short form.

### Local installer details

The copy installer uses Python 3.9+ and the standard library. It downloads nothing and needs no credentials. Preview the copy plan with `python3 install.py --user --dry-run`. For a single project use `python3 install.py --project "/path/to/project"`. If Python is unavailable, copy the **contents** of `plugins/drdc/skills/` and `plugins/drdc/agents/` into `~/.claude/skills/` and `~/.claude/agents/` respectively. Preserve existing customisations. A custom `CLAUDE_CONFIG_DIR` replaces the personal `~/.claude` path.

If there is a conflict, review the existing file and compare your changes before upgrading. Identical files are skipped. For removal, compare the installed paths with the eight skill folders and six agent files in `plugins/drdc/`. Back up your changes, then remove only the matching DRDC items you installed. Keep unrelated files. For marketplace installs, use the plugin manager to disable or uninstall DRDC.

## Commands

| Local command | What it does |
|---|---|
| `/admin` | Identifies the project, matches a profile and builds the agreed admin. |
| `/admin-multi-ventor` | Designs the seller portal, approvals, orders, commission, refunds and payout controls. `/admin-multi-vendor` is an alias. |
| `/admin-cms` | Maps a public website to editable sections, drafts, revisions, SEO, forms and publishing roles. |
| `/admin-design` | Improves daily tasks, branding, mobile navigation, accessibility and error recovery. |
| `/admin-upgrade` | Preserves an existing project, plans rollback and applies the agreed changes. |
| `/admin-security` | Reviews authorised source and permissions in read-only mode. |
| `/admin-test` | Checks the agreed flows and separates tested results from remaining gaps. |

## Try a real workflow

```text
/admin Plot sales ke liye Hindi aur English mein admin chahiye.
Lead assignment, site visit aur booking hold ka option ho.
```

The assistant can start from **011 Residential plots** and ask who can hold a plot, how long a hold lasts and which contact details an agent may see.

```text
/admin-multi-ventor Extend our existing Laravel store. Keep 8% commission.
Ask me about returns, settlement and who can approve a seller.
```

The assistant starts from **021 Multi-vendor marketplace**, confirms what the 8% applies to, and checks two fictional sellers before any real payment work.

## Preview without an AI account

Open [studio.html](plugins/drdc/skills/admin/assets/studio.html) locally after downloading the repository. Choose a profile, set a company name and colours, try a sample workflow and export a brief. Share the JSON only in a suitable private project. Tell the assistant to use the brief, ask for missing decisions and implement the agreed scope. Keep a copy before closing the tab.

This browser preview is a prototype with sample records. Real login, database persistence, website publishing and payment connections require implementation and verification in the client project. The toolkit adds reusable instructions. It does not retrain a model, change subscription limits or automatically deploy anything.

## What runs behind the scenes

The [coordinator](plugins/drdc/skills/admin/references/coordinator.md) keeps small tasks in the main chat. For larger, independent work it can use up to two specialists concurrently by default. The six roles cover project discovery, interface design, CMS, marketplace logic, access review and testing. Delegation requires support from the host and can increase usage.

The client's identity leads. The admin Help area or footer includes **CMS designed by DRDC** and [support@drdc.in](mailto:support@drdc.in). No personal promotional links are added to client pages. Never commit real briefs, keys, uploads, customer exports or private source to this toolkit. Use only authorised project files and synthetic examples for public issues.

## Contribute

Suggest a missing [profile](.github/ISSUE_TEMPLATE/profile-request.md) with one record, its stages and the decision a real operator needs to make. Report a [bug](.github/ISSUE_TEMPLATE/bug-report.md) with a redacted reproduction. Send sensitive reports privately to [support@drdc.in](mailto:support@drdc.in). If this saves you a round of discovery, star the repository or follow the maintainer for new workflows.

Maintainers can rebuild the two downloads with `python3 build.py` and run `python3 tests/check.py`. Optionally run `node tests/studio.cjs` with Node.js 18+ to check the local preview logic. The tests use temporary folders and do not need an AI account. The chat skill source lives in `portable/SKILL.md`. Its references and assets are added during packaging.

## Usage and references

You may download and install this DRDC toolkit and use it to build personal and client projects. Respect the licence of any dependencies or assets you choose. The [design index](docs/design-sample.csv) contains links and short tags. The original designs belong to their creators.

[Claude Code skills](https://code.claude.com/docs/en/skills) · [Claude plugins](https://code.claude.com/docs/en/plugins/create) · [Claude chat skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [ChatGPT skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Codex skills](https://developers.openai.com/codex/skills/)
