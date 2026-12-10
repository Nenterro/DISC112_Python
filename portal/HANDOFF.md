# Portal handoff

## Phase B done: the AI tutor (2026-12-10, evening)

**Revised the same evening (instructor decisions):**
- **No limits** on messages or questions: the per-device, per-IP and daily limits were removed
  (`src/limits.ts` deleted; `TUTOR_DEVICE_LIMIT`, `TUTOR_IP_LIMIT`, `TUTOR_DAILY_CAP`,
  `TUTOR_STATE_FILE`, `TUTOR_TRUST_PROXY` gone). Only size guards remain, set generously.
  `TUTOR_ENABLED=0` is still the off switch.
- **Cache:** the system breakpoint has a 1-hour TTL; `src/warm.ts` keeps it warm during
  `TUTOR_WARM_HOURS` (default `08-24`, local time: set `TZ` on the server) with a `max_tokens: 0`
  pre-warm 5 minutes before the hour lapses, skipped when a real question refreshed it. Logs
  `cache_read` / `cache_creation` per warm. `TUTOR_WARM=0` turns it off. About $24 a month at
  most (README, "What it costs").
- **Folder access:** no "Share this file?" prompt. With a folder connected the tutor reads any file
  in it (`read_student_file` → status `read`); the file names go in `<student_context>`; the panel
  says "It can read any file in your connected folder". File contents are still wrapped as data.
- **Rulings** in `src/rules.ts`: `+=` and `break` allowed (`break` once 3.5 teaches it);
  `max()`/`min()`/`sum()` not used for now (explain the loop pattern instead). Context rebuilt
  from the updated COURSE_PLAN.md.
- Tests now: server 31/31, site build + 15 checks, UI 21/21. Still no live API calls.

Built as specified in DESIGN.md Phase B and the instructor's brief. Details and commands: README,
"AI tutor (Phase B)".

- **Service** `tutor-server/` (TypeScript, `@anthropic-ai/sdk` 1.19.0, plain `node:http`):
  `src/server.ts` (HTTP, CORS allow-list, SSE, keep-warm start/stop), `src/loop.ts` (one turn: build the user
  message, stream, run server tools in a loop, hand browser tools off, commit), `src/tools.ts`,
  `src/rules.ts` (the system prompt rules), `src/student.ts` (the per-request context block),
  `src/course.ts`, `src/warm.ts` (keep-warm), `src/config.ts` (every setting, one place), `src/mock.ts`
  (TUTOR_MOCK=1), `src/live.ts` (`npm run smoke`, `npm run count-tokens`, credentials only),
  `Dockerfile`, `.env.example`.
- **Context build** `tutor-server/build-context.mjs` → `context/bundle.md` (248 KB: plan, 14
  narration scripts with chapter times, 3 pattern cards, 10 lab sheets) and `context/data.json`
  (timed captions, lab task headings). Re-run after renders; then rebuild the image.
- **Site:** `components/TutorSlot.jsx` (+ `Tutor.css`), `lib/tutor.js`, `lib/markdown.jsx`.
  `CreateFile` gained a `proposed` mode (same preview and click). Watch, LabFolder and Lab pass
  the player controls / folder / files to the slot. `lib/progress.js` exports two getters.
  `VITE_TUTOR_URL` unset hides the panel.

Tested (all against mock mode; **no live API call was made: no credentials on this machine**):
- `tutor-server`: `npm test`, 25 unit tests at first (31 after the revision above) (request shape incl. adaptive thinking, effort,
  fallback beta, no tool_choice, cache breakpoints; byte-identical prefix across contexts; mock
  cache reads on the 2nd request; tool routing; browser hand-off and continuation; unanswered
  calls closed; thinking blocks passed back unchanged; refusal; cut-off tool calls; round limit;
  fallback echo rules; lab task and transcript lookups; shared-file wrapping; rate limiter; daily
  cap with restart and rollover; HTTP CORS/SSE/429/413/503).
- Site: `npm run build`; `npm test` (Phase A's 15 checks still pass);
  `node scripts/test-tutor-ui.mjs`, 21 checks in headless Edge (ports 8791/5191/9231, all
  stopped afterwards; Vite needs `--bypass-lock` because the instructor's dev server holds the
  lock on 5180, which was left running and untouched).

Not tested: live replies (tone, help policy, teach-before-use in practice), real cache hits,
the server-side fallback, the Docker image (no Docker here), NPM proxy buffering.

**First thing to do with a key:** `cd tutor-server && npm run build && npm run count-tokens && npm run smoke`
(3 calls). Then try a few real student questions and read the answers against the help policy.

---

## Phase A done (2026-12-10, later the same day)

DESIGN.md Phase A items 1–5 are built. The `lectures` → `concepts` rename described further down
was already finished before this work (`concepts` everywhere; `/unit/N/lectures` redirects).

- **Start here** `/start` (`pages/Start.jsx`, `lib/onboarding.js`): 5-step stepper with Done checks
  in progress. The first visit to `/` redirects there once; sidebar link with n/5; Home banner until
  done or skipped. The Install step follows the instructor's addition: an "already have it?" check
  (version 3.12 or newer), the OS detected with a link to the other OS's steps,
  python.org/downloads (no pinned installer), the Windows standalone installer with
  "Add python.exe to PATH" + Install Now, a Chromebook / no-install-rights note, and
  troubleshooting (can't find IDLE, Microsoft Store opens, old version). Screenshots are marked
  placeholders.
- **Read-write folder + Create file** (`lib/folders.js`, `lib/useFolder.js`, `components/CreateFile.jsx`).
- **Check-ins** (`lib/checkins.js`, `components/CheckinCard.jsx`, the player's `overlay` prop; the
  manifest reads `course/checkins/`). One sample: `course/checkins/u1_01_first_program.json`
  (3 questions, checked against real Python). Settings toggle on the card, under the video and on
  This device.
- **Next step** on Home; check-in scores on unit pages and video rows.
- **Lab pages** `/lab/lab8`, `/lab/s2-lab9`, `/lab/s2-lab9a` (`lib/labs.js`, `pages/Lab.jsx`).
- **Tutor seam:** `components/TutorSlot.jsx` (renders nothing) on Watch, My lab folder and lab pages.
- The progress backup is version 2 (adds onboarding, check-ins, name/ID, task files); v1 still restores.

Tested:
- `npm run build`.
- `npm test`: 15 checks on check-in timing and marking (playback at 1× and 3×, frame-sized steps,
  seeks past, resuming after, once per viewing, two in one step).
- Headless Edge driven over the DevTools protocol, on a separate dev server (port 5190, stopped
  afterwards):
  - 42 checks for onboarding, Home, check-ins and backup;
  - 32 checks for the folder, Create file, the overwrite guard, lab pages and the download
    fallback, with an OPFS folder standing in for the picker.

**Not tested:**
- The real permission prompts (Chrome's "edit files" prompt, re-allowing after a restart):
  headless can't show them.
- Real Safari and Firefox. Snapshot mode was tested via `?mode=snapshot` in Edge.

The open questions for the instructor are in this session's report:
- the Python version wording;
- the S2 Lab 9A file name;
- the blank lines in the template;
- whether check-ins should re-ask questions already answered on a rewatch.

---

# Earlier handoff (from session nav-python portal chat, 2026-12-10 15:47)

The website work is moving to the video chat. This session has stopped editing
`portal/`; this note is the last file it wrote. The README has the day-to-day
details; this note covers state, decisions and loose ends.

## ⚠ First: a half-done rename from 15:44 (not mine)

`App.jsx`, `App.css`, `index.css`, `components/Sidebar.css` and
`pages/LabFolder.css` were all modified at **15:44:31–32**. I did not make those
changes. My last edits to them were 15:24–15:28, and to `README.md` 15:32.

What changed: the section key `lectures` was renamed to `concepts` in those five
files (`--c-lectures` → `--c-concepts`, `.pill--concepts`, `.tab--concepts`,
`.chip--concepts`, `.sb-section--concepts`, and in `App.jsx`
`crumbsFor` now maps `lectures` → `concepts`). I only checked for this rename,
not line by line, so other edits may be in there too.

**The rename is incomplete.** These still use `lectures`:
- `src/lib/course.js`: `SECTIONS[0].key === 'lectures'` (the source of truth)
- `src/pages/Unit.jsx`: `SECTION_ICON`, `SECTION_BLURB`, default `section = 'lectures'`
- `src/components/Sidebar.jsx`: builds `sb-section--${s.key}` from `SECTIONS`

Effects right now: the build passes, but lecture pills, the Lectures tab
underline/icon, the "Lectures N" chip on unit cards and lecture ids in the
sidebar have **no colour** (their CSS classes are still `--lectures`), and the
breadcrumb on `/unit/N` and `/unit/N/lectures` shows an **empty last crumb**
(no section with key `concepts` exists). Either finish the rename everywhere
(course.js, Unit.jsx, and the URL `/unit/N/lectures`, keeping old links working)
or revert those five files to `lectures`.

## What exists

React 19 + Vite 8 + react-router 7, plain CSS (no Tailwind), styled after the
user's Stock Tracker app (`C:\Appdev\Stock Tracker`): dark `#09090b`, Inter,
emerald accent `#10b981`, glass panels. One colour per section (blue lectures,
amber practice, purple labs). Not a git repo yet.

Pages:
- `/` Home: hero, continue/start card, unit cards with progress.
- `/unit/:n/:section?` Unit: tabs Lectures / Practice / Lab guides.
- `/watch/:slug` Watch: player, "In this video", builds-on links, chapters
  list (follows playback), "Up next", Prev/Next, Mark as watched, shortcuts.
  `?t=<seconds>` deep links. Resumes where the student stopped.
- `/folder` My lab folder (built today, see below).
- `/device` This device (built today, see below).

Layout (today): fixed left sidebar (`components/Sidebar.jsx/.css`) with
"Jump to a video" search (`/` focuses, Enter opens first match), Home / My lab
folder / This device links, and every unit expandable into its three sections
with watched ticks, progress rings and "soon" for unmade videos. Hideable on
desktop (remembered in localStorage), drawer on ≤1000px. Breadcrumb top bar in
`App.jsx`.

Section mapping (`lib/course.js`): Lectures = concept + D videos,
Practice = P videos, Lab guides = L videos. **Open question for the user**:
they asked for "lectures, practice and lab guide"; I put pattern videos under
Practice as an assumption and told them so. Not confirmed.

### Player (`components/VideoPlayer.jsx/.css`)
Own controls. Captions are fetched from `/captions/<slug>.vtt` and drawn by the
player (CC button / `c`), hidden before first play. The seek bar is one segment
per chapter with gaps; hover shows chapter name + time. Prev/next chapter
buttons (Shift+←/→), chapter menu, volume, fullscreen, keyboard shortcuts.

Today's changes:
- Speed slider **0.5×–3× in 0.05 steps** (user asked: more granular, up to 3×),
  presets 0.5/1/1.5/2/2.5/3 positioned at their true slider positions; `<`/`>`
  step 0.25.
- **Audio bug** (user: audio cut out after changing speed, never came back).
  Not reproducible in Edge (measured with Web Audio + decoded-byte counts);
  MP4 audio tracks are fine. Mitigations: rate applied 120 ms after the slider
  settles, not on every drag tick; and an audio watchdog that, if playing and
  audible but `webkitAudioDecodedByteCount` hasn't moved for 3 s, re-seeks to
  the current time to restart audio. Ask the user which browser if it recurs.
- Arrow keys on a focused slider no longer also seek the video.

### Lab folder (`lib/folders.js`, `lib/idb.js`, `lib/highlight.js`, `lib/useNow.js`, `pages/LabFolder.jsx/.css`)
User asked: access a folder on the student's device and keep it updated live;
Chrome/Edge live, Safari via a refresh button; remember folders between sessions.
Explicitly **no code checking yet** (user said "don't check the checking part").
- Chrome/Edge: `showDirectoryPicker` (read only); handles stored in IndexedDB
  (`disc112` db, key `folders.v1`), several folders allowed. Next visit:
  `queryPermission`; if 'prompt', a one-click "Allow access" screen. Changes come
  via `FileSystemObserver` (plus a 10 s safety poll) or a 1.5 s poll, plus a
  rescan on tab focus.
- Safari/Firefox: `<input webkitdirectory>` snapshot; Refresh reopens the picker
  and reports changes since the last refresh. Last snapshot kept in IndexedDB
  (`snapshot.v1`). Force this mode in Chrome with `/folder?mode=snapshot`.
- UI: file tree, Python-highlighted viewer, activity feed (+N −M lines from a
  real LCS line diff), changed lines glow 4 s, "Follow saves". Nothing uploaded.
- Tested in Edge with an OPFS stand-in for the picker (both observer and polling
  modes, ~250–360 ms detection), the re-allow flow, and snapshot mode with a
  real folder. **Not tested in real Safari** (no Mac here).

### Progress (`lib/progress.js`) and This device (`pages/Device.jsx`)
Progress is per browser per device in localStorage (`disc112.progress.v1`,
prefs in `disc112.prefs.v1`). Today: export/import (merge, newest wins,
"watched" never lost), reset, `navigator.storage.persist()` button, remembered
folder list. The backup round trip was tested. Note for the user: Safari may clear
site data after a period without visits; backup is the safety net.

## Manifest, staging, upload
- `npm run dev` runs `scripts/build-manifest.mjs`, then Vite on :5180.
- The manifest reads `../course/COURSE_PLAN.md` (units, ids, titles, teaches,
  builds-on), maps `videos/u<unit>_<nn|L0|La|D|P>_*.py` → ids and scene classes,
  takes chapters from `output/<Scene>/chapters.vtt`, copies captions to
  `public/captions/<slug>.vtt`, and hard-links the best MP4
  (`videos/media/videos/<stem>/<quality>/<Scene>.mp4`, 1080p60 preferred) to
  `media-staging/<slug>.mp4`. Writes `src/generated/course.json`. 480p-only
  videos are flagged "draft render". Last run: 65 planned, 11 rendered
  (6 draft).
- In dev, `vite.config.js` serves `media-staging` at `/media` with HTTP ranges.
- In prod, the video address is `VITE_MEDIA_BASE` (unset → `/media`).
- `npm run push-media` → `scripts/push-media.sh`: rsync (or scp) of
  `media-staging/*.mp4` to `huzaifa@100.97.146.42:~/Docker/course-media/videos`.
  **Never run.** That folder doesn't exist on the server yet.

## Deployment: nothing done
- **Home server: untouched.** No SSH session from this chat.
- **Vercel: nothing created.** `vercel.json` exists (SPA rewrite, cache headers).
  It needs a GitHub repo; the user hasn't approved creating one.
- Proposed plan, given to the user and **awaiting their go-ahead**: a small static
  nginx container serving the MP4s, an Nginx Proxy Manager proxy host
  (public HTTPS on :8888, the same pattern as Stock Tracker's API, documented in
  `C:\Appdev\Stock Tracker\CLAUDE.local.md`), a `videos.<domain>` name, then
  `VITE_MEDIA_BASE` set in Vercel. **The user's domain has not been named yet.**
  Bandwidth is fine: about 0.6 Mbps per viewer at 1080p.

## User preferences seen
- Speed matters: Vite. Look should follow their existing apps.
- Wants unit → Lectures / Practice / Lab guides; captions, chapter markers and
  separators with jumping between them, a speed slider.
- Wants easy jumping between pages (hence sidebar, search, breadcrumbs).
- Hosting: site on Vercel with their own domain, videos from the home server.

## Known issues / next steps
1. Fix or revert the `lectures` → `concepts` rename (top of this note).
2. Captions overlay the bottom of the frame, where IDLE output often is.
   Suggested to the user: keep a caption-safe strip in future renders.
3. Real-Safari check of the snapshot mode.
4. If the audio dropout recurs, find out which browser and reproduce there.
5. Hosting, once the user approves and names the domain; git repo for Vercel.
6. The dev server may still be running from this chat (background `npm run dev`
   on :5180). Restart it from the new chat if needed.
