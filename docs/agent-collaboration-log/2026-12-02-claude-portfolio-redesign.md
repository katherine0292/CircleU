# CircleU portfolio page redesigned as a condensed, self-contained page

- Recorded: 2026-12-03 04:49:48 +11+1100; Australia/Sydney
- Agent / role: Claude Code (cloud session), portfolio redesign
- Status: completed
- Base revision and branch: 46f0d04 on codex/portfolio-redesign, fast-forwarded into main at the owner's request
- Related record / task / PR: none

## Request and scope

The owner asked, on 2 December, to condense the case page (keep every chapter, fewer words, more diagrams and space), match the visual style of the main portfolio, keep type sizes fixed, remove the "portfolio" wording from the header, restore the Podo cursor, and embed all images so the page still shows them on a poor connection. This supersedes the 24 November choice to keep the original long-form content; the original page remains in Git history. Owned files: portfolio/index.src.html, portfolio/build_inline.py, portfolio/index.html (generated).

## Work and outcome

- portfolio/index.src.html is the editable source; `python3 build_inline.py` compresses the 53 images it uses to WebP, embeds them as data URIs and writes portfolio/index.html (about 1.9 MB, no image requests).
- Chapter content is condensed (for example personas 5 to 3, AI principles 7 to 4, metrics 7 to 5); the page says how many were kept. Statistics and test counts are unchanged from the earlier page. The acceptance table shows the existing 8 pass, 9 to improve, 2 fail result.
- Role line adds SwiftUI core-screen development, as stated in the project summary.
- Delivery wording is unchanged from the earlier page ("3 versions"); the owner has not yet confirmed whether the TestFlight description matches the current docs (early release on TestFlight, current guest redesign in Simulator testing).
- Podo cursor restored from the earlier page. No native-app files or user data changed.

## Verification

- Headless Chromium at 1440, 1000 and 390 px wide, English and Chinese: no script errors, no horizontal overflow; image requests blocked and every image still renders.
- Automated check for unnecessary line breaks in Chinese and orphaned words.
- Not run: native tests (static page only); real-device browser checks.

## Discussion and decisions

None. Owner decisions came directly in the request; the agent chose layout, copy trimming and the fixed-size system.

## Handoff

- Remaining work: owner to confirm the TestFlight wording; the seven other project pages are being redone separately.
- Owner: Unassigned
- Risks / unresolved questions: the 24 November log entry describes the long-form page that this replaces.
