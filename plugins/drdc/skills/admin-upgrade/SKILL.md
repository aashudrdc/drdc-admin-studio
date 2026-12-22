---
name: admin-upgrade
description: "Upgrade an existing admin or CMS while protecting saved data, routes, integrations, permissions and branding."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin-upgrade

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Ask which feature or release is targeted, what must remain unchanged and what environment is authorised. Establish baseline and backup/rollback scope, then use verification.md. If authorised, implement a reversible upgrade on a local copy. Preserve shared data, URLs, roles, theme customisations, integrations and approved licences. Report exact versions and actual regression evidence. Never overwrite the active site's database.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}/../admin`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.
