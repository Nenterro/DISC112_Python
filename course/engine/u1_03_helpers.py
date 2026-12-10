"""Helpers for videos 1.3 and 1.4 (arithmetic): Python's working for a calculation, shown one stage at a time.

Working(stages): a column of code chips. stages[0] is the expression as written; each later stage is the same
expression after one more piece has been worked out, ending with the answer.
calc_step(...): a Walkthrough step for an assignment whose right side is a calculation: right side first
(values looked up from memory fly into the working), then the answer flies into its box.
"""
from contextlib import ExitStack

from .idle import *   # noqa: F401,F403


def glyph_slice(text, sub, occurrence=0):
    """Glyph indices [a, b) of `sub` inside a code chip of `text` (spaces have no glyphs)."""
    start = -1
    for _ in range(occurrence + 1):
        start = text.index(sub, start + 1)
    a = len(text[:start].replace(" ", ""))
    b = len(text[:start + len(sub)].replace(" ", ""))
    return a, b


def chip_part(chip, text, sub, occurrence=0):
    a, b = glyph_slice(text, sub, occurrence)
    return VGroup(*chip[1][a:b])


class Working(VGroup):
    """Stages of a calculation, one per row, each later row starting with an arrow."""

    def __init__(self, stages, fs=26, buff=0.16, **kw):
        super().__init__(**kw)
        self.stages = list(stages)
        self.chips = []
        rows = []
        for i, s in enumerate(self.stages):
            arrow = Text("→", font=UI, font_size=fs + 2, color=MUTED)
            chip = code_chip(s, fs)
            row = VGroup(arrow, chip).arrange(RIGHT, buff=0.22)
            if i == 0:
                arrow.set_opacity(0)
            rows.append(row)
            self.chips.append(chip)
        self.rows = VGroup(*rows).arrange(DOWN, buff=buff, aligned_edge=LEFT)
        self.add(self.rows)

    def part(self, i, sub, occurrence=0):
        return chip_part(self.chips[i], self.stages[i], sub, occurrence)

    def mark(self, i, sub, occurrence=0, color=ACCENT):
        return SurroundingRectangle(self.part(i, sub, occurrence), color=color, buff=0.05,
                                    corner_radius=0.04, stroke_width=3).set_z_index(5)


def play_working(scene, w, marks=None, gap=0.5, row_time=0.7):
    """Show w's rows one at a time. marks[i] = substring of stage i to outline before stage i+1 appears."""
    marks = marks or {}
    scene.play(FadeIn(w.rows[0], shift=RIGHT * 0.2), run_time=row_time)
    for i in range(1, len(w.rows)):
        box = None
        if i - 1 in marks:
            sub = marks[i - 1]
            box = w.mark(i - 1, *sub) if isinstance(sub, tuple) else w.mark(i - 1, sub)
            scene.play(Create(box), run_time=0.6)
            scene.wait(gap)
        scene.play(FadeIn(w.rows[i], shift=DOWN * 0.15), run_time=row_time)
        if box is not None:
            scene.play(FadeOut(box), run_time=0.3)
        scene.wait(gap)


def calc_step(scene, wt, st, stages, at, looks=(), marks=None, say=None, fs=24, pause=0.8, keep=False,
              gap=0.5, beats=None):
    """Walkthrough step for `name = <calculation>`.

    stages: the right side as written, then Python's working, ending with the answer.
    at: where the working's top-left corner goes.
    looks: [(var, sub_in_stage_1, occurrence)]: the boxes the right side reads; each value flies from its box
           into stage 1 (so stage 1 must be stage 0 with the names replaced by values).
    marks: {i: substring of stage i worked out next}.
    beats: instead of one `say`, narration per row: {0: text spoken from the start (pointer, lookups),
           i: text spoken from when row i's mark appears}. Each beat runs until the next one starts; the last
           one also covers storing the answer. A beat may be (text, pre, hold): wait `pre` seconds before the
           mark appears and `hold` more seconds before row i appears, so each lands as the narration says it.
    Returns the Working (still on screen when keep=True)."""
    if say:
        with scene.voice(say):
            return calc_step(scene, wt, st, stages, at, looks, marks, None, fs, pause, keep, gap)
    beats = dict(beats or {})
    stack = ExitStack()

    def beat(i):
        if i not in beats:
            return 0, 0
        b = beats[i] if isinstance(beats[i], tuple) else (beats[i], 0, 0)
        stack.close()
        stack.enter_context(scene.voice(b[0]))
        return b[1], b[2]

    beat(0)
    ed, mem, sh = wt.ed, wt.mem, wt.sh
    marks = dict(marks or {})
    scene.play(ed.point_to(st.line), run_time=0.8)
    scene.wait(0.3)
    w = Working(stages, fs=fs)
    w.move_to(at, aligned_edge=UL)
    scene.play(FadeIn(w.rows[0], shift=RIGHT * 0.2), run_time=0.7)
    scene.wait(gap)
    start = 1
    look_boxes = VGroup()
    if looks:
        ghosts = VGroup()
        # the chip for stage 1 appears first, with blank slots where the looked-up values will land
        slots = VGroup(*[w.part(1, sub, occ) for _, sub, occ in looks])
        for s in slots:
            s.set_opacity(0)
        scene.play(FadeIn(w.rows[1], shift=DOWN * 0.15), run_time=0.6)
        for (var, sub, occ), slot in zip(looks, slots):
            lb = SurroundingRectangle(mem.box(var), color=ACCENT, buff=0.05).set_z_index(5)
            look_boxes.add(lb)
            scene.play(Create(lb), run_time=0.5)
            ghost = mem.value_mob(var).copy().set_z_index(6)
            ghosts.add(ghost)
            scene.add(ghost)
            scene.play(ghost.animate.scale(slot.height / max(ghost.height, 0.01)).move_to(slot), run_time=0.9)
        for s in slots:
            s.set_opacity(1)
        scene.remove(*ghosts)
        scene.play(FadeOut(look_boxes), run_time=0.3)
        scene.wait(gap)
        start = 2
    for i in range(start, len(w.rows)):
        pre, hold = beat(i)
        if pre:
            scene.wait(pre)
        box = None
        if i - 1 in marks:
            sub = marks[i - 1]
            box = w.mark(i - 1, *sub) if isinstance(sub, tuple) else w.mark(i - 1, sub)
            scene.play(Create(box), run_time=0.6)
            scene.wait(gap)
        if hold:
            scene.wait(hold)
        scene.play(FadeIn(w.rows[i], shift=DOWN * 0.15), run_time=0.7)
        if box is not None:
            scene.play(FadeOut(box), run_time=0.3)
        scene.wait(gap)
    for kind, text in st.output:
        sh.write(scene, text, kind)
    changed = [k for k, v in st.after.items() if k not in st.before or st.before[k] != v
               or type(st.before[k]) is not type(v)]
    answer = w.chips[-1][1]
    for name in changed:
        ghost = answer.copy().set_z_index(6)
        scene.add(ghost)
        is_new = name not in mem.rows
        anim = mem.set_var(name, st.after[name])
        box = mem.box(name)
        r = mem.rows[name]
        if is_new and r["value"].width * 1.4 > box.width * 0.95:
            # a long value (e.g. 20.833333333333332): the engine's FadeIn(scale=1.4) would spill out of its box
            anim = LaggedStart(FadeIn(r["label"], shift=RIGHT * 0.2), Create(r["box"]), FadeIn(r["value"]),
                               FadeIn(r["tag"]), lag_ratio=0.25, run_time=1.5)
        k = min(1.0, box.width * 0.85 / max(ghost.width, 0.01), box.height * 0.8 / max(ghost.height, 0.01))
        scene.play(ghost.animate.scale(k).move_to(box.get_center()).set_opacity(0), anim, run_time=1.5)
        scene.remove(ghost)
    stack.close()
    scene.wait(pause)
    if not keep:
        scene.play(FadeOut(w), run_time=0.5)
    return w


def pause_bar(fs=30):
    bars = VGroup(*[Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                    for _ in range(2)]).arrange(RIGHT, buff=0.15)
    return VGroup(bars, caption("Pause the video now", fs, ACCENT)).arrange(RIGHT, buff=0.3)


def type_chip(text, kind, fs=40, tag_scale=1.6):
    """A value written as code, with its type tag underneath (the same tag the Memory panel uses)."""
    chip = code_chip(text, fs)
    txt = Text(kind, font=MONO, font_size=24 * 0.62, color=BG)
    pill = RoundedRectangle(corner_radius=0.1, width=txt.width + 0.2, height=0.28,
                            fill_color=TYPE_COL[kind], fill_opacity=1, stroke_width=0)
    txt.move_to(pill)
    tag = VGroup(pill, txt).scale(tag_scale)
    return VGroup(chip, tag).arrange(DOWN, buff=0.3)


def shown(sh):
    """The shell text still on screen (sh.content also holds lines that scrolled away; fading those re-shows them)."""
    return VGroup(*[g for g in sh.line_groups if len(g)])
