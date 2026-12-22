---
name: admin-cms
description: "Inspect the supplied website and make its content manageable through a custom CMS with drafts, revisions and publishing."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin-cms

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Use website.md, then cms.md. Ask for the company, current URL or project and the sections to manage. Respect read-only analysis requests. Map approved website routes, media and forms to editable models. Show who may edit and publish. Implement the agreed modules, connect the site and verify draft, publish and rollback locally. For a large build split independent editor UI and backend work between drdc-ui and drdc-cms.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}/../admin`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.
