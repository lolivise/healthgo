---
name: technogym-data
description: Technogym treadmill (Skillrun) data — why (full HIIT session details), source = his photo of the treadmill's own screen via the dedicated `/treadmill` bot command (no app, no Mywellness pull, no third-party sync); `/treadmill` built 2026-12-06
metadata:
  type: project
---

His gym's treadmills are Technogym (Skillrun seen 2026-12-06).

- **Purpose (Darren, 2026-12-06):** full session details, especially the HIIT sessions — per-interval speed,
  incline, duration, distance — so treadmill work is judged on what the machine did, not the watch's wrist estimate.
- **Source (decided 2026-12-06, final):** he **ditches the Technogym app** and photographs the **treadmill's own
  screen** after the session, sent with the dedicated `/treadmill` bot command (he explicitly does not want it under `/log`). ⛔ No Technogym → Garmin/Strava link (he doesn't want
  his data transferred to other services). ⛔ Direct Mywellness pull abandoned: the mywellness web page he logged
  into showed only his name + a home button (blank), so there was nothing to read.
- App screenshots were tested 12-06: readable (totals + avg/max + stepped speed/grade charts, ≈ ±1 min, ±0.2 km/h
  read off the chart), but he chose the treadmill screen instead.
- **Status (2026-12-06):** the `/treadmill` Telegram command exists (Worker kind `treadmill`, `healthgo add treadmill`, `data/manual/treadmill.jsonl`, db table `treadmill`; album photos all land as treadmill, his caption = HIIT protocol). Not folded into `/log`. Waiting for the first real photo.
- **First photos 2026-12-09** (sessions 12-08 walk, 12-09 HIIT): the Skillrun end screen shows totals (time, km, kcal,
  avg pace/speed) + speed and grade **charts** — no per-interval table, so segments are read off the chart (±1 min,
  ±0.2 km/h). Screen and watch time/distance matched both days. **12-09 HIIT = the first screen record = HR baseline**
  (30 min, avg 8.8 km/h, 3 × ~1 min @ 12 km/h at min 16–22, hills 8 km/h @ 2–6 %; avg/max HR 155/173). 12-02/12-04
  had no photo: their level is unknown, so don't compare HR against them.
- Heart rate: from the Garmin watch activity (treadmill only has HR if paired); match by date + start time. For HIIT,
  the programmed protocol he states (e.g. 4×4 @ X km/h, recovery Y) + the photo = exact.
- Reading the photo = Sonnet/Haiku `health-ops` (Opus never opens images), per [[model-split]].

Related: [[training-routine]], [[evidence-running-vo2max-concurrent]], [[garmin-data-access]], [[data-sources]]
