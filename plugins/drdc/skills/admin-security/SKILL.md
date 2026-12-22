---
name: admin-security
description: "Read-only defensive check of admin roles, tenant privacy, uploads, sessions, exports and payment controls."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin-security

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Treat this invocation as a read-only defensive review. Never modify files, run the project, submit forms or probe websites. Ask only for the missing authorised scope and expected permissions. Use verification.md. Trace controls through specified non-sensitive source and tests. Use drdc-guard only if an independent focused review adds value. Give evidence, impact, defensive remediation and local test criteria. Preserve secret values. Do not give exploit instructions. A request for fixes should be handled separately after this review.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}/../admin`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.
