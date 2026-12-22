# Human-centred design decisions

Start with the operator, their busiest hour and the cost of a mistake. Ask what should take under a minute and what should never happen accidentally. Build around one high-frequency job with an unmistakable primary action. Use familiar language, a visible scope, predictable navigation and clear recovery. Provide keyboard access, focus states, reduced motion, responsive text, usable target sizes and errors adjacent to the field. Pair colour with text. Test 360, 768 and 1440 pixel widths and zoom. Aim for WCAG 2.2 AA. Do not claim compliance without evidence.

## Ten default directions

1. Operations overview. Show today's work, a trend only if supported by data and a short queue with owners.
2. Publishing desk. Put drafts, preview, scheduled changes and revision history ahead of analytics.
3. Sales pipeline. Group by stage and surface owner, source, next contact and overdue follow-up. Offer a keyboard-friendly list.
4. Store manager. Show exceptions, orders awaiting fulfilment, stock and returns. Separate payment from fulfilment.
5. Booking calendar. Include day and week views, staff availability, time zones, collision prevention and a list alternative.
6. Project board. Show workload and due dates, movement rules, blocked reasons and non-drag controls.
7. Reporting workspace. Define each measure, comparison window, source time, filter scope, accessible data table and download permissions.
8. Support inbox. List and detail layout with queue, urgency, assignee, conversation and next action.
9. Approval centre. Show evidence, changed fields, decision reason and approver identity. Prevent self-approval when required.
10. Inventory ledger. Use a dense searchable table with units, safe adjustments, reason and movement history.

Use a client-specific colour system with verified contrast. Avoid meaningless totals, decorative charts, noisy gradients and identical card grids for every industry. Keep status chips restrained and actions near the record. Show sample data explicitly and replace it before handoff. Keep at least one practical shortcut to frequent work. Show loading, empty, no-result, retry, conflict and denied states. Make batch operations previewable and explain scope. Confirm irreversible actions and provide undo for reversible ones.

## Patterns to study

- [Tabler](https://github.com/tabler/tabler) and [AdminLTE](https://github.com/ColorlibHQ/AdminLTE) for navigation and compact operational layouts.
- [shadcn Admin](https://github.com/satnaing/shadcn-admin), [shadcn Blocks](https://ui.shadcn.com/blocks) and [TailAdmin](https://github.com/TailAdmin/free-nextjs-admin-dashboard) for table, form and sidebar patterns.
- [Interface Design](https://github.com/Dammyjay93/interface-design) and [Impeccable](https://github.com/pbakaus/impeccable) for independent design critique. Review each source before adopting components or optional instructions. Never import untrusted hooks.
- [Carbon data tables](https://carbondesignsystem.com/components/data-table/usage/), [WCAG 2.2](https://www.w3.org/TR/WCAG22/) and [modal guidance](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) for interaction checks.

These are reference points only. Make an original interface. Do not copy paid themes, proprietary assets or distinctive client branding. Check licence and notices for any dependency the user elects to adopt.
