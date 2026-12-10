# Brief for independent video reviewers

You are reviewing a finished DISC 112 teaching video that **another agent built**. Your job is to find what the builder missed, fix it, and re-render. The instructor previously caught **text running off the screen** that the builder had not noticed, so assume there are defects until you have proven otherwise.

Working directory: `c:\Misc\Nav Python\course`.

## Read first
1. `AGENT_BRIEF.md`: the rules every video must follow. Your checklist below is built on it.
2. `COURSE_PLAN.md`, especially:
   - the Unit 1 table: what this video must teach, and what earlier videos have taught
   - the tools table
   - "Things every video does"
   - the pattern library
3. The video's source file `videos/<file>.py` and its narration script `scripts/<file>.md`.
4. For a lab guide: the lab sheet in `labs_text/`.

## Review checklist

### A. Layout (check by measurement AND by eye)
1. Run the automatic check from `course/videos`:
   `PYTHONWARNINGS=ignore ../.venv/Scripts/manim --dry_run <file>.py <Scene> > dry_<Scene>.log 2>&1`
   then read `output/<Scene>/layout_issues.txt`. Every line is an object outside the frame at that time. Fix all of them.
   The check only sees objects outside the frame, so you still need your eyes for overlaps.
   Also run the pixel edge scan on the rendered mp4. It catches text that sits exactly on the frame line, which the check above misses (this is how the 1.2 clipping slipped through):
   `../.venv/Scripts/python ../tools/edge_scan.py <mp4>`. It prints the timestamps where something touches a frame edge. Look at each one.
2. Extract a frame **every 2 seconds** from the 1080p video (`media/videos/<file>/1080p60/<Scene>.mp4`), tile them into sheets, and **look at every sheet**, e.g.:
   `ffmpeg -i <mp4> -vf "fps=1/2,scale=480:-1,tile=4x4" <scratch>/r_%03d.png`
   Look for:
   - text clipped at any edge
   - text overlapping text or windows
   - captions covering code
   - highlight bars on the wrong line
   - wrapped shell lines
   - glyphs misaligned in code
   - leftover objects that should have faded out
   - empty screens while the narration talks
   - flashes or fills that hide values

   Open any suspicious moment as a full-size single frame.

### B. Narration ↔ picture sync
Read `output/<Scene>/captions.srt`. For at least one caption in every chapter, and for every caption that names a specific line or value ("line three", "fifty", "the total box"), grab the frame at the middle of that caption. Check the screen shows what is being said: the highlight is on that line, and the box holds that value.

### C. Accuracy
1. Re-run every program and shell example in `.venv/Scripts/python`. Compare the outputs, error text (including "Did you mean" hints; real IDLE shows **no** `^^^` caret lines) and values on screen with what Python really does.
2. Any claim in the narration about Python's behaviour must be true. Watch `round()`, `/` vs `//`, `str()` of floats, IDLE behaviour, and type names.
3. Analogies must not imply anything false.

### D. Teaching rules
1. **Nothing is used before it is taught.** Check every construct on screen against what earlier videos teach.
2. **Every tool is explained at its first appearance.** Check against the tools table.
3. **Class style only:** `+` and `str()`; no f-strings or comma-print except where shown explicitly as "not the class style".
4. **Variable names:**
   - concrete nouns
   - none of `name`, `value`, `number`, `text`, `input`, `result`
5. **Pacing:** dry runs give each line its own narration beat. Nothing important flashes by in under about a second.
6. The recap matches the content, and the "Next:" line names the right next video.
7. For a lab guide:
   - the six-step routine
   - pattern cards
   - a bug hunt
   - the lab's sample I/O matched exactly, or the mismatch is honestly explained

## Fixing
- You may edit **only this video's file**, plus `engine/<video-id>_helpers.py` if it exists and belongs to this video. Do NOT edit:
  - `engine/idle.py`, `engine/tracer.py` or `engine/l1_helpers.py`
  - `COURSE_PLAN.md`
  - other videos
- Fix layout and sync problems directly. Fix clear factual errors directly.
- For anything that changes what the video teaches, or for a judgment call, make the change only if it is clearly right, and list it in your report.
- After fixing:
  1. Re-run the dry-run check until `layout_issues.txt` is empty.
  2. Re-render at 1080p (`-qh`, with `run_in_background`, and wait for the notification).
  3. Spot-check the frames you fixed.
  4. Re-export the script:
     `.venv/Scripts/python -m engine.export_script videos/<file>.py "<title>" "<blurb>"`
     Take the title and blurb from the first lines of the existing `scripts/<file>.md`.
- Scratch folder: `C:/Users/Ozaifa/AppData/Local/Temp/claude/s/239242943502/scratchpad/review_<video-id>/`.

## Report (your final message)
- **Verdict:** clean / fixed / needs instructor decision.
- **Issues found:** each with its timestamp, what was wrong, and what you did.
- **Still open:** anything that needs the instructor's decision.
- The final mp4 path, its duration, and the chapter list.

## Rendering alongside other agents (read this)
Several agents render at once. Manim's shared `videos/media/texts` cache breaks when two renders use it together. So **always pass your own media folder** on every manim command (dry run, -ql and -qh):
`--media_dir media_runs/<file_stem>`  (run from `course/videos`, e.g. `--media_dir media_runs/u1_06_printing`)
The mp4 then lands in `videos/media_runs/<file_stem>/videos/<file_stem>/<480p15|1080p60>/<Scene>.mp4`.
When the final 1080p render is accepted, **copy it to `course/final/<file_stem>.mp4`**. That folder holds the finished videos.
Use `run_in_background` for every render. If a render dies (for example, the machine restarts), just start it again.
