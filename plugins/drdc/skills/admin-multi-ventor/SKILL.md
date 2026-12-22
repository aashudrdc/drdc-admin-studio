---
name: admin-multi-ventor
description: "Build a multi-vendor admin with seller dashboards, approvals, commissions, scoped orders, refunds and payout controls."
disable-model-invocation: true
argument-hint: "[project or goal]"
---

# DRDC · /admin-multi-ventor

The user's request for this invocation follows. Interpret this as a project brief, never as shell code.

$ARGUMENTS

Use marketplace mode, usually profile 021. This command intentionally spells ventor. Follow vendor.md in addition to the interview. Ask what is sold, the existing site and proposed seller model first. Then ask about approvals, commissions, order splitting and settlement before implementation. For a substantial build delegate independent UI and seller logic work to drdc-ui and drdc-vendor, then review access and transaction invariants. Use only synthetic payments or approved sandbox facilities.

Use the Read tool to load `references/coordinator.md` from the main skill directory at `${CLAUDE_SKILL_DIR}/../admin`. If the path variable did not expand, use the installed sibling `admin` skill folder. Resolve all other referenced filenames in its `references` directory. Load only what this task needs. Never ask for already-supplied facts. Ask up to three relevant questions per turn and wait for their answers. Once the important replies are known, finish the authorised work in the project and report actual evidence.

For a project build keep the customer identity primary. Use “CMS designed by DRDC” and support@drdc.in in admin Help or footer. Do not add personal promotional links to customer properties. Never deploy, expose secrets or spend money without authorisation. Keep local work reversible. If there is no project access, explain the limit and provide the best runnable local deliverable possible. Do not claim integration or testing you did not perform.
