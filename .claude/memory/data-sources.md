---
name: data-sources
description: What data exists for Darren — Garmin + daily weigh-ins + his fixed diet + Telegram (eating out, notes, /feel, voice, meal/blood/InBody photos). InBody is BACK at his gym (2026-11-30, after a gap from 2026-10-10); record scans when he sends them, never nag for one; from 12-04 he plans weekly Sunday scans when he can (judge 3+ scan trend)
metadata:
  type: project
---

**InBody is back (Darren, 2026-11-30):** "recently, our gym bring the inbody back." The gym had removed the machine on
2026-10-10; from then until 2026-11-29 there were no scans. The bot's `/inbody` command (photo of the printout) and
`healthgo add inbody` (with its `--check` consistency validator) were restored on 2026-11-30.

What exists:
- **Garmin:** daily weigh-ins (scale), sleep, HRV, RHR, stress, Body Battery, steps, activities and strength sets.
- **Diet:** the fixed daily diet ([[daily-diet-baseline]]), so intake is known.
- **Telegram bot:** `/eat` (eating out, text or meal photo), `/inbody` (scan photo), `/note`, `/feel` (when something is
  wrong), voice notes, `/weight`, `/blood`.
- **InBody (Tanita) scans**, in `data/manual/inbody.jsonl`. ⭐ **Cadence from 2026-12-04: Sundays, weekly "when I can"
  (Darren)**, for the recomposition stage ([[cutting-goal-2026]]). Still never ask or nag for one; a missed Sunday is
  fine. With weekly scans, judge the 3+ scan trend, never one scan-to-scan step (< ~1–1.5 BF points or < ~1 kg = noise,
  [[evidence-asian-hepb]]). Same conditions help: morning, fasted, after the toilet, before training (Sunday is chest day).
- **Bloodwork** twice a year.

**The gym machine is a Tanita MC-780MA, not an InBody** (found 2026-12-02 from his display photos). He calls it
"InBody"; the data still goes in `inbody.jsonl` / `/inbody`, with `"device"` set. Tanita reports **muscle mass**
(skeletal + smooth muscle + water), which is **not** InBody skeletal muscle mass (SMM), so it is stored under
`other.muscle_mass_kg` with `skeletal_muscle_kg` left null. Compare Tanita only with Tanita. **Every scan so far is on this
same machine** (Darren confirmed 2026-12-02), so the scans compare directly.

**Scans so far:**

| Date | Device | Weight | BF % | Fat mass | Lean | Muscle mass (Tanita) |
|---|---|---|---|---|---|---|
| 2026-09-27 | Tanita MC-780MA (text only) | 91.4 kg | 25.5 | 23.3 kg (calc) | 68.1 kg (calc) | — |
| 2026-11-29 | Tanita MC-780MA (photo) | 90.3 kg | 24.5 | 22.1 kg | 68.2 kg | 64.8 kg; trunk 34.0, arms 3.8/3.8, legs 11.5/11.6 |
| 2026-12-06 | Tanita MC-780MA (photo, ~07:20, morning) | 89.1 kg | 24.8 | 22.1 kg | 67.0 kg (calc) | 63.7 kg; trunk 34.0, arms 3.8/3.8, legs 11.0/11.1 (L/R inferred, photo rotated) |

W49 read (12-06): fat mass flat, Tanita muscle −1.1 kg incl. legs −0.5 each while leg press e1RM rose +10 % the same
week → read as hydration/conditions (11-29 was 1.4 kg above the scale, not fasted), not muscle loss. Lean estimate stays
68 kg until a 3-scan trend under the same morning conditions says otherwise.

11-29 segmental fat %: trunk 28.9, arm L 23.2 / R 27.4 (R read blurry), legs 17.8 / 18.0. His text said 90.6 kg; the
photo reads 90.3, and the photo is what is recorded. The scan weight is ~1.4 kg above his Garmin morning scale (88.9 kg
on 11-27), so it was not taken under morning fasted conditions. The −1.0 point BF change is inside the BIA noise band
([[evidence-asian-hepb]]: < ~1–1.5 points is noise; act on a 3+ scan trend under the same conditions). Same device, so it isn't a device effect. Lean ≈ 68 kg held across both, which supports the 68 kg assumption in `config/plan.json` →
`body.lean_mass_kg_est`.

**How to apply:**
- **Don't ask for a scan.** No weekly InBody ask in reviews (CLAUDE.md: no tracking chores). When one arrives, record it
  (`/log` rules) and use the latest scan in the next review next to the weight-based estimate.
- **Muscle signal = strength first:** e1RM or reps at the same load against his W41-onward numbers; no load drop is
  deliberate any more, so a decrease is real ([[training-routine]]), plus a loss rate within target and protein ≥1.6 g/kg.
  Scan muscle (Tanita muscle mass, same device only) is a second signal, and only a change ≥ ~1 kg or a 3-scan trend counts.
- **Body fat between scans is estimated:** BF ≈ (weight − 68) ÷ weight, assuming lean mass held. 15–18 % ≈ 80–83 kg. Say it
  is a rough estimate. Re-derive lean mass from each new scan; change `lean_mass_kg_est` only when a 3-scan trend moves
  it beyond the noise band.
- **Same conditions** make scans comparable: morning, fasted, after the toilet, no hard training in the prior 12 h. Mention
  this once if a scan's weight is far from his Garmin morning weight; don't turn it into a chore.

**Body-fat scale / DEXA: researched and declined (2026-10-23).** After the comparison in
`research/measurement/Home body fat scales comparison.md` (pick would have been Garmin Index S2; DEXA in Perth ≈ A$120–185),
he chose to keep the current plan: "not training for bodybuilding but to be healthy", and no method is proven
enough to justify it. **Don't re-suggest a scale or DEXA**; point to the report only if he raises it again.
