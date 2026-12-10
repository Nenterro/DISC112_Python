"""Helpers for the lab-skills video (L1.0) and the lab guides.  Owner: the L1.0 / L1a agent.

THE STEP TRACKER  (the six-step problem-solving routine, taught in L1.0, repeated in every lab guide)

    from engine.l1_helpers import step_tracker

    tracker = step_tracker()        # a strip of six pills: 1 Understand > 2 Break it down > ... > 6 Check
    self.play(FadeIn(tracker))      # built centred at ORIGIN, about 13 units wide, 0.36 high
    tracker.tuck(self)              # slide it into the strip along the top edge of the frame
    tracker.set_step(self, 3)       # light up step 3 (1-based). 0 = nothing lit. Earlier steps show as done.
                                    # 7 (one past the end) = every step shown as done, none lit.
    self.play(tracker.step_anim(4), FadeIn(something))   # the same change as an animation, to combine
    tracker.untuck(self)            # back to the centre (to talk about the routine as a whole)

    tracker.current                 # the lit step (0 = none)
    tracker.pills[i - 1]            # the pill for step i (a VGroup: .bg rounded rectangle, .label Text)
    TOP_SAFE                        # when the tracker is tucked, keep all other content below this y (3.5)

    Narration should say the step name when the step lights up ("Step three: spot the patterns.").

OTHER HELPERS (optional)
    editor(code, filename, width, font_size, min_lines, first_line=1, menu=True, hidden=False)
        An IdleEditor that remembers how it was built, so rewrite_editor can rebuild it.
        first_line > 1 shows a scrolled-down view of a longer file: the gutter numbers start at first_line.
    rewrite_editor(scene, ed, new_code, cps=14) -> new editor
        Animate the editor's code changing to new_code: unchanged lines slide to their new place, deleted lines
        fade out, new lines are typed in. Keep min_lines >= the longest version so the window never resizes.
    view_steps(steps, first_line, last_line=None)
        Steps from trace(full_file) for a scrolled view: keeps lines in [first_line, last_line] and renumbers them
        so they match an editor made with first_line (Walkthrough.step points at the right row).
    quick_run(scene, shell, code, inputs=(), filename='lab.py', run_time=0.4)
        Run the program for real and write everything it shows (RESTART line, prompts, typed input, output,
        error lines) into the shell, without the line-by-line walkthrough. Returns the steps.
    CompactMemory(...)   A MemoryPanel with shorter rows (row_h, box_h), for layouts with little height.
"""
import difflib
from dataclasses import replace as _replace

from manim import *

from .idle import (ACCENT, BG, INK, MUTED, PANEL, PANEL_EDGE, UI, IdleEditor, MemoryPanel, TYPE_COL)
from .tracer import trace

ROUTINE = ("Understand", "Break it down", "Spot the patterns", "Plan", "Build", "Check")
TOP_SAFE = 3.5          # y below which other content must stay while the tracker is tucked
_TUCK_TOP = 3.93        # top edge of the tucked strip
_DONE = INK


class StepTracker(VGroup):
    """Six pills in a row; one lights up. See the module docstring for the API."""

    def __init__(self, steps=ROUTINE, font_size=19, pill_h=0.38, **kw):
        super().__init__(**kw)
        self.steps = steps
        self.current = 0
        self.pills = VGroup()
        self.chevrons = VGroup()
        for i, name in enumerate(steps, start=1):
            label = Text(f"{i}  {name}", font=UI, font_size=font_size, color=MUTED)
            bg = RoundedRectangle(corner_radius=pill_h / 2, width=label.width + 0.45, height=pill_h,
                                  fill_color=PANEL, fill_opacity=1, stroke_color=PANEL_EDGE, stroke_width=1.5)
            label.move_to(bg)
            pill = VGroup(bg, label)
            pill.bg, pill.label = bg, label
            self.pills.add(pill)
        parts = []
        for i, p in enumerate(self.pills):
            if i:
                ch = Text("›", font=UI, font_size=font_size + 4, color=MUTED)
                self.chevrons.add(ch)
                parts.append(ch)
            parts.append(p)
        row = VGroup(*parts).arrange(RIGHT, buff=0.14)
        if row.width > 13.4:
            row.scale_to_fit_width(13.4)
        self.add(self.pills, self.chevrons)
        self.move_to(ORIGIN)
        self.set_z_index(20)

    # ---- lighting up a step
    def _colours(self, i):
        out = []
        for k in range(1, len(self.pills) + 1):
            if k == i:
                out.append((ACCENT, ACCENT, BG))
            elif k < i:
                out.append((PANEL, PANEL_EDGE, _DONE))
            else:
                out.append((PANEL, PANEL_EDGE, MUTED))
        return out

    def step_anim(self, i, run_time=0.6):
        """Animation that lights up step i (1-based; 0 = none). Earlier steps show as done."""
        self.current = i
        anims = []
        for pill, (fill, stroke, ink) in zip(self.pills, self._colours(i)):
            anims.append(pill.bg.animate.set_fill(fill, opacity=1).set_stroke(stroke))
            anims.append(pill.label.animate.set_color(ink))
        return AnimationGroup(*anims, run_time=run_time)

    def set_step(self, scene, i, run_time=0.6):
        scene.play(self.step_anim(i, run_time))

    def set_step_now(self, i):
        """Light up step i with no animation (e.g. before the tracker is first faded in)."""
        self.current = i
        for pill, (fill, stroke, ink) in zip(self.pills, self._colours(i)):
            pill.bg.set_fill(fill, opacity=1).set_stroke(stroke)
            pill.label.set_color(ink)
        return self

    # ---- placing it
    def place_tucked(self):
        """Move it (no animation) into the strip along the top edge."""
        self.move_to([0, _TUCK_TOP - self.height / 2, 0])
        return self

    def tuck(self, scene, run_time=0.8):
        scene.play(self.animate.move_to([0, _TUCK_TOP - self.height / 2, 0]), run_time=run_time)

    def untuck(self, scene, to=ORIGIN, run_time=0.8):
        scene.play(self.animate.move_to(to), run_time=run_time)


def step_tracker(steps=ROUTINE, tucked=False, step=0):
    """The six-step routine tracker. tucked=True builds it already in the top strip; step lights one up."""
    t = StepTracker(steps)
    t.set_step_now(step)
    if tucked:
        t.place_tucked()
    return t


# ---------------------------------------------------------------- editors that change while you watch
def editor(code, filename="lab.py", width=7.2, font_size=20, min_lines=0, first_line=1, menu=True,
           hidden=False, **kw):
    ed = IdleEditor(code, filename, width=width, font_size=font_size, min_lines=min_lines, menu=menu,
                    hidden=hidden, **kw)
    ed._kw = dict(filename=filename, width=width, font_size=font_size, min_lines=min_lines,
                  first_line=first_line, menu=menu, **kw)
    if first_line != 1:
        _renumber(ed, first_line)
    return ed


def _renumber(ed, first_line):
    for i, old in enumerate(list(ed.numbers.submobjects)):
        num = Text(str(first_line + i), font="Consolas", font_size=ed.fs * 0.8, color="#9a9aa8")
        num.scale(ed.k)
        num.move_to([ed.gutter.get_right()[0] - 0.12 * ed.k, old.get_center()[1], 0], aligned_edge=RIGHT)
        num.set_z_index(2)
        num.set_opacity(old.get_fill_opacity())
        ed.numbers.submobjects[i] = num
    ed.first_line = first_line


def rewrite_editor(scene, ed, new_code, cps=14, gap=0.15, run_time=0.9):
    """Change ed's code to new_code on screen. Returns the new editor (which replaces ed in the scene)."""
    kw = dict(ed._kw)
    new = editor(new_code, **kw)
    new.scale(ed.k)
    new.move_to(ed.frame.get_center())
    old_src, new_src = ed.lines_src, new.lines_src
    sm = difflib.SequenceMatcher(None, old_src, new_src, autojunk=False)
    kept = {}
    for a, b, size in sm.get_matching_blocks():
        for d in range(size):
            kept[a + d] = b + d
    added = [j for j in range(len(new_src)) if j not in kept.values()]
    removed = [i for i in range(len(old_src)) if i not in kept]
    anims = []
    for i, j in kept.items():
        dy = new.line_y(j + 1) - ed.line_y(i + 1)
        if abs(dy) > 1e-6 and len(ed.code[i]):
            anims.append(ed.code[i].animate.shift(UP * dy))
    # (fade by opacity, not FadeOut: FadeOut on a child would split the editor apart in the scene)
    for i in removed:
        if len(ed.code[i]):
            anims.append(ed.code[i].animate.set_opacity(0))
    if len(new_src) < len(old_src):
        anims += [ed.numbers[i].animate.set_opacity(0) for i in range(len(new_src), len(old_src))]
    if anims:
        scene.play(*anims, run_time=run_time)
    # swap in the new editor: kept lines visible, added lines hidden, then typed in
    for j in added:
        new.code[j].set_opacity(0)
    for j in range(len(old_src), len(new_src)):
        if j in added:
            new.numbers[j].set_opacity(0)
    scene.remove(*ed.get_family())
    scene.add(new)
    for j in added:
        new.numbers[j].set_opacity(1)
        new.type_line(scene, j + 1, cps)
        scene.wait(gap)
    for j in range(len(old_src), len(new_src)):
        new.numbers[j].set_opacity(1)
    return new


def view_steps(steps, first_line, last_line=None):
    out = []
    for st in steps:
        if st.line < first_line or (last_line is not None and st.line > last_line):
            continue
        out.append(_replace(st, line=st.line - first_line + 1))
    return out


def quick_run(scene, shell, code, inputs=(), filename="lab.py", run_time=0.4):
    steps = trace(code, inputs, path=f"C:/DISC112 Labs/{filename}")
    shell.restart(scene, filename)
    for st in steps:
        for kind, text in st.output:
            shell.write(scene, text, kind, run_time=run_time)
        if st.error:
            for line in st.error_lines:
                shell.write(scene, line, "err", run_time=0.3)
    return steps


class CompactMemory(MemoryPanel):
    """MemoryPanel with shorter rows, for layouts with little height."""

    def __init__(self, *a, row_h=0.44, box_h=0.38, top=0.62, **kw):
        super().__init__(*a, **kw)
        self.row_h, self.box_h, self.top = row_h, box_h, top

    def _row_pos(self, i):
        tl = self.bg.get_corner(UL)
        return np.array([tl[0] + 0.3, tl[1] - self.top - i * self.row_h, 0])

    def set_var(self, name, v):
        new = name not in self.rows
        anim = super().set_var(name, v)
        if new:
            self.rows[name]["box"].stretch_to_fit_height(self.box_h)
        return anim


def fade_out_all(scene, *mobs, run_time=1.0):
    """FadeOut that also works after IdleEditor.replace_line (whose FadeOut of one line splits the editor into
    loose parts in the scene, so a plain FadeOut(editor) leaves a ghost copy behind)."""
    leaves = []
    for m in mobs:
        for f in m.get_family():
            if not f.submobjects and f not in leaves:
                leaves.append(f)
    on_screen = set(id(x) for x in scene.get_mobject_family_members())
    leaves = [f for f in leaves if id(f) in on_screen]
    if leaves:
        scene.play(*[FadeOut(f) for f in leaves], run_time=run_time)
    for m in mobs:
        scene.remove(*m.get_family())
