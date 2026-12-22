---
name: admin-test
description: "Verify local admin workflows with isolated fixtures and evidence-based pass, fail and untested results."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin-test

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Identify the local test environment, relevant user flow and risk boundaries. Use verification.md. Do not install software or edit files by default. Read the test scripts and avoid any real customer, financial, mail or production services. Run relevant existing local checks. Have drdc-qa write narrowly scoped tests only if asked. Report what actually ran, failures and blocked items with evidence. Do not release or change application logic.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}/../admin`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.
