# GRAMPAPA DOCUMENTARY — STYLE (LOCKED Nov 25, 2026)
Reference video: Grampapa_Documentary_Nov24_v1.mp4 look (Obed: "the best work"); delivery file format = Grampapa_Documentary_Nov24_v3.mp4. Every documentary copies it exactly. Reset phrase if the look drifts: "Follow GRAMPAPA DOCUMENTARY — STYLE."
Build recipe (exact code): claude/grampapa-documentary-recipe.py. Change only the scene list (S) per story.
 
## What it is
The same real story as the Daily Story, retold as a short documentary. Obed's REAL TradingView screenshots, redrawn in a cartoon/illustrated look by code. No drawn character, no AI images, no outside tools (no Figma, no image generators).
 
## Format (must be downloadable on Obed's phone)
- Vertical 1080 x 1920, 30 fps, MP4 H.264 High profile level 4.1, yuv420p, silent AAC 64k track, faststart.
- Encode: ffmpeg -framerate 30 -i df/%04d.png -f lavfi -i anullsrc=r=44100:cl=stereo -vf "hqdn3d=1.5:1.5:3:3" -c:v libx264 -profile:v high -level 4.1 -preset medium -crf 23 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 64k -shortest -movflags +faststart
- Target size under 10 MB (a 73 MB version could not be downloaded). Film grain is fixed (same every frame), never changing per frame.
- 40-50 seconds. Soft crossfade (0.4 s) between every scene.
 
## Look
- Background: near-black #16141A with a soft vignette and light fixed film grain.
- Charts: real screenshots converted to the cartoon look: cream paper background (#F4EAD2) with paper grain, bearish candles red ink (#BA3A36), bullish candles green (#2E966C), dark ink outlines on everything. Lines, boxes, labels (X, MSS, LQ, RBS, position boxes) stay.
- Chart sits in a 1000 x 1000 rounded panel (cream border, soft shadow) in the middle of the screen.
- Camera: slow, eased push-in on each chart from the wide view to the part that matters (the zone, the sequence, the entry). No other effects.
- Top: chapter label in orange capitals ("CHAPTER 3 · DAILY"), then a short bold white title ("Lower highs").
- Under the chart: narration lines, white, medium weight, fade in. Rule breaks and deviations in red #E8565A.
- Footer every scene, small grey: "@Bigtimegrampapa" left, "My analysis, not financial advice" right.
 
## Scene order
1. Title card (no chart): "A BIG TIME GRAMPAPA DOCUMENTARY" (orange) / the story in one line, big white / "PAIR · Month Day, Year" grey.
2. One chapter per top-down stage, each with its own chart, never merged or skipped: Monthly → Weekly → Daily → Zone → Rejection → LTF sequence → POI/plan → what happened (entry / miss / result) → any rule break or chase.
3. The lesson card: "THE LESSON" orange, Obed's own words in big white, last line yellow #F5C400.
4. What's next card: status, next step, "Logged in my Process Journal." in orange, "Real charts, cartoon-styled." small grey.
 
## Rules
- Exact figures and wording from Obed's story or journal. Never guess a gap; ask.
- Losses, rule breaks, deviations and no-trades shown as plainly as wins. No P&L in dollars, no account balances.
- Post only after the trade closes or the setup dies.
- Same Story Packet feeds both daily videos; one material, two formats.
- It renders ~1,400 frames (about 5 minutes); tell Obed that up front so he isn't left waiting.
- Show Obed the video and captions first. Nothing is posted until he approves.
- Labels: real charts restyled by code, not an AI scene. Add the AI/edited label only if a platform asks for edited media.
 