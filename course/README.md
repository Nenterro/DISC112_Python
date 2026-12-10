# DISC 112 Python video course — production kit

- `COURSE_PLAN.md`: every unit and video, mapped to the labs.
- `engine/`: the reusable parts.
  - `voice.py`: Kokoro text-to-speech, cached in `media/voice_cache/`. Change `VOICE` to switch narrator.
  - `tracer.py`: runs lesson code for real and records each line's variables and shell output.
  - `idle.py`: IDLE editor, IDLE shell, memory panel, the `Walkthrough` player, and `NarratedScene`.
- `videos/`: one file per video. The narration is the `N` dict at the top of each file.

## Render
```
cd videos
..\.venv\Scripts\manim -ql u1_03_input_is_text.py InputIsText     # quick 480p preview
..\.venv\Scripts\manim -qh u1_03_input_is_text.py InputIsText     # final 1080p
```
Output goes to `videos/media/videos/<file>/<quality>/`.

Print a video's script: `..\.venv\Scripts\python u1_03_input_is_text.py`

## Making a new video
1. Write the narration in `N`, one entry per beat (one or two sentences).
2. Put the lab code in a string, and its sample inputs in a list.
3. `trace(code, inputs)` gives the steps. `Walkthrough.step()` plays one step. Wrap the steps in `with self.voice(N[...]):` so each one plays under its narration.
