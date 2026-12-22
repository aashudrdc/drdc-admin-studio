---
name: admin
description: "Interview the project owner and build or adapt a client-branded admin panel from 10 default and 90 industry profiles."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Start a guided admin project. If the prompt is empty ask which company or project, whether there is a website URL and what daily work matters most. Wait for answers. When the site is supplied map public content to authorised admin controls. Continue the adaptive interview and then implement the agreed admin in the active project. For marketplace requests also use vendor.md. If the user only wants advice, a plan or a prototype, respect that boundary.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.

## Resources

- [Delivery and agent routing](references/coordinator.md), [interview](references/interview.md), [public website review](references/website.md).
- [Profile index](references/catalog.md), [workflow data](assets/profiles.json) and [layout guidance](references/design.md).
- [CMS model](references/cms.md), [seller extension](references/vendor.md), [verification](references/verification.md).
- [Interactive studio](assets/studio.html) for optional brief capture and a local design preview. Never treat browser-only state as secure or production-ready.
- [Profile utility](scripts/profile.py) for short matches and [HTML outline](scripts/site_outline.py) for an authorised local HTML file. Use these only if useful. For example, run `python3 scripts/profile.py 021` relative to this skill directory. No network or installation required.

If using this as an uploaded chat skill, handle all seven modes by intent. The bundled Claude Code repository supplies the named slash commands and actual subagent files. In chat, do not claim live delegation unless an agent tool is available.
