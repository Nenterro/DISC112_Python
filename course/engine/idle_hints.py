"""IDLE's typing hints, drawn to match IDLE 3.12 (idlelib checked against the venv's Python 3.12):

* calltip(...)          the call tip: typing '(' after a function name pops up a Label with
                        background "#ffffd0", black text, relief SOLID, borderwidth 1, in the editor's own font
                        (idlelib/calltip_w.py). Its top-left corner sits just under the line, 2 px right of the '('
                        (CalltipWindow.get_position). Text = calltip.get_argspec(func): the parameters, then the
                        first line of the docstring. Closes when ')' is typed; Ctrl+\\ shows it again.
* completion_list(...)  the Tab completion list (idlelib/autocomplete_w.py): a Tk Listbox (10 rows, the default
                        UI font) with a scrollbar on the right. It holds ALL the names IDLE knows, alphabetically
                        (built-ins + keywords + names in the shell's running program, no leading '_'), scrolled so
                        the first match is selected and visible (Tk `see`). It sits under the line, left edge at the
                        start of the word, or above the line when there isn't room below.
* idle_names(...)       that list, worked out the way autocomplete.fetch_completions does it.

Editor lines are 1-based (like IdleEditor); shell rows are 0-based (like IdleShell.row).
"""
import builtins
import keyword

from manim import *

from .idle import IdleEditor, IdleShell, MONO, UI, highlight_python, mono_markup

TIP_BG = "#ffffd0"          # calltip_w.CalltipWindow.showcontents
SELECT_BG = "#0078d7"       # Windows' selection colour (the Listbox default selectbackground)


# ---------------------------------------------------------------- geometry shared by editor and shell
def _geom(win, line):
    """(x of the centre of column 0, y of the line's centre, column width, line height), all scaled."""
    k = win.k
    a = win.anchor(line)
    cw, lh = win.cw * k, win.lh * k
    return a[0] + cw, a[1], cw, lh


def char_left(win, line, col):
    x0, _, cw, _ = _geom(win, line)
    return x0 + (col - 0.5) * cw


def line_bottom(win, line):
    _, y, _, lh = _geom(win, line)
    return y - lh / 2


def line_top(win, line):
    _, y, _, lh = _geom(win, line)
    return y + lh / 2


# ---------------------------------------------------------------- the call tip
def calltip(win, line, col, text, fs=None, max_right=6.95, min_left=-6.95):
    """IDLE's call tip for the '(' at column `col` of `line` in an IdleEditor or IdleShell.

    `text` is exactly what idlelib.calltip.get_argspec gives (lines separated by '\\n').
    The tip uses the window's own monospace font. If it would run off the right of the frame, it is drawn
    smaller (never below 70%), then moved left. Returns a VGroup with .box, .rows and .cols(i, c0, c1).
    """
    k = win.k
    fs = fs or win.fs
    rows_src = text.split("\n")
    cw0 = win.cw * fs / win.fs          # column width at this font size (before scaling)
    lh0 = win.lh * fs / win.fs
    pad_x, pad_y = 0.07, 0.05
    rows = VGroup()
    for i, src in enumerate(rows_src):
        g = mono_markup([(src, "#000000")], fs, np.array([0, -i * lh0, 0]))
        rows.add(g if len(g) else VGroup(Dot(radius=0.001).set_opacity(0).move_to([0, -i * lh0, 0])))
    width = max(len(s) for s in rows_src) * cw0 + 2 * pad_x
    height = len(rows_src) * lh0 + 2 * pad_y
    box = Rectangle(width=width, height=height, fill_color=TIP_BG, fill_opacity=1, stroke_color=BLACK,
                    stroke_width=1.2)
    # column 0 of row 0 sits at (cw0, 0) in mono_markup's frame; put the box's top-left around that
    box.move_to([cw0 / 2 - pad_x + width / 2, lh0 / 2 + pad_y - height / 2, 0])
    tip = VGroup(box, rows)
    tip.scale(k, about_point=box.get_corner(UL))
    top_left = np.array([char_left(win, line, col) + 0.025 * k, line_bottom(win, line), 0])
    tip.shift(top_left - box.get_corner(UL))
    if tip.get_right()[0] > max_right:
        s = max(0.7, (max_right - tip.get_left()[0]) / tip.width)
        tip.scale(s, about_point=box.get_corner(UL))
        if tip.get_right()[0] > max_right:
            tip.shift(LEFT * (tip.get_right()[0] - max_right))
    if tip.get_left()[0] < min_left:
        tip.shift(RIGHT * (min_left - tip.get_left()[0]))
    tip.set_z_index(9)
    rows.set_z_index(10)
    tip.box, tip.rows, tip.src = box, rows, rows_src
    scale = box.width / width

    def cols(i, c0, c1, color=ACCENT_RING, buff=0.03):
        """An outline round columns [c0, c1) of tip row i (for pointing at one part of the tip)."""
        cw = cw0 * scale
        lh = lh0 * scale
        left = box.get_left()[0] + pad_x * scale + c0 * cw
        y = box.get_top()[1] - pad_y * scale - (i + 0.5) * lh
        r = RoundedRectangle(corner_radius=0.04, width=(c1 - c0) * cw + 2 * buff, height=lh * 1.02,
                             stroke_color=color, stroke_width=3)
        r.move_to([left + (c1 - c0) * cw / 2, y, 0]).set_z_index(11)
        return r

    def part(i, sub, occurrence=0, color=ACCENT_RING):
        src = rows_src[i]
        start = -1
        for _ in range(occurrence + 1):
            start = src.index(sub, start + 1)
        return cols(i, start, start + len(sub), color)

    tip.cols, tip.part = cols, part
    return tip


ACCENT_RING = "#e07b00"     # orange outline that reads on the pale yellow tip and on white


# ---------------------------------------------------------------- the completion list
_KWDS = sorted([s for s in keyword.kwlist if s not in {"True", "False", "None"}] + ["match", "case"])


def idle_names(own=()):
    """The names in IDLE's Tab list in the shell or editor, as autocomplete.fetch_completions builds them:
    dir() of builtins + the running program's names, plus keywords, sorted, without names starting with '_'."""
    names = set(vars(builtins)) | set(own)
    big = sorted(list(names) + _KWDS)
    return [s for s in big if s[:1] != "_"]


def tk_see_top(index, top=0, lines=10):
    """Where a Tk Listbox scrolls to for `see(index)` (tkListbox.c, COMMAND_SEE)."""
    diff = top - index
    if diff > 0:
        return index if diff <= lines // 3 else index - (lines - 1) // 2
    diff = index - (top + lines - 1)
    if diff > 0:
        return top + diff if diff <= lines // 3 else index - (lines - 1) // 2
    return top


def first_match(names, start):
    """autocomplete_w._binary_search: the first name >= start."""
    for i, s in enumerate(names):
        if s >= start:
            return i
    return len(names) - 1


def completion_list(win, line, col, start, own=(), lines=10, selected=None, width_cols=15, fs=None, prev_top=0):
    """IDLE's Tab completion list for the word that begins at column `col` of `line` and has been typed as `start`.

    Shows the 10 visible rows of the real list (scrolled the way Tk does), with `selected` (default: the first
    name that starts with `start`) highlighted. `prev_top` is where the list was scrolled before (the .top of
    the previous list, when typing more letters moves the selection). Returns a VGroup with .names (visible names), .items
    {name: row group} and .selected.
    """
    k = win.k
    names = idle_names(own)
    sel = names.index(selected) if selected else first_match(names, start)
    top = max(0, min(tk_see_top(sel, prev_top, lines), len(names) - lines))
    visible = names[top:top + lines]
    row_h = win.lh * k * 0.92
    fs = (fs or win.fs * 0.78) * k
    width = width_cols * win.cw * k
    sb_w = 0.2 * k
    body = Rectangle(width=width + sb_w, height=lines * row_h + 0.08 * k, fill_color=WHITE, fill_opacity=1,
                     stroke_color="#7a7a7a", stroke_width=1.2)
    x_left = body.get_left()[0] + 0.1 * k
    y_top = body.get_top()[1] - 0.04 * k
    items, rows = {}, VGroup()
    hl = VGroup()
    for i, nm in enumerate(visible):
        y = y_top - (i + 0.5) * row_h
        is_sel = (top + i) == sel
        t = MarkupText(f'<span foreground="#ffffff">|</span>{nm}', font=UI, font_size=fs,
                       color=WHITE if is_sel else "#000000")
        bar = t[0]          # a '|' sentinel, so every row sits on the same baseline
        t.shift(np.array([x_left, y, 0]) - np.array([bar.get_left()[0], bar.get_center()[1], 0]))
        t.remove(bar)
        if is_sel:
            hl = Rectangle(width=width - 0.04 * k, height=row_h, fill_color=SELECT_BG, fill_opacity=1,
                           stroke_width=0).move_to([body.get_left()[0] + 0.02 * k + (width - 0.04 * k) / 2, y, 0])
        items[nm] = t
        rows.add(t)
    track = Rectangle(width=sb_w, height=body.height, fill_color="#f0f0f0", fill_opacity=1, stroke_color="#7a7a7a",
                      stroke_width=0.8).align_to(body, RIGHT).align_to(body, UP)
    usable = body.height - 2 * sb_w
    th = max(0.12 * k, usable * lines / len(names))
    thumb = Rectangle(width=sb_w * 0.6, height=th, fill_color="#c2c2c2", fill_opacity=1, stroke_width=0)
    thumb.move_to([track.get_center()[0], track.get_top()[1] - sb_w - usable * top / len(names) - th / 2, 0])
    arrows = VGroup(
        Triangle(fill_color="#606060", fill_opacity=1, stroke_width=0).scale(0.04 * k).move_to(
            [track.get_center()[0], track.get_top()[1] - sb_w / 2, 0]),
        Triangle(fill_color="#606060", fill_opacity=1, stroke_width=0).scale(0.04 * k).rotate(PI).move_to(
            [track.get_center()[0], track.get_bottom()[1] + sb_w / 2, 0]))
    g = VGroup(body, hl, rows, track, thumb, arrows)
    # under the line, left edge at the start of the word; above the line if it doesn't fit below
    x = char_left(win, line, col)
    below = line_bottom(win, line)
    win_bottom = win.body.get_bottom()[1]
    win_top = win.body.get_top()[1]
    space_below = below - win_bottom
    space_above = win_top - line_top(win, line)
    if space_below >= g.height or space_above < g.height:
        g.move_to([x, below, 0], aligned_edge=UL)
    else:
        g.move_to([x, line_top(win, line), 0], aligned_edge=DL)
    g.set_z_index(12)          # drawn over a call tip, as the newer popup window is
    rows.set_z_index(13)
    g.names, g.items, g.selected, g.top = visible, items, names[sel], top
    return g


# ---------------------------------------------------------------- typing helpers
def _colours(src):
    """IDLE colours for a line being typed (an unclosed string is coloured green to the end, as IDLE does)."""
    if src.count("'") % 2 == 1:
        segs = highlight_python(src + "'")
        t, c = segs[-1]
        segs = segs[:-1] + ([(t[:-1], c)] if len(t) > 1 else [])
        return segs
    return highlight_python(src) if src else []


def set_line(ed, n, src):
    """Change line n of an IdleEditor to `src` at once (no fade), keeping lines_src in sync."""
    old = ed.code[n - 1]
    new = mono_markup(_colours(src), ed.fs, ed.anchor(n)).set_z_index(2)
    new.scale(ed.k, about_point=ed.anchor(n))
    ed.lines_src[n - 1] = src
    ed.code.submobjects[n - 1] = new
    return old, new


def edit_line(scene, ed, n, src):
    old, new = set_line(ed, n, src)
    scene.remove(old)


def type_in_line(scene, ed, n, text, cps=14):
    """Type `text` at the end of editor line n, one character at a time."""
    base = ed.lines_src[n - 1]
    for i in range(1, len(text) + 1):
        edit_line(scene, ed, n, base + text[:i])
        scene.wait(1 / cps)


def backspace_line(scene, ed, n, count, cps=12):
    """Delete `count` characters from the end of editor line n, one at a time."""
    base = ed.lines_src[n - 1]
    for i in range(1, count + 1):
        edit_line(scene, ed, n, base[:-i])
        scene.wait(1 / cps)


def key_cap(text, fs=26):
    """A keyboard key, e.g. key_cap('Tab')."""
    t = Text(text, font=UI, font_size=fs, color="#222222", weight=BOLD)
    bg = RoundedRectangle(corner_radius=0.08, width=max(0.75, t.width + 0.36), height=t.height + 0.34,
                          fill_color="#f3f3f6", fill_opacity=1, stroke_color="#8a8fa3", stroke_width=2)
    t.move_to(bg)
    g = VGroup(bg, t)
    g.set_z_index(8)
    return g


def press(scene, cap, run_time=0.35):
    """Animate a key cap being pressed (it dips and darkens for a moment)."""
    scene.play(cap[0].animate.set_fill(color="#b8b8c6"), run_time=run_time / 2)
    scene.play(cap[0].animate.set_fill(color="#f3f3f6"), run_time=run_time / 2)
