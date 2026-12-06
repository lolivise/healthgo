---
name: log
description: Record health data Garmin never sees into the healthgo repo — an InBody scan (photo of the printout or numbers), an eating-out meal, blood-test results, a manual weight, or a free note. A Sonnet health-ops agent reads any photo, records, compares and commits; Opus only handles text input and the confirmation. Trigger on /log, "here's my InBody", "I ate out", "my blood test results", or when Darren sends an InBody/meal/bloodwork photo.
---

# /log

The split follows `CLAUDE.md` → Model split:
- **Images are always read by `health-ops` (Sonnet), never by Opus.** Darren, 2026-10-09: "when doing any images
  parsing, use sonnet agent. do not use opus. it will be overkilled".
- **Opus (main thread):** turns *text* input into exact values.
- **`health-ops` (Sonnet):** extracts values from photos, records everything, compares with history, and commits.
  **Meal photos only:** spawn `health-ops` with `model: "haiku"` (Darren, 2026-10-09). The kcal is an estimate anyway.
  InBody, bloodwork and treadmill-screen photos stay on Sonnet.
- **InBody is back** (gym brought the machine back; restored 2026-11-30, see memory `data-sources.md`). Record a scan
  whenever he sends one; never ask for one.
- **InBody numbers are validated:** have `health-ops` run `uv run healthgo add inbody --check '<json>'` before recording. If a
  consistency check fails, it re-reads the image once. If it still fails, ask Darren for those numbers. Never `--force` without
  his confirmation. Text-only scans (just weight + BF%) skip most checks; record them with `"partial": true`.
- Voice notes arrive already transcribed (Workers AI Whisper in the Worker). Treat the transcript as text. If the text
  is empty (transcription failed) and an `.oga` file is present, ask Darren what he said. Don't guess.
- **Opus:** gives the one-line confirmation in 繁中.

## 1. Extract: Opus for text, `health-ops` for images

- **Text** (e.g. "/eat Korean BBQ with friends", "InBody 90.6 kg 24.5 %"): Opus extracts the values below.
- **Images** (an InBody printout, a blood report, a meal photo): **don't read them in the main thread.** Pass the
  file path to `health-ops` in step 2 with the field list below, and it reads the image and extracts the values.
  Telegram inbox photos are files under `data/inbox/`. A photo pasted straight into this chat has no file path, so
  ask Darren to send it through the bot's `/inbody` / `/blood` / `/eat` menu instead.

| Kind | Values to extract |
|---|---|
| Treadmill (`/treadmill` photos of the Technogym Skillrun screen; his caption = HIIT protocol) | Record with `uv run healthgo add treadmill '<json>'` (`--check` to dry-run). Fields: `date` (Perth date of the Telegram message), `start_time` (HH:MM or null), `machine`, `program`, `duration_s`, `distance_km`, `kcal` (machine estimate), `avg_speed_kmh`, `max_speed_kmh`, `avg_grade_pct`, `max_grade_pct`, `avg_hr`, `max_hr` (null unless printed), `segments` (list of `{start_min, end_min, speed_kmh, grade_pct}`, only when readable, else `[]`), `protocol` (caption verbatim or null), `source` `"treadmill-screen"`, `photos` (inbox paths), `other` (anything else shown). Only `date` and `source` are required. Values read off a chart are approximate: record what the screen prints, never guess. Duplicates (same date + start_time + duration_s) are rejected. Then `healthgo inbox --done <id>` for every photo entry |
| InBody | `date`, `weight_kg`, `body_fat_pct`, `skeletal_muscle_kg`, `fat_mass_kg`, `visceral_fat_level`, plus **everything else** on the printout (body water, protein, minerals, BMR, InBody score, segmental values) under `other` |
| Eating out | `date`, `meal` (lunch/dinner/…), `description`, `est_kcal`: your estimate for a realistic restaurant portion |
| Bloodwork | `date`, `results` {name: value with units as printed}, `lab`, `flags` (anything outside the reference range) |
| Weight | `date`, `kg`, `source: "manual"` |
| Note | `date`, `text` (injury, illness, sleep disruption, …) |

- Dates default to today in Perth time.
- **Telegram inbox:** `/log` with no input (or "check my inbox") → run `uv run healthgo inbox && uv run healthgo inbox --list`,
  read each pending `data/inbox/<stem>.json` (text only); entries with a photo go to `health-ops` by path. The entry's date is the filename
  date unless the text says otherwise (e.g. "/eat yesterday dinner…"). Tell `health-ops` to run
  `uv run healthgo inbox --done <id> …` after recording.
- **Recipe-based Cargill Cafe eats are auto-recorded.** An `eat` entry the bot built from the menu (`/eat` menu, 廚房自己配,
  常吃 or a text shortcut; `raw.source == "cargill-cafe"` with a total kcal) is recorded by `healthgo inbox` / `healthgo daily`
  straight into `data/manual/eating_out.jsonl` (`est_kcal` = the recipe kcal, plus `protein_g`, `fat_g`, `carb_g`, `items`,
  `source: "cargill-cafe"`, `kcal_basis: "recipe"`) and moved to `data/inbox/done/`. Don't re-record or re-estimate them.
  Only **no-recipe** dishes (text ends `(無食譜，需估算)`, no kcal) and free-text / photo eats still arrive pending and need an estimate
  as below (a no-recipe dish: estimate from the dish name, `kcal_basis` is omitted).
- **`feel` entries** (the `/feel` check-in, see memory `feel-checkin.md`): record as a `note` whose text is the entry's
  summary, prefixed `[feel]`; mark `partial` / `urgent` if set. Any Hep B symptom (B6) or dizziness with palpitations,
  cold sweat or shaking → say "see a doctor" in the confirmation.
- If a number is unreadable or the date is ambiguous, ask Darren. Don't guess.

## 2. Record: `health-ops` agent (Sonnet)

Brief it with the kind and either the exact JSON (text input) or the image path plus the step 1 field list, and
for a meal photo, tell it to estimate `est_kcal` for a realistic restaurant portion. It must return the values it
extracted (as JSON) so Opus can check them, and it must mark an unreadable number as `null` with a note instead of guessing (Opus then asks Darren). It runs `uv run healthgo add <kind> '<json>'`, then:
- **InBody:** compares with the previous scan (`SELECT * FROM inbody ORDER BY date`) and reports deltas, plus how far the
  scan weight is from the Garmin morning weight that week. Changes under ~1–1.5 points BF or ~1 kg SMM are noise
  (memory `evidence-asian-hepb.md`); say so rather than calling it fat loss or muscle loss.
- **Bloodwork:** lists out-of-range values, liver panel first (ALT, AST, GGT, bilirubin, hepatitis B markers).

It then commits and pushes (`log: <kind> <date>`).

## 3. Confirm: Opus

One or two lines in 繁中:
- **Eating out:** say the kcal is an estimate, and don't moralise; eating out is part of the plan.
- **Bloodwork:** out-of-range values → "worth raising with your doctor", never a diagnosis. He has Hep B,
  so mention liver values explicitly.
- If the entry changes the picture (e.g. a big strength drop), say so and suggest running `/review`.
