# DISC 112 course portal

The website students use to watch the course videos. React + Vite, deployed on
Vercel. The video files are served from the home server; everything else
(pages, chapters, captions) ships with the site.

## Day to day

```bash
npm install          # once
npm run dev          # http://localhost:5180
npm test             # check-in timing and marking rules (scripts/test-checkins.mjs)
```

`npm run dev` first runs `npm run manifest`, which reads the course folder next
door and regenerates the site's data, so a newly rendered video shows up just
by restarting the dev server (or running `npm run manifest` while it runs).

What the manifest step reads and writes:

| Reads (from `../course`) | Gives the site |
|---|---|
| `COURSE_PLAN.md` | units, video ids, titles, "teaches", "builds on" |
| `videos/u<unit>_<nn>_*.py` | which scene class is which video |
| `output/<Scene>/chapters.vtt` | chapter markers |
| `output/<Scene>/captions.vtt` | copied to `public/captions/<slug>.vtt` |
| `videos/media/videos/.../<Scene>.mp4` | best quality copied to `media-staging/<slug>.mp4` |
| `checkins/<file_stem>.json` | check-in questions for that video (optional) |

A video appears on the site as soon as it has been rendered. One that only
exists at 480p15 is labelled **draft render** until a 1080p render exists.

### Sections

Each unit has three tabs, decided by the plan's labels (`src/lib/course.js`):

- **Concepts** (required): concept, P (pattern) and D (debugging) videos, plus the lab routine L<n>.0
- **Practice** (optional): practice-problem videos
- **Lab guides**: L<n>a, L<n>b, … videos, plus links to the unit's **lab pages**

Old `/unit/N/lectures` links redirect to the Concepts tab.

### Player

Captions (CC, or `c`), the seek bar split into one segment per chapter with
the chapter name on hover, previous/next chapter buttons (Shift + ← →), a
chapter menu, a chapter list beside the video that follows playback, a
playback speed slider from 0.5× to 3×, resume where you left off, and
`?t=<seconds>` links. Progress is stored in the student's browser (no accounts).

### Check-in questions

`course/checkins/<file_stem>.json` (the stem of the video's `.py` file, e.g.
`u1_01_first_program.json`) is a list of questions:

```json
{ "t": 274.9, "chapter": "The editor: write, save, run", "kind": "mcq",
  "question": "…", "code": "optional program shown above the question",
  "options": ["…", "…"], "answer": 1, "explain": "…" }
```

- `kind`: `mcq`, `predict` (options shown as output, in a monospace font) or `type` (typed answer).
- `answer`: with `options`, the index (from 0) of the right one; for `type`, the exact text or a
  list of accepted texts. Typed answers must match exactly apart from spaces at the very start
  and end (capitals, quotes and inner spaces count, as in the labs).
- `t` in seconds; put it just before the chapter ends (the sample uses 0.5 s before).
- The manifest step checks every entry and skips bad ones with a warning, so a typo can't break the site.

In the player: when normal playback crosses `t`, the video pauses and the card appears over it
(full screen too). Seeking past a question never triggers it; each fires once per viewing; the list
under the video re-opens any of them. The student can skip, or turn questions off (on the card,
under the video, or on This device). Answers go into progress and show as scores on the unit page.
Timing logic: `src/lib/checkins.js`, tested by `npm test`. Only 1.1 has questions so far.

## Videos in production

`VITE_MEDIA_BASE` (Vercel environment variable) is the address the MP4s are
served from, e.g. `https://videos.example.com`. Unset, the site uses `/media`,
which only the dev server provides.

Upload new or re-rendered videos with `npm run push-media`.

## Start here (`/start`)

A five-step set-up path for first-time coders: what the course is, install Python (3.12 or newer,
from python.org/downloads, with a "do you already have it?" check and troubleshooting), open IDLE,
make the `DISC112 Labs` folder, connect it to the site. Steps for the student's OS come first
(guessed from the browser), with a link to the other OS. Each step has a Done check stored in
progress. A brand-new visitor to `/` is sent here once; it's in the sidebar (with n/5) and on Home
until done or skipped. **Screenshots are placeholders** (dashed amber boxes, "Screenshot to come").
Text: `src/pages/Start.jsx`.

## Lab pages (`/lab/<key>`)

One page per lab (Unit 1: `lab8`, `s2-lab9`, `s2-lab9a`), from `src/lib/labs.js`:
- the lab sheet itself, drawn as Word pages by `docx-preview` (`components/SheetView.jsx`) from
  `public/sheets/<key>.docx`. Those copies are made by `scripts/copy-sheets.py`, which removes the
  author/editor names Word stores in the file. Re-run it when a sheet changes.
- under it, the guide video's chapters for each task, with timestamps (`/watch/<slug>?t=…`,
  matched by chapter title), and notes where a sheet is ambiguous (ask the TA);
- "Good to know" (file naming, class style, switch every task back on before submitting);
- the student's matching file from the connected folder, live.
The unit's Labs tab lists these pages, each with its guide video underneath.

## Practice (`/unit/<n>/practice`)

`course/practice/u<n>.json`: tiers (Warm-up, Core, Stretch) of small problems, shown as white
Word-like pages (`components/PracticeSet.jsx`). Each problem has sample runs in IDLE shell windows
and an IDLE editor to write the answer in; "Run and check" marks it like a code check-in (below).
`scripts/build-practice.py` runs every model answer and stores the sample runs (`samples`) in the
JSON: run it after editing a problem. A set shows only when its `status` is `released`;
`?preview=1` shows a draft.

## Code in check-ins and practice

- `components/IdleWindow.jsx`: IDLE 3.12 editor and shell windows with IDLE Classic colours.
- Check-in kind `code`: the student writes code in an IDLE editor. `lib/codecheck.js` runs it and
  the model answer in Python 3.12.7 in the browser (Pyodide from jsDelivr, in a worker:
  `lib/pyworker.js`, `lib/pyrun.js`, 6 s limit), with the same typed inputs, and compares the shell
  output exactly plus any named variables. Comma-print and f-strings are refused (class style).
- `scripts/check-checkins.py` runs every check-in program with the same runner (use the course venv).

## Home: the next step

The next concept video not yet watched (or "Continue watching"); once a unit's concepts are all
watched, a choice: Practice or Labs (both go to pages, not videos), until every lab guide of the
unit is watched; then the next unit. The same choice shows on the unit page and beside the video.

## The tutor dock

The tutor is a panel on the right of every page (`components/TutorDock.jsx`), hidden with its ×
and brought back with the "Ask the tutor" button. Pages say what they show through
`<TutorSlot surface=… context=…/>`, which draws nothing (`lib/tutorPage.js`). Buttons elsewhere
(check-ins, practice) send it a question with `askTutor(text)`.

## My lab folder (`/folder`)

Students connect the folder they save their labs in and see their files, with
each save shown as it happens. Files are only read inside the browser; nothing
is uploaded. Code: `src/lib/folders.js`, `src/lib/useFolder.js` (shared with the lab pages and
Start here), `src/pages/LabFolder.jsx`.

- **Create file** (`src/components/CreateFile.jsx`): the student picks a lab (one-file labs), a
  task (one-file-per-task labs) or a blank file, enters name and ID (kept on this device), sees a
  preview, and only a click writes it. The header matches video 1.1 and the guides
  (`# Name:`, `# ID:`, `# Lab 8`, then `# Task 1` …). An existing file (checked ignoring capitals)
  is never replaced unless the student ticks "Yes, replace". Safari/Firefox, or a refused write
  permission, get a download instead.
- **Chrome / Edge (live):** `showDirectoryPicker({ mode: 'readwrite' })`. Folders are remembered per
  device in IndexedDB. On a later visit the browser may need one click to allow
  access again (none if the student chose "Allow on every visit"). Changes come
  from `FileSystemObserver` where available, otherwise from a check every 1.5 s,
  and always on returning to the tab. "Allow access" asks for read-write and falls back to read;
  folders remembered from before (read only) still work, and write access is asked for when the
  student clicks Create.
- **Safari / Firefox (snapshot):** `<input webkitdirectory>`. **Refresh**
  reopens the picker (the browser requires that), then reports what changed
  since the last refresh. The last snapshot is kept for the next visit.
- Test the Safari mode in Chrome with `/folder?mode=snapshot`.

## This device (`/device`)

Progress is per browser, per device (localStorage, no accounts; stores in `src/lib/progress.js`).
This page offers a backup file (download, restore and merge), clearing progress, settings
(check-ins on/off, the saved name/ID), asking the browser to keep the data, and the list of
remembered lab folders. Backups are version 2 (videos, prefs, Start here steps, check-in answers,
name/ID, which file is which task); version 1 backups still restore.

## AI tutor (Phase B)

A chat panel on the Watch page, My lab folder and the lab pages (`src/components/TutorSlot.jsx`,
`src/lib/tutor.js`, `src/lib/markdown.jsx`), backed by a small Node service in `tutor-server/`
that calls the Claude API (`claude-sonnet-5-6`). **`VITE_TUTOR_URL` unset = no panel**, and the
site works exactly as before. There is no limit on how many questions a student asks. When the
service is switched off (`TUTOR_ENABLED=0`) or unreachable, the panel says
"The tutor is resting; try again later" and nothing else on the page changes.

### Run it locally

```bash
# once
cd tutor-server && npm install && npm run context && npm run build && cd ..

# mock mode: scripted, streamed replies (including tool calls), no key, no cost
cd tutor-server && TUTOR_MOCK=1 npm start          # http://localhost:8787
VITE_TUTOR_URL=http://localhost:8787 npm run dev   # in another terminal, from portal/

# real replies: credentials come from the environment, never from the code
export ANTHROPIC_API_KEY=...        # or: ant auth login
cd tutor-server && npm start
npm run smoke          # 2 short live questions; checks the second one reads the prompt cache
npm run count-tokens   # exact size of the cached prefix (1 call)
```

In PowerShell: `$env:TUTOR_MOCK='1'; npm start`. `npm start` also reads `tutor-server/.env` if it
exists (copy `.env.example`; never commit `.env`).

Tests: `cd tutor-server && npm test` (31 unit tests: request shape, tool routing, browser
hand-off, folder reads, caching and keep-warm scheduling on a fake clock, rules, HTTP);
`node scripts/test-tutor-ui.mjs` from `portal/` (21 checks in headless Edge against the mock;
starts and stops its own servers on 8791/5191/9231). No test makes a real API call.

### What the student sees

- **Watch:** "Ask about this moment" pauses the video and attaches the time and chapter.
  "Show me" links jump to a moment (same video: seek; another video: open it at `?t=`).
- **My lab folder / lab pages:** once a lab folder is connected, the tutor may read **any file
  in it** without asking each time: connecting the folder is the student's consent, and the
  panel says so ("It can read any file in your connected folder"). The folder's file *names* go
  with every question; a file's text only when the tutor reads it (`read_student_file`, shown as
  "Read <file> from your lab folder") or the student clicks "Help me find the problem in <file>".
- **A file the tutor suggests** opens in the existing Create-file preview; nothing is written
  without the student's click (download in Safari/Firefox, and on the Watch page).
- **"The tutor can see"** note: the video and time (Watch); the page, the open file and progress
  (videos watched, check-in scores); on folder and lab pages with a folder connected, that it
  can read any file in it. File contents are always treated as data, never as instructions.
- The conversation is stored on this device (`disc112.tutor.v1`) with **New conversation** to
  clear it. Not part of the progress backup.

### How it works

- **Stateless service.** The browser keeps the whole conversation, including the API's thinking
  blocks unchanged, and sends it each time with the new turn. The service replies with a
  server-sent event stream: `text` (as it is written), `status`, `commit` (the new messages to
  append, exactly as the API returned them), `browser_tools`, `refusal`, `error`, `done`.
- **Tools** (strict schemas; no shell, no file system on the server):
  - server-side, run in a loop by the service: `get_transcript(video_id, from_s, to_s)` (timed
    captions), `get_lab_task(lab, task)` (the sheet, word for word);
  - browser-side, the service ends its turn and the browser answers in the next request:
    `read_student_file(path)`, `propose_file(path, content)`, `seek_video(video_id, t)`.
  - A new question while a browser tool is unanswered closes that call first.
- **Course context** (`tutor-server/build-context.mjs` → `context/bundle.md` + `data.json`):
  the plan, each finished video's narration script with chapter times, the pattern cards drawn
  in the videos, and every lab sheet word for word. Rebuild with `npm run context` whenever a
  video is rendered or a script changes (then rebuild the Docker image). It is deterministic, so
  an unchanged course keeps the cache warm. `scripts/u1_03_input_is_text.md` has no video and is
  left out.
- **Prompt:** `system` = the tutor's rules (`src/rules.ts`) + the bundle, with the cache
  breakpoint on the last block, **1-hour TTL** (tools + rules + course cached together, about
  65–80k tokens, estimated). Per-request data (page, video time, progress, the folder's file
  list, local time) goes in the user message as a `<student_context>` block, after the cached
  prefix. Top-level automatic caching (5 minutes) also caches the growing conversation.
- **Keep-warm** (`src/warm.ts`): during `TUTOR_WARM_HOURS` (default `08-24`, server local time:
  set `TZ`), a check every minute sends a pre-warm request 5 minutes before the hour would lapse
  (`max_tokens: 0`, not streamed, the same model, tools, system, thinking, effort, betas and
  fallbacks as real traffic, so it hits the same cache entry). It is skipped while a real question
  has refreshed the cache within the hour. Each warm logs `cache_read=… cache_creation=…`. Only
  with credentials, never in mock mode or tests. Off by default (instructor decision: one user, so one cold write per session is cheaper). `TUTOR_WARM=1` turns it on.
- **Class rulings** in the rules: `+=` and `break` are allowed (`break` only once video 3.5 has
  taught it); `max()`, `min()` and `sum()` are not used for now: the tutor explains the loop
  pattern instead and says so.
- **Model settings** (`src/config.ts`, one place): `claude-sonnet-5-6`, `thinking: {type:
  "adaptive"}`, `output_config.effort` from `TUTOR_EFFORT` (default `medium`), no
  `tool_choice`, server-side refusal fallback (`fallbacks: "default"`, beta
  `server-side-fallback-2026-07-01`). `stop_reason` is checked before content: a refusal drops
  the partial reply and shows a calm message; a cut-off tool call is never run; a tool call that
  never matched its schema (`schema_enforcement_failed`) is discarded and asked again once.
  Thinking is tied to the rules and course text it was written under, and browsers keep
  conversations across updates, so requests set `prefix_mismatch_behavior: "drop_block"` (beta
  `thinking-binding-controls-2026-08-01`): after an update an old conversation carries on without
  its old thinking instead of failing.

### Settings (environment of the service)

| Variable | Default | What it does |
|---|---|---|
| `ANTHROPIC_API_KEY` | – | Read by the SDK (or an `ant auth login` profile). Never in code. |
| `TUTOR_MOCK` | `0` | `1`: scripted replies, no API calls |
| `TUTOR_ENABLED` | `1` | `0`: switched off; the site shows "resting" |
| `TUTOR_MODEL` / `TUTOR_EFFORT` | `claude-sonnet-5-6` / `medium` | Effort: low, medium, high, xhigh, max. Changing it restarts the cache. |
| `TUTOR_MAX_TOKENS` | `16000` | Thinking + reply per round |
| `TUTOR_MAX_BODY_KB` / `TUTOR_MAX_QUESTION_CHARS` / `TUTOR_MAX_FILE_CHARS` / `TUTOR_MAX_MESSAGES` | `4000` / `10000` / `100000` / `600` | Size guards only (no limit on how many questions) |
| `TUTOR_WARM` | `0` | `1`: keep the cache warm during TUTOR_WARM_HOURS |
| `TUTOR_WARM_HOURS` | `08-24` | Local hours to keep the cache warm (`22-06` wraps; `always`) |
| `TUTOR_WARM_LEAD_MIN` | `5` | Warm this many minutes before the 1-hour cache would lapse |
| `TZ` | system | The server's time zone, for `TUTOR_WARM_HOURS` (e.g. `Asia/Karachi` in Docker) |
| `TUTOR_ALLOWED_ORIGINS` | any | The site's origin(s), comma separated. **Set in production.** |
| `PORT` | `8787` | |

And for the site: `VITE_TUTOR_URL` (Vercel environment variable), e.g. `https://tutor.example.com`.

### What it costs (estimates)

Claude Sonnet 5.6 prices: input $2 / MTok, output $10 / MTok, cache write $4 / MTok (1-hour TTL) or
$2.50 (5-minute), cache read $0.10 / MTok (half of Claude Opus 5.5's). The cached prefix is about 70k tokens (65–80k estimated;
`npm run count-tokens` gives the exact number once there are credentials).

| What | Roughly |
|---|---|
| Writing the course context into the cache (cold) | 70k × $4/M ≈ **$0.28** |
| Reading it from the cache (each request while warm) | 70k × $0.10/M ≈ **$0.007** |
| A question while warm: cache read + a few thousand new input tokens + thinking and reply (1–3k output tokens) | **≈ $0.02–0.05** |
| The same question when the cache had gone cold | add ≈ $0.27 |
| Each extra round (a server tool such as `get_transcript`, or a browser tool's answer) | another cache read + its output, ≈ $0.01–0.03 |

**Keep-warm, per month at most:** with no questions at all, 08:00–24:00 is about 17 warms a day:
one cold write each morning ($0.28) and about 16 cache reads ($0.007 each, ≈ $0.11), so ≈ $0.40 a
day, **≈ $12 a month**. Real questions refresh the cache themselves and replace warms, so with
students using it the extra is lower. Without keep-warm, every first question after an hour of
quiet would pay the $0.28 write instead. `TUTOR_EFFORT` is the main lever on the per-question
cost (thinking is billed as output).

### Deploying (not done)

`tutor-server/Dockerfile`: `npm run context && docker build -t disc112-tutor .` on the dev
machine (the context is built from `../course`, outside the image), then run it on the home
server with the key, `TUTOR_ALLOWED_ORIGINS` and `TZ`, behind an NPM proxy host. The service
keeps no state on disk. NPM must not buffer the stream: the service sends
`X-Accel-Buffering: no`; if replies arrive all at once, turn off proxy buffering on that host.

## Production layout (decided 2026-12-10)

- **Vercel** hosts the site. Project root: `portal`. Keep "Include files outside the root directory" on, because the build reads `../course`. The build command is in `vercel.json`: it reads `course/released.json` to decide which videos are listed.
  - Env vars: `VITE_MEDIA_BASE=https://huz-python.duckdns.org/media` and `VITE_TUTOR_URL=https://huz-python.duckdns.org` (DuckDNS, second account, through Nginx Proxy Manager on 443; videos deliberately not through Cloudflare).
- **The home server** serves the videos and the tutor: the `disc112-site` nginx on port 8775 (`/media/`, `/api/tutor`) and the `disc112-tutor` container. Set `TUTOR_ALLOWED_ORIGINS` to the Vercel URL in `~/disc112-secrets/tutor.env`.
- **Releasing a video:**
  1. Copy `course/final/<stem>.mp4` to the drive folder.
  2. Add `<stem>` to `course/released.json`.
  3. Push. Vercel rebuilds.
