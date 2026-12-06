---
name: technogym-data
description: Technogym/Mywellness treadmill data — why (full HIIT session details), pulled directly from his account (no third-party sync), status of the build
metadata:
  type: project
---

His gym's treadmills are Technogym; he records sessions in the Technogym app (Mywellness account).

- **Purpose (Darren, 2026-12-06):** full session details, especially the HIIT sessions — per-interval speed,
  incline, duration, distance — so treadmill work is judged on what the machine did, not the watch's wrist estimate.
- **Decision (2026-12-06):** pull directly from his Mywellness account (option 2). ⛔ No Technogym → Garmin/Strava
  link: he does not want his data transferred to other services.
- No public API for individuals (Technogym's cloud API is for partner facilities); the pull uses the private JSON
  endpoints the mywellness.com web app calls. Fragile, may break on site changes.
- Credentials: 1Password `HealthGo/secrets`, section `TECHNOGYM` (`USERNAME`, `PASSWORD`), read via `vault.read`.
- Heart rate: the treadmill only has HR if a strap/watch is paired to it, so the Garmin watch activity stays the HR
  source; match the two by start time.
- **Status 2026-12-06:** waiting on Darren (creds in 1Password, a logged-in session, logged into mywellness.com in
  Chrome) to capture the endpoints, then build `healthgo technogym` → `data/technogym/`, a DB table, a step in `pull`.

Related: [[training-routine]], [[evidence-running-vo2max-concurrent]], [[garmin-data-access]]
