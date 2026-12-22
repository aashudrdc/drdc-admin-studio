---
name: admin-design
description: "Create or redesign a human-centred dashboard using the client brand, roles, responsive views and accessible controls."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin-design

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Use design.md. Ask what the daily operator does, which screen is frustrating and which brand elements must remain. Choose the most useful layout and show two viable directions if undecided. Apply the chosen direction to the requested surfaces. Keep backend contracts stable and verify responsive, keyboard, loading, empty and error states. Limit work to design scope.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}/../admin`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.
