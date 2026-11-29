# Live demo and demo-video guide

## Before going live (5 minutes before)

1. Open the deployed app at https://learnyield.streamlit.app. Click through all six pages once to warm the cache.
2. Open a second tab at `https://learnyield.streamlit.app/country?country=Nigeria` as a direct fallback link.
3. Close other tabs and notifications; set browser zoom to 110%.
4. Offline fallbacks, in order:
   - run `streamlit run app/Home.py` locally (works with no internet, since all data is committed);
   - play the recorded demo video;
   - take a full-page screenshot of each app page while recording (Chrome DevTools → "Capture full size screenshot")
     and keep them open in an image viewer.

## The 90-second demo path (matches the script)

| Step | Action | Say (short) |
|---|---|---|
| 1 | **Country explorer** (Nigeria is preselected) | "Five learning-adjusted years of 14; 5.2 lost to low learning, 3.8 not enrolled" |
| 2 | Point at rank, rank range, action tier | "Its rank, and how much it moves with the weights" |
| 3 | Scroll to the intervention mix | "Foundational learning and access, with a girls' focus" |
| 4 | Scroll to "What is at stake" | "Learning, money, materials; assumptions on screen" |
| 5 | **Where to act first**: set severity to 100 and scale to 0, then *Update ranking* | "Weights are a value judgement; here's what changes" |
| 6 | **Overview**: Learning standard → 550 | "Lower the bar and see exactly which conclusions change" |

## Recording the demo video (under 10 MB, MP4)

1. Record the path above at **1280×720, 30 fps**, about 2 minutes, with narration (Windows: Xbox Game Bar `Win+Alt+R`,
   or OBS).
2. Compress to stay well under 10 MB:

   ```bash
   ffmpeg -i raw.mp4 -vf "scale=1280:-2,fps=24" -c:v libx264 -crf 30 -preset slow -c:a aac -b:a 64k -movflags +faststart LearnYield_demo.mp4
   ```

   A 2-minute screen recording at CRF 30 is typically 4–8 MB. If it's over 10 MB, raise CRF to 32–34 or scale to 960
   wide.
3. Check the size before submitting. On Windows PowerShell: `(Get-Item LearnYield_demo.mp4).Length / 1MB`.
