# RESEARCH.md

## 1. Requirements & Gate

**Program:** make.fun v1 image bounty  
**Entry file:** `entry.png` — 1024×1024 PNG, ≤ 1 MiB, deterministic generation  
**Subject (from brief):** "square picture, tiny earnest kitchen robot dusted in flour, proudly holding a hilariously lopsided sourdough loaf. No text in image."  
**No-text rule:** The brief explicitly states "No text in image" — the rendered PNG must contain zero lettering, watermarks, signatures, or UI overlays.  
**Gate:** Visual QC must pass (on-subject, character charm, comedic timing, visual clarity). Coordinator gate FIX4 binds: do not change scene drawing after QC pass; only fix documentation and metadata.

**Technical constraints for `main.py`:**
- Stdlib only: `struct`, `zlib`, `math`, `os`
- Deterministic — no `random`, no `time`, no network
- Writes `entry.png` to `MAKEFUN_OUTPUT_DIR` or `/output` (create dir if needed)
- Runtime < 10 seconds
- No Pillow, no external dependencies
- Compact canvas helpers only: filled circle/ellipse/polygon/rounded-rect/thick-line (stamp circles along segment)
- Outline technique: draw same shape slightly larger in dark first, then fill smaller on top
- Never ellipse-outline algorithms, never quadrant-split shapes, never chains of outlined circles for tails/stripes, never detached limbs
- Every subject fully inside frame with ≥ 40 px margin
- Big filled shapes, thick dark outlines, plain background, subjects fill most of frame

---

## 2. Rank / Field — Blind, Honest Limitation, Saturation

**Competition state:** Already open, free entry, closes 2026-12-20T00:01Z  
**Slug:** `u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef`  
**Field size:** 8,818 rival submissions (blind rounds, rival images withheld, titles only)  
**Title sample:** 615 titles captured  

**Saturation counts (from title sample):**
- loaf: 261
- robot: 220
- lopsided: 212
- proud: 144
- baker: 132
- little: 103
- tiny: 85
- sourdough: 85
- flour: 75
- trophy: 34

**Winner pattern inferred from judge brief:** The judge (Pixar concept artist) ranks: (1) on-subject — off-subject always loses; (2) character charm; (3) comedic timing — one clear comic idea; (4) visual clarity — family-friendly, instantly readable, uncluttered.  
Winning entries will likely nail the "one clear comic idea" while maximizing charm and clarity. Generic "proud little baker" or "trophy presentation" compositions are saturated (proud 144, trophy 34, little 103, baker 132).

**3-word angle saturation check:**  
Generic angles saturated: "proud little baker", "tiny robot baker", "lopsided loaf trophy", "flour dusted robot".  
**Chosen differentiator:** **weightlifter brace pose** — the robot braces wide like a weightlifter under the loaf's weight, turning "proudly holding" into visible earnest strain. This phrase does not appear in the title sample.

---

## 3. Rules: Force_Last, Quota, Blind, Swiss

- **Force_Last:** Final submission must be the last one pushed before deadline; earlier submissions are superseded.
- **Quota:** 5 submissions per day per wallet.
- **Blind rounds:** Rival images are withheld during judging; only titles are visible. Judges compare pairs blind.
- **Swiss + Playoff:** Swiss-system pairing feeds into a playoff bracket; final heat starts from zero (no carryover advantage).
- **Final heat from zero:** All finalists re-evaluated fresh in the final round.

---

## 4. Judge Criteria (Quoted in Order)

1. **On-subject** — off-subject always loses  
2. **Character charm**  
3. **Comedic timing** — one clear comic idea  
4. **Visual clarity** — family-friendly, instantly readable, uncluttered

---

## 5. Candidates Scored vs Criteria 1–2 (with Visual Risk & Choice Reason)

### Candidate A: "Tiny robot on tiptoes, loaf overhead like trophy"
- Criterion 1 (on-subject): ✅ Robot + loaf present
- Criterion 2 (charm): ⚠️ Generic "trophy pose" — saturated (trophy 34, proud 144)
- Visual risk: **Veto** — reads as static presentation, no comedic timing, blends into saturated "proud little baker" cluster

### Candidate B: "Robot struggling, loaf tipping, flour explosion"
- Criterion 1: ✅
- Criterion 2: ✅ High charm — visible effort, flour chaos
- Visual risk: **Revise** — flour explosion risks clutter (criterion 4), loaf tipping risks off-subject if loaf falls

### Candidate C: "Robot bracing wide like weightlifter, loaf heavy on shoulders, earnest upturned gaze"
- Criterion 1: ✅ Robot + lopsided loaf, dusted in flour, no text
- Criterion 2: ✅ Maximum charm — rosy cheeks, big upturned eyes, visible strain in wide brace
- Visual risk: **Acceptable** — clear comic idea (weightlifter brace), uncluttered (loaf = one mass, robot = one figure), family-friendly
- Choice reason: Only candidate that turns "proudly holding" into a single clear comic idea (weightlifter brace) while nailing charm and clarity. Differentiates from saturated "proud/trophy/little" cluster.

### Candidate D: "Two robots team-lifting loaf, high-five flour cloud"
- Criterion 1: ⚠️ Brief says "a friendly robot" (singular)
- Criterion 2: ✅ Charm present
- Visual risk: **Veto** — off-subject (two robots), splits focus, clutter

---

3-word angle: weightlifter brace pose
Criterion 1: on-subject — off-subject always loses -> a tiny earnest kitchen robot dusted in flour proudly holds a hilariously lopsided sourdough loaf
Criterion 2: character charm -> earnest strain shows in its rosy cheeks and big upturned eyes as it braces wide like a weightlifter