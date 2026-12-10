"""Small drawing helpers shared by videos 1.8, 1.9 and 1.10 (hand working on paper, price tags, the
Windows error dialog IDLE shows for a SyntaxError, tick/cross marks, the pause bar)."""
from manim import *

from .idle import ACCENT, BG, INK, MONO, MUTED, PANEL, PANEL_EDGE, RED, TYPE_COL, UI, MemoryPanel, caption, code_chip

HAND = "Segoe Print"          # handwriting: anything written in this font was worked out by hand
PAPER = "#fbf6e6"
PAPER_EDGE = "#c9bf9f"
PEN = "#2b3a67"               # blue pen on paper
GOOD = TYPE_COL["str"]


class SnugMemoryPanel(MemoryPanel):
    """MemoryPanel whose new values never spill out of their box while appearing.

    The engine's set_var fades a new value in from 1.4x size; a long value (e.g. 255.00000000000003) then pokes out
    of its box for a moment. Same fix as calc_step in u1_03_helpers (video 1.4): long new values fade in at full size.
    """

    def set_var(self, name, v):
        is_new = name not in self.rows
        anim = super().set_var(name, v)
        if is_new:
            r = self.rows[name]
            if r["value"].width * 1.4 > r["box"].width * 0.95:
                anim = LaggedStart(FadeIn(r["label"], shift=RIGHT * 0.2), Create(r["box"]), FadeIn(r["value"]),
                                   FadeIn(r["tag"]), lag_ratio=0.25, run_time=1.5)
        return anim


def pause_bar(fs=30):
    bars = VGroup(*[Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                    for _ in range(2)]).arrange(RIGHT, buff=0.15)
    return VGroup(bars, caption("Pause the video now", fs, ACCENT)).arrange(RIGHT, buff=0.3)


def paper(width, height):
    return RoundedRectangle(corner_radius=0.12, width=width, height=height, fill_color=PAPER, fill_opacity=1,
                            stroke_color=PAPER_EDGE, stroke_width=2)


def hand(text, fs=26, color=PEN):
    return Text(text, font=HAND, font_size=fs, color=color)


def tick(fs=34):
    return Text("✓", font=UI, font_size=fs, color=GOOD)


def cross(fs=34):
    return Text("✗", font=UI, font_size=fs, color=RED)


def hand_sheet(lines, title=None, width=None, fs=26, buff=0.18):
    """A sheet of paper with handwritten lines. Returns (group, VGroup of the line Texts)."""
    body = VGroup(*[hand(t, fs) for t in lines]).arrange(DOWN, buff=buff, aligned_edge=LEFT)
    parts = [body]
    head = None
    if title:
        head = Text(title, font=UI, font_size=fs * 0.75, color="#7a6a4a", weight=BOLD)
        parts.insert(0, head)
    stack = VGroup(*parts).arrange(DOWN, buff=0.25, aligned_edge=LEFT)
    w = width or stack.width + 0.7
    sheet = paper(w, stack.height + 0.6)
    stack.move_to(sheet).align_to(sheet, LEFT).shift(RIGHT * 0.35)
    g = VGroup(sheet, stack)
    g.lines = body
    g.head = head
    return g


def invoice(rows, total, width=5.2, fs=26, title="INVOICE"):
    """A paper invoice. rows: [(label, amount)], total: (label, amount). Amounts are handwritten.
    Returns a group with .amounts (one Text per row, the total last) and .labels."""
    sheet_items = VGroup()
    head = Text(title, font=UI, font_size=fs * 0.9, color="#5a4a2a", weight=BOLD)
    labels, amounts = VGroup(), VGroup()
    lines = VGroup()
    for lab, amt in rows + [total]:
        l = Text(lab, font=UI, font_size=fs * 0.8, color="#3a3020")
        a = hand(amt, fs)
        labels.add(l)
        amounts.add(a)
    inner_w = width - 0.7
    y = 0
    for i, (l, a) in enumerate(zip(labels, amounts)):
        if i == len(labels) - 1:
            y -= 0.25
        l.move_to([0, y, 0], aligned_edge=LEFT)
        a.move_to([inner_w, y, 0], aligned_edge=RIGHT)
        y -= 0.55
    rule = Line([0, labels[-1].get_y() + 0.38, 0], [inner_w, labels[-1].get_y() + 0.38, 0], color="#3a3020",
                stroke_width=2)
    body = VGroup(labels, amounts, rule)
    stack = VGroup(head, body).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
    head.set_x(body.get_center()[0])
    sheet = paper(width, stack.height + 0.7)
    stack.move_to(sheet)
    g = VGroup(sheet, stack)
    g.amounts, g.labels, g.rule = amounts, labels, rule
    return g


def price_tag(price_text, off_text, fs=40):
    """A shop price tag with a red 'off' banner."""
    w, h = 3.4, 2.2
    pts = [[-w / 2 + 0.6, h / 2, 0], [w / 2, h / 2, 0], [w / 2, -h / 2, 0], [-w / 2 + 0.6, -h / 2, 0], [-w / 2, 0, 0]]
    shape = Polygon(*pts, fill_color="#fff8dc", fill_opacity=1, stroke_color="#b8a070", stroke_width=3)
    hole = Circle(radius=0.12, fill_color=BG, fill_opacity=1, stroke_color="#b8a070", stroke_width=2)
    hole.move_to([-w / 2 + 0.45, 0, 0])
    p = Text(price_text, font=UI, font_size=fs, color="#3a3020", weight=BOLD).move_to([0.3, 0.35, 0])
    band = RoundedRectangle(corner_radius=0.08, width=2.3, height=0.6, fill_color=RED, fill_opacity=1, stroke_width=0)
    band.move_to([0.3, -0.5, 0])
    o = Text(off_text, font=UI, font_size=fs * 0.7, color=WHITE, weight=BOLD).move_to(band)
    g = VGroup(shape, hole, p, band, o)
    g.price, g.off = p, VGroup(band, o)
    return g


def error_dialog(title, message, width=5.6):
    """The Windows message box that IDLE shows (tkinter messagebox.showerror): title bar, red error icon,
    the message, and an OK button."""
    width = max(width, Text(message, font=UI, font_size=19).width + 1.6)
    body = Rectangle(width=width, height=1.9, fill_color=WHITE, fill_opacity=1, stroke_width=0)
    strip = Rectangle(width=width, height=0.75, fill_color="#f0f0f0", fill_opacity=1, stroke_width=0)
    strip.align_to(body, DOWN)
    bar = Rectangle(width=width, height=0.42, fill_color="#ffffff", fill_opacity=1, stroke_width=0)
    bar.next_to(body, UP, buff=0)
    t = Text(title, font=UI, font_size=17, color="#222222").move_to(bar).align_to(bar, LEFT).shift(RIGHT * 0.2)
    x = Text("✕", font=UI, font_size=17, color="#444444").move_to(bar).align_to(bar, RIGHT).shift(LEFT * 0.2)
    icon_c = Circle(radius=0.27, fill_color="#d83b3b", fill_opacity=1, stroke_width=0)
    icon_x = Text("✕", font=UI, font_size=22, color=WHITE, weight=BOLD).move_to(icon_c)
    icon = VGroup(icon_c, icon_x).move_to(body.get_top() + DOWN * 0.6).align_to(body, LEFT).shift(RIGHT * 0.35)
    msg = Text(message, font=UI, font_size=19, color="#222222").next_to(icon, RIGHT, buff=0.3)
    btn_t = Text("OK", font=UI, font_size=17, color="#222222")
    btn = VGroup(RoundedRectangle(corner_radius=0.05, width=1.2, height=0.42, fill_color="#fdfdfd", fill_opacity=1,
                                  stroke_color="#0067c0", stroke_width=2), btn_t)
    btn_t.move_to(btn[0])
    btn.move_to(strip).align_to(strip, RIGHT).shift(LEFT * 0.3)
    frame = SurroundingRectangle(VGroup(bar, body), buff=0, stroke_color="#8a8fa3", stroke_width=1.5)
    g = VGroup(frame, body, strip, bar, t, x, icon, msg, btn)
    g.set_z_index(8)
    g.ok, g.msg = btn, msg
    return g


def error_mark(editor, n, col, word_start=None, color="#ff7777"):
    """IDLE's ERROR tag in the editor: a #ff7777 background behind the character at column `col` of line n
    (from word_start when the character is part of a name, as editor.colorize_syntax_error does)."""
    c0 = col if word_start is None else word_start
    cw, lh = editor.cw * editor.k, editor.lh * editor.k
    w = (col + 1 - c0) * cw
    r = Rectangle(width=w, height=lh * 0.95, fill_color=color, fill_opacity=1, stroke_width=0)
    r.move_to([editor.col_x(n, c0) - cw / 2 + w / 2, editor.line_y(n), 0])
    r.set_z_index(1.6)
    return r


def text_cursor(editor, n, col):
    """A thin text cursor just before column `col` of line n."""
    cw, lh = editor.cw * editor.k, editor.lh * editor.k
    ln = Line(UP * lh * 0.42, DOWN * lh * 0.42, color=BLACK, stroke_width=2)
    ln.move_to([editor.col_x(n, col) - cw / 2, editor.line_y(n), 0]).set_z_index(3)
    return ln
