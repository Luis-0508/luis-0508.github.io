# Working notebook redesign review

## Concept and audit

The original site repeated a large heading and two-column formula, subordinated the personal avatar to an unrelated stock workspace and used a decorative homelab diagram. The redesign uses an editorial masthead, a signed typographic opening, differently composed project features, a paper-colored journal insert and an actual-practice lab ledger. No screenshots, infrastructure details or additional articles have been invented.

## Verified locally

On 28 September 2026, the actual static site was served with Python on localhost:8000 and rendered in headless Microsoft Edge through Playwright.

- Inspected full-page screenshots of both homepages and both monitoring articles at 390, 768 and 1440 CSS pixels (12 combinations).
- All combinations had zero horizontal document overflow and zero broken images.
- Reviewed heading wraps, German copy, project layout, avatar sizing, section hierarchy and article reading measure.
- Refined the mobile avatar margin into a normal two-row grid and inspected fresh English and German mobile captures.
- Verified keyboard skip-link visibility and activation, focus outline, reduced-motion scroll behavior, both directions of the homepage/article language switches and all three legacy redirects in the browser.
- Ran `python3 scripts/check_site.py` successfully using a session-local PowerShell function pointing to the installed Python 3 interpreter (the Windows Store python3 alias is unavailable). The existing checker and CI workflow were not modified.
- `git diff --check` passed.

Representative captures: [desktop homepage](review/home-desktop.png), [German mobile article](review/article-mobile-de.png). The desktop capture precedes only the mobile grid refinement and source formatting.

## Review boundaries

Visual verification was local in Edge, not on physical devices, Safari or Firefox. Screen-reader testing and a hosted preview review remain manual review items. GitHub's hosted avatar remains the only external image request. No production publication or merge was performed.
