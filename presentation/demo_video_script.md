# Demo video: narration script (target 2:00, must be under 10 MB)

**App:** https://learnyield.streamlit.app · **Record at:** 1280×720, browser zoom 110%, other tabs closed.
About 280 spoken words at a calm 140 words a minute. **[Bold brackets]** are on-screen actions. Every number below is
what the app currently shows, read from the live pages.

**Before you hit record:** click through all six pages once so they load instantly, then start on **Overview**.

---

### 0:00–0:12 · Hook *(Overview page, top)*

> "This is LearnYield. Everyone knows 257 million children are out of school. LearnYield shows that's only half
> the story, and tells a planner which half to fix first in each country."

**[Hold on the page title and the four numbers.]**

### 0:12–0:40 · The lens and the honesty switch *(Overview)*

> "Every child could spend 14 years in school, from age 4 to 17. On average, 7.3 of them become real learning.
> 3.8 are lost to low learning inside school, and 2.9 to not being enrolled."

**[Point at the three metrics. Then click "550 · TIMSS high" in *Learning standard*.]**

> "Low learning is measured against a test benchmark, so you can change it. Lower the bar and the two losses come
> out about even. LearnYield shows which conclusions survive. In low-income countries, getting children enrolled
> comes first under every standard."

**[Click back to "625 · HCI default".]**

### 0:40–1:08 · A country in thirty seconds *(Country explorer, Nigeria)*

**[Open *Country explorer*. Nigeria is preselected.]**

> "Here's Nigeria. Five learning-adjusted years out of fourteen, 5.2 lost to low learning, 3.8 not enrolled. The two
> leaks are close, so the tool says: both."

**[Point at "Both (close)", then "5 of 169", "1–20", "96% of weightings".]**

> "It ranks fifth of 169, and stays in the top 20 in 96% of the ways you could weight the index."

**[Scroll to *Recommended intervention mix*.]**

> "The recommended mix: foundational learning first, plus access, reusable learning materials and sustainability
> curricula."

### 1:08–1:30 · Where to act first *(Where to act first)*

**[Open *Where to act first*. Hold on the green box.]**

> "Index weights are a value judgement, so we tested thousands of them. Angola, Mali, Niger, Nigeria and Yemen stay
> in the top 20 in at least 80 percent of weightings, under every scheme we tried."

**[Drag *Scale* to 0 and *Severity* to 100, then click *Update ranking*.]**

> "Change the weights and the ranking updates, and it tells you how many countries moved."

**[Point at "With your weights, 5 of the default top 20 change."]**

### 1:30–1:45 · Nigeria spotlight *(Nigeria spotlight)*

**[Open *Nigeria spotlight*. Scroll to the estimates table.]**

> "Nigeria has no rows in the standard global dataset. Published estimates run from under 7 to 20 million, because
> they count different ages with different methods. We show the range, never one number."

### 1:45–2:00 · Impact and close *(Impact scenarios)*

**[Open *Impact scenarios*. Hold on the four metrics.]**

> "For the 26 priority countries: 13 million learning-years at stake per cohort, and textbook reuse that could save
> about 800 million dollars and 440,000 tonnes of CO₂ a year. These are scenarios, with every assumption on screen.
> LearnYield: turn school years into learning, not waste."

**[Stop recording.]**

---

## After recording

1. Compress (install ffmpeg first if needed):

   ```bash
   ffmpeg -i raw.mp4 -vf "scale=1280:-2,fps=24" -c:v libx264 -crf 30 -preset slow -c:a aac -b:a 64k -movflags +faststart LearnYield_demo.mp4
   ```

2. Check the size in PowerShell: `(Get-Item LearnYield_demo.mp4).Length / 1MB`. It must be **under 10**. If it isn't,
   raise `-crf` to 32–34 or change `scale=1280` to `scale=960`.
3. Watch it once with sound before uploading.

## If you run long

Cut the weight-dragging step (1:20–1:30) and just say "change the weights and the ranking updates live". That saves
about 10 seconds. Don't cut the Nigeria or Impact sections: they carry the brief's story.

## Wording notes, so you stay accurate on camera

- Say "**at stake**", never "recovered" or "saved for sure": the learning figures are scenarios.
- Keep "top 20 **in at least 80 percent of weightings**". Don't shorten it to "every time": that overstates the
  robustness test.
- The 800 million dollars is **gross**, before reuse-programme costs.
