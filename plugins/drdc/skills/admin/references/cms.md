# Build a client-owned custom CMS

Use WordPress-style publishing and navigation as familiar reference points. Implement the selected controls in the customer's stack. Use a custom admin and data model unless the user chooses a supported CMS foundation. Preserve an existing site and its URLs. Avoid always including every module. Group advanced controls under Settings and keep daily work visible.

| Area | Functional expectations |
|---|---|
| Site identity | Company name, approved logo, favicon, light/dark theme tokens, typography, language, social profiles, contact details and business hours |
| Pages and sections | Stable IDs, slugs, parent pages, reusable blocks, hero, CTA, galleries, testimonials, FAQs, pricing, header, footer, sort order, visibility and previews |
| Posts and collections | Status, author, category, tags, structured custom fields and relationships. Include domain-specific fields, validation and permitted search or filters |
| Navigation | Location, nested order, page picker, safe external links and handling for removed pages |
| Media | Validated uploads, alt text, captions, usage references, image variants, private downloads, quotas and safe replacement |
| Publishing | Drafts separate from live, autosave, review, scheduling with time zone, revisions, comparisons, trash and restore. Never edit a live snapshot through a draft |
| Forms and CRM | Consent, spam controls, validation, assignees, status, follow-up, private notes, notices, retention, restricted export and retryable notifications |
| Search and social | Per-page title, summary, canonical URL, share image, language variants, redirects and sitemap. Exclude private and preview pages from indexing |
| Users and teams | Separate authentication and authorisation, scoped roles, invitation, MFA, suspension, session expiry, change history and explicit destructive privileges |
| Operations | Cache refresh, background jobs, audit and error log, plugin and dependency maintenance, email health, versioned backups, restore rehearsal and last check timestamps |
| Analytics | Approved data source, date range, definition, drill-down and empty/error states. Keep consent decisions and private information out of dashboards |

## Integration contract

For each selected feature, specify the record, unique constraints, allowed fields, actions, roles, server checks, error cases, audit trail and acceptance tests. Implement schema changes with reversible migrations. A practical content model has a stable content ID, site ID, locale, slug, working revision ID, live revision ID and version number. Revisions store validated blocks, author, timestamp and reason. Publishing atomically checks authorisation and version, moves the live pointer, appends an audit event, and invalidates affected caches. Restoring creates a new editable revision. Preview requires permission. Menus reference stable IDs.

Use structured validated blocks instead of arbitrary scripts or unrestricted raw HTML. Prevent lost updates with version checks. Choose a short set of required fields for fast first save, then validate publication separately. Show exactly what is unsaved and where the published version can be viewed.

For field definitions, keep type, label, help, default, visibility, validation, required state and server-side permission independent. Apply preferences in the order brand defaults, role defaults, personal view preferences. A personal view cannot grant access. Require a migration and recovery strategy before changing populated field types.

Test a full vertical slice with a fictional record. Create a draft and confirm it stays private. Publish using an authorised role and check the corresponding local website route. Edit a draft without changing the public version, publish a revision, restore and verify the earlier content. Check role restrictions and stale-save conflicts.

Read [WordPress screens](https://wordpress.org/documentation/article/administration-screens/), [roles](https://wordpress.org/documentation/article/roles-and-capabilities/), [Payload drafts](https://payloadcms.com/docs/versions/drafts) or [Directus versions](https://directus.io/docs/guides/content/content-versioning) for relevant patterns. These are design references, not runtime requirements.
