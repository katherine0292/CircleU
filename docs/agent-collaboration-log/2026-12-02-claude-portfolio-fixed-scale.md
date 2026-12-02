# CircleU page: fixed type scale shared by both languages

- Recorded: 2026-12-03 05:35:45 +1100; Australia/Sydney
- Agent / role: Claude Code (cloud session), portfolio redesign follow-up
- Status: completed
- Base revision and branch: 3c95cde on main

## Request and scope

The owner asked that the page keep one fixed visual scale on phones and desktops at any window size, that Chinese and English use the same sizes, that titles stay on one line when they fit, and that the back link return to the main portfolio at the reader's previous position. Owned files: portfolio/index.src.html and the generated portfolio/index.html.

## Work and outcome

- Viewport-relative sizes (vw, clamp) now resolve against a fixed reference width (1440 px desktop, 390 px phone), so sizes no longer change when the window is resized.
- Chinese-only font-size rules were removed; both languages share one size scale.
- Title and lead-in width caps removed on desktop so single-line text stays on one line.
- The back link uses history.back() when the visitor came from the portfolio, otherwise it follows the link.
- The published copy on gh-pages was refreshed with the new index.html.

## Verification

- Headless Chromium: computed font sizes compared between English and Chinese (284 text elements, 0 differences at 1440, 1024 and 390 px) and across window widths 1000–1920 and 360–430 (0 changes).
- Automated line-break checks in both languages at 1440, 1280, 1024 and 390 px.
- Not run: native tests (static page only); real-device browser checks.

## Discussion and decisions

None.

## Handoff

- Remaining work: none for this page.
- Owner: Unassigned
- Risks / unresolved questions: the TestFlight wording ("3 versions") still awaits the owner's confirmation.
