# Adaptive project interview

Ask in small rounds, then wait. Start with the first unresolved group. For each choice offer a recommendation and a free-text alternative. Reuse a DRDC Studio JSON brief if provided. Do not ask users to fill a giant questionnaire or choose from 100 unfamiliar names.

1. **Business.** “What is the name of the company and project? If the website is live, share its public link, or say it is a new project. Which 2–3 tasks will the team do first each day in the admin?”
2. **Who and what.** Ask who owns the project, who operates it, whether data belongs to one company, departments, branches or sellers, and which records must stay separate. Ask what they currently do manually and what success would look like.
3. **Starting point.** Match the profile from `catalog.md` or `assets/profiles.json` in the admin skill. Read only the chosen JSON row. Ask its specific question and offer two or three relevant views. If asked for all defaults, show the first ten choices. If the user says “choose for me”, explain the chosen view in a sentence. Ask for sample field names, required filters, statuses, bulk actions, and exception handling. Use fictional examples.
4. **Brand and experience.** Confirm the authorised logo, colours or website styling, Hindi/English needs, desktop/mobile usage, desired density, left navigation or top navigation, dark mode, motion and accessible controls. Show a compact sample or wireframe if direction is unclear. Do not copy another company's assets.
5. **Editable website.** Show a page-to-module map and ask which areas are editable, which require approval, what stays fixed, and whether old URLs, menus, media, redirects, analytics or multilingual content must be preserved. Clarify if “website mention” means domain display, maintenance, search visibility or external brand mentions.
6. **Permissions.** Ask who may create, edit, approve, publish, export, permanently delete, refund or change settings. Confirm sensitive data, retention, audit history, MFA, data boundaries and what a suspended user should lose.
7. **Integrations and release.** Ask for existing framework and hosting if unknown, data imports, email, messaging, CRM, payment provider, costs, expected usage, staging access, rollback and the intended handoff. No passwords or credentials in chat. Ask about deadlines only if they influence scope.

## Branching examples

- Property sales. Confirm units, plot status and hold expiry. Do lead assignment, visit scheduling, broker commission and inventory need separate approval? Which contact details can agents export?
- Sports. Who verifies club, district and state registrations? What documents are necessary? Which guardian or privacy controls apply? Can coaches publish scores directly?
- Marketplace. Use `vendor.md`. Decide seller verification, catalogue moderation, delivery model, payment settlement and refunds before writing finance logic.
- Content. Which editors can change menus, publish, schedule, translate or restore an old version? What must be previewed?
- Services. Ask about availability, exceptions, time zone, rescheduling, no-shows and notifications.
- Sensitive records. Keep health, minor, identity and bank information out of examples and design previews. Clarify the required professional review and data boundaries with the owner.

## Save the right context

Record confirmed choices separately from assumptions. For an implementation, use the existing project documentation convention or offer a small private brief. Keep client context in the client's project only. Subsequent commands read this note when available and ask about changes. Never treat an older release approval as authorisation for a new deployment.

## Tiny acceptance examples

Input “/admin” with no project information. Ask the three short opening questions and stop there.
Input “/admin for a school, attendance only, mobile first, English”. Skip the known details. Ask about staff visibility, attendance corrections and whether there is an existing portal.
Input “/admin-multi-ventor for an existing Laravel store, 8% commission”. Keep Laravel, confirm the commission basis and exceptions, refund effect and approval authority. Avoid replacing the stack.
