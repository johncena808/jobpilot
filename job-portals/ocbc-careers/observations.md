# OCBC Careers Observations

Live Playwright notes from 2026-07-18:

- The portal is a Workday search surface with stable direct result links.
- The search page exposes visible filter buttons for Country, Job Location, Entity, and More.
- `More` expands into Organization, Job Function, Contract Type, Time Type, and Remote Type.
- Result cards use `a[data-automation-id="jobTitle"]` for the title link.
- Result cards also expose `locations`, `postedOn`, and `subtitle` fields.
- Detail pages expose `jobPostingHeader`, `remoteType`, `locations`, `time`, `postedOn`, and `requisitionId`.
- The Apply link is visible as `a[data-automation-id="adventureButton"]`.
