"""Unit 1 · Video 4 — More operators: // % ** and round().  Builds on: 1.3.

New on screen: the pattern card (first explained here, with the "Remainder tricks" card).

Render:  ..\\.venv\\Scripts\\manim -qh u1_04_more_operators.py MoreOperators
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *            # noqa: E402,F403
from engine.tracer import trace      # noqa: E402
from engine.u1_03_helpers import *   # noqa: E402,F403
from engine.idle_hints import calltip, completion_list, idle_names, key_cap, press   # noqa: E402

N = dict(
    # ---- intro
    intro="In the last video, you used plus, minus, times and divide. "
          "In this video, four more tools for numbers.",
    intro2="Whole number division and the remainder, which answer questions like 'how many full boxes, "
           "and how many left over?'. Powers. And rounding, to the nearest rupee. "
           "You'll also meet your first pattern card.",
    # ---- sharing out
    sw1="Here's a problem from our shop. We have nine sweets, and we pack them into boxes of four. "
        "How many boxes can we fill? And how many sweets are left over?",
    sw2="Let's pack them. Four sweets fill the first box.",
    sw3="Four more fill the second box.",
    sw4="Only one sweet is left. That's not enough for another box. So: two full boxes, and one left over.",
    sw5="Ordinary division doesn't answer this. Nine divided by four is two point two five. "
        "But you can't sell a quarter of a box.",
    sw6="Python has two operators made for this. Two slashes is called floor division, or integer division. "
        "It gives the number of whole times four fits into nine. That's the quotient: two. Two full boxes.",
    sw7="The percent sign is called modulus, or mod for short. It gives the remainder: what's left over "
        "after the full boxes. Nine mod four is one.",
    sw8="Careful: in Python, the percent sign has nothing to do with percentages. To work out eight percent, "
        "you multiply by zero point zero eight. You'll do that in video one point eight.",
    sw9="This is exactly what your lab calculator asks for. With nine and four, the lab's sample output says: "
        "quotient is two, with a remainder of one.",
    sw10="Here's a handy check. Full boxes times the box size, plus what's left over, gives back what you started with. "
         "Two times four, plus one, is nine.",
    sw11="With two ints, both of these operators give an int, so there's no point zero to worry about.",
    # ---- dry run
    dw1="Now a bigger order. We have two hundred and fifty pens, and each box holds twelve. Let's dry run it.",
    dw2="Line one: pens gets two hundred and fifty.",
    dw3="Line two: per box gets twelve.",
    dw4="Line three. Right side first: pens, floor divided by per box. Two hundred and fifty, two slashes, twelve. "
        "Twenty twelves make two hundred and forty, and twenty one twelves would be too many. "
        "So twelve fits in twenty whole times. The boxes box gets twenty.",
    dw5="Line four: pens mod per box. Twenty full boxes use two hundred and forty pens, "
        "so ten are left over. The left over box gets ten.",
    dw6="Line five prints twenty.",
    dw7="And line six prints ten. Twenty full boxes, and ten pens left over. "
        "Check: twenty times twelve is two hundred and forty, plus ten is two hundred and fifty.",
    # ---- the clock
    ck1="The remainder has another very useful job: anything that goes round in a cycle, like the days of the week. "
        "It works like a clock. What matters is what's left over after the full rounds.",
    ck2="Let's number the days, starting at zero. Monday is zero, Tuesday is one, and so on, up to Sunday, which is six. "
        "After six, it wraps round to zero again.",
    ck3="Today is Thursday, day three. What day will it be fifty four days from now?",
    ck4="Every seven days, we come back to the same day. So full weeks don't change anything. "
        "Fifty four, floor divided by seven, is seven: that's seven full weeks, "
        "and they bring us right back round to Thursday.",
    ck5="Fifty four mod seven is five: five extra days. From Thursday, count five: "
        "Friday, Saturday, Sunday, Monday, Tuesday.",
    ck6="In Python, we do it in one line: today plus days, in brackets, then mod seven. "
        "Three plus fifty four is fifty seven. Fifty seven mod seven is one. Day one: Tuesday.",
    ck7="Mod seven takes away all the full weeks and keeps what's left over, "
        "so the answer is always from zero to six: always a real day.",
    ck8="Notice the brackets. Mod is on the same level as times and divide, so it goes before plus. "
        "Without the brackets, Python works out fifty four mod seven first, which is five, then adds three, and gets eight. "
        "There's no day eight.",
    ck9="Your lab numbers the days from one to seven, instead of zero to six. "
        "That needs one small extra step, and we'll work it out together in the lab guide.",
    ck10="One more remainder trick: mod two tells you whether a whole number is even or odd. "
         "An even number splits into pairs with nothing left over, so mod two gives zero. "
         "An odd number always has one left over. You'll use this in unit four.",
    # ---- pattern card
    pt1="Before we go on, a new tool. You've now seen the same small trick solve three different problems: "
        "sweets in boxes, pens in boxes, and days of the week. That's what we call a pattern.",
    pt2="A pattern is a reusable way of solving a common kind of problem. "
        "Most lab tasks turn out to be a few patterns in different clothes. "
        "Once you recognise the pattern, you already know the shape of the code.",
    pt3="In this course, each pattern gets a card like this one. At the top, the pattern's name: remainder tricks.",
    pt4="Under it, the idea in one line. Floor division counts the full groups. Mod gives what's left over.",
    pt5="Then a code skeleton: the shape of the code. The three underscores are blanks. "
        "You fill them in with the values or boxes from your own problem.",
    pt6="Full boxes: something, floor divided by the group size. Left over: the same two, with mod. "
        "The day: today plus days, in brackets, mod seven. And even or odd: mod two.",
    pt7="At the bottom: where you'll use it. Your lab calculator, the weekdays task, and odd and even numbers later on.",
    pt8="Whenever a pattern comes back, in a lab guide or a later video, its card comes back too. "
        "By the end of the course, these cards are your toolbox.",
    # ---- powers
    pw1="Next, powers. Two stars means 'to the power of'. Nine to the power of four means four nines, "
        "multiplied together: nine times nine times nine times nine.",
    pw2="That's six thousand five hundred and sixty one. It's the exact line in your lab calculator: "
        "nine raised to the power of four is six five six one.",
    pw3="If you use Excel, you might reach for the caret, the little hat symbol. Don't. In Python, the caret means "
        "something completely different. Nine caret four gives thirteen. No error message, just a wrong answer. "
        "For powers, always use two stars.",
    pw4="Powers come before times and divide. That's the O in BODMAS: orders, which means powers. "
        "So two times three to the power of two is two times nine: eighteen.",
    # ---- round
    rd1="Last video, you saw that floats can show tiny surprises. Here's one from a real lab task: converting dollars "
        "to rupees. The rate is two hundred and seventy seven point one nine rupees to the dollar, "
        "and the customer has twelve dollars.",
    rd2="Three thousand three hundred and twenty six point two seven nine nine nine, and so on. "
        "That's the tiny float surprise. The exact answer is point two eight. And nobody pays in such tiny fractions.",
    rd3="round, with one number in its brackets, rounds to the nearest whole number. "
        "Here, the nearest rupee: three thousand three hundred and twenty six. The answer is an int.",
    rd4="round can take a second number, after a comma: how many decimal places to keep. "
        "round of rupees, comma, two keeps two decimal places: three thousand three hundred and twenty six point two eight. "
        "Rupees and paisa.",
    rd5="round gives you a new value. It doesn't change the box. The rupees box still holds the long number. "
        "To keep the rounded value, store it in a box: rounded gets round of rupees.",
    # ---- IDLE's hints (calltip and Tab completion)
    ih1="You don't have to memorise what goes inside round's brackets. "
        "IDLE gives you two hints while you type, and you'll see them on your own screen too. "
        "Here's a new shell, with rupees stored again.",
    ih2="The first hint is the Tab key. Type the start of a name, r o u, and press Tab. "
        "Only one name starts with r o u, so IDLE fills in the rest: round.",
    ih3="The second hint appears when you type the open bracket: a small yellow box under the line, "
        "called a calltip. It shows what goes in the brackets.",
    ih4="The first word, number, is the value you want to round.",
    ih5="Then, after a comma, n digits: how many decimal places to keep. "
        "Equals None means you're allowed to leave it out. That's why round of rupees, on its own, worked.",
    ih6="Under that is the first line of Python's own description of round.",
    ih7="Now the value to round. Type r, and press Tab. Many names start with r, so IDLE opens a list "
        "of every name it knows, in alphabetical order, at the first one that starts with r.",
    ih8="Type u, and the list jumps to rupees. Your own names are in the list too, once they're stored. "
        "Press Enter, and IDLE writes rupees in full.",
    ih9="Now a comma, and one decimal place. When you type the closing bracket, the calltip closes. "
        "Press Enter: three thousand three hundred and twenty six point three.",
    ih10="So: the calltip shows what goes in the brackets, and Tab spells names exactly.",
    rd6="One more thing to know. When a number is exactly halfway, like two point five, Python rounds to the even neighbour. "
        "round of two point five gives two, and round of three point five gives four. "
        "It only happens at exactly point five, and it rarely matters in a lab. But now it won't surprise you.",
    # ---- bug hunt
    bh1="Bug hunt. This program should print how many full boxes the pens fill, and how many pens are left over. "
        "We already know the answers: twenty and ten. Let's dry run it.",
    bh2="Line one: pens gets two hundred and fifty.",
    bh3="Line two: per box gets twelve.",
    bh4="Line three. Pens divided by per box. Two hundred and fifty divided by twelve is twenty point eight three three, "
        "and so on. The boxes box gets a float.",
    bh5="That's the clue. A number of full boxes should be a whole number. You can't fill point eight of a box.",
    bh6="Line four: the remainder is ten, which is right.",
    bh7="Line five prints the long float. No error message, just a wrong answer.",
    bh8="And line six prints ten.",
    bh9="The bug is on line three: one slash, ordinary division, which always gives a float. "
        "The fix is two slashes, floor division, which counts the full boxes. Let's run it again.",
    bh10="Twenty, and ten. One slash when you want the exact answer, like an average. "
         "Two slashes when you want to count whole things.",
    # ---- predict
    pr1="Your turn. A delivery takes one hundred and thirty five minutes. Dry run this program on paper, "
        "and write down exactly what the shell shows. Watch out for one slash, and two.",
    pr2="Pause the video now.",
    pr3="Let's check. Line one: minutes gets one hundred and thirty five.",
    pr4="Line two prints a calculation. One slash: one hundred and thirty five divided by sixty is two point two five. "
        "That's two and a quarter hours.",
    pr5="Line three: hours gets minutes floor divided by sixty. Sixty fits into one hundred and thirty five two whole times. "
        "Two full hours.",
    pr6="Line four: extra gets minutes mod sixty. Two hours use one hundred and twenty minutes, so fifteen are left over.",
    pr7="Line five prints two.",
    pr8="Line six prints fifteen.",
    pr9="Two point two five, then two, then fifteen. The delivery takes two hours and fifteen minutes. "
        "If you got all three, well done.",
    # ---- recap
    rc1="Let's recap. Two slashes, floor division, gives how many whole times one number fits into another. "
        "Nine floor divided by four is two.",
    rc2="The percent sign, mod, gives the remainder: what's left over. Nine mod four is one. It's not a percentage.",
    rc3="Mod is perfect for cycles. Today plus days, in brackets, mod seven, gives the day of the week. "
        "And mod two tells you even or odd.",
    rc4="Two stars is a power. Nine to the power of four is six thousand five hundred and sixty one. "
        "Never the caret.",
    rc5="round of a number gives the nearest whole number, and round with a comma and two keeps two decimal places. "
        "Exactly halfway goes to the even number.",
    rc5b="And IDLE's hints: after a function's open bracket, the calltip shows what goes inside. "
         "Tab finishes a name, or opens a list to choose from.",
    rc6="And you met your first pattern card: remainder tricks.",
    rc7="In the next video, we turn from numbers to text, with strings.",
)

PENS = """pens = 250
per_box = 12
boxes = pens // per_box
left_over = pens % per_box
print(boxes)
print(left_over)
"""
BUG = PENS.replace("pens // per_box", "pens / per_box")
PREDICT = """minutes = 135
print(minutes / 60)
hours = minutes // 60
extra = minutes % 60
print(hours)
print(extra)
"""
SKELETON = """boxes = ___ // ___       # full groups
left_over = ___ % ___    # what's left over
day = (___ + ___) % 7    # wrap round the week
odd_even = ___ % 2       # 0: even, 1: odd"""
ROUND_TIP = "(number, ndigits=None)\nRound a number to a given precision in decimal digits."   # get_argspec(round)
DAYS = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def sweet(color):
    return Circle(radius=0.22, fill_color=color, fill_opacity=1, stroke_color=WHITE, stroke_width=2)


def open_box(w=2.4, h=1.0):
    c = "#c8a06a"
    return VGroup(Line(LEFT * w / 2 + UP * h / 2, LEFT * w / 2 + DOWN * h / 2, color=c, stroke_width=6),
                  Line(LEFT * w / 2 + DOWN * h / 2, RIGHT * w / 2 + DOWN * h / 2, color=c, stroke_width=6),
                  Line(RIGHT * w / 2 + DOWN * h / 2, RIGHT * w / 2 + UP * h / 2, color=c, stroke_width=6))


class MoreOperators(NarratedScene):

    def construct(self):
        for title, part in [("Intro", self.intro), ("Sharing out: // and %", self.sharing),
                            ("A dry run with // and %", self.dry_run), ("% and the week: what day will it be?", self.clock),
                            ("Patterns: the pattern card", self.pattern), ("Powers: **", self.powers),
                            ("Rounding: round()", self.rounding), ("Bug hunt: / instead of //", self.bug_hunt),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    def layout(self, code, filename, rows=4, mem_h=3.0, min_lines=6, mem_fs=24, box_w=2.9, label_w=2.15):
        ed = IdleEditor(code, filename, width=6.6, font_size=24, menu=True, min_lines=min_lines)
        ed.to_corner(UL, buff=0.4).shift(DOWN * 0.15)
        mem = MemoryPanel(width=6.4, height=mem_h, font_size=mem_fs, label_w=label_w, box_w=box_w).to_corner(UR, buff=0.4)
        sh = IdleShell(width=6.4, rows=rows, font_size=18, menu=True).to_corner(DR, buff=0.4)
        self.work_at = ed.frame.get_corner(DL) + DOWN * 0.4 + RIGHT * 0.3
        return ed, mem, sh, Walkthrough(self, ed, mem, sh)

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 4", "More operators", "//   %   **   and round()")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ // and %
    def sharing(self):
        head = caption("Sharing out: 9 sweets, boxes of 4", 40, ACCENT).to_edge(UP, buff=0.45)
        cols = ["#ff6b6b", "#ffc94d", "#4fd17f", "#5aa9ff", "#c58cff", "#ff9e4d", "#ff6b6b", "#4fd17f", "#5aa9ff"]
        sweets = VGroup(*[sweet(c) for c in cols]).arrange(RIGHT, buff=0.25).move_to(UP * 1.9)
        boxes = VGroup(open_box(), open_box()).arrange(RIGHT, buff=0.8).move_to(LEFT * 2.2 + DOWN * 0.1)
        spare = DashedVMobject(Circle(radius=0.55, color=MUTED), num_dashes=16).next_to(boxes, RIGHT, buff=1.2)
        with self.voice(N["sw1"]):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(s, scale=0.5) for s in sweets], lag_ratio=0.15), run_time=1.5)
            self.play(Create(boxes), Create(spare))

        def fill(i, group):
            targets = VGroup(*[s.copy() for s in group]).arrange(RIGHT, buff=0.1)
            targets.move_to(boxes[i]).align_to(boxes[i], DOWN).shift(UP * 0.12)
            return [s.animate.move_to(t) for s, t in zip(group, targets)]

        with self.voice(N["sw2"]):
            self.play(LaggedStart(*fill(0, sweets[:4]), lag_ratio=0.25), run_time=1.6)
            n1 = caption("1", 30, ACCENT).next_to(boxes[0], DOWN, buff=0.2)
            self.play(FadeIn(n1))
        with self.voice(N["sw3"]):
            self.play(LaggedStart(*fill(1, sweets[4:8]), lag_ratio=0.25), run_time=1.6)
            n2 = caption("2", 30, ACCENT).next_to(boxes[1], DOWN, buff=0.2)
            self.play(FadeIn(n2))
        with self.voice(N["sw4"]):
            self.play(sweets[8].animate.move_to(spare))
            l1 = caption("2 full boxes", 30, INK).next_to(boxes, DOWN, buff=0.7)
            l2 = caption("1 left over", 30, INK).next_to(spare, DOWN, buff=0.45).match_y(l1)
            self.play(FadeIn(l1), FadeIn(l2))
        pic = VGroup(sweets, boxes, spare, n1, n2, l1, l2)
        self.play(pic.animate.scale(0.62).to_edge(LEFT, buff=0.5).shift(DOWN * 0.1))
        sh = IdleShell(width=6.6, rows=7, font_size=26, menu=True).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.35)
        with self.voice(N["sw5"]):
            self.play(FadeIn(sh))
            sh.ask(self, "9 / 4", "2.25")
        with self.voice(N["sw6"]):
            sh.ask(self, "9 // 4", "2")
            self.play(Circumscribe(l1, color=ACCENT, buff=0.08), Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        with self.voice(N["sw7"]):
            sh.ask(self, "9 % 4", "1")
            self.play(Circumscribe(l2, color=ACCENT, buff=0.08), Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        names = VGroup(
            VGroup(code_chip("//", 34), caption("floor division: how many whole times", 26)).arrange(RIGHT, buff=0.3),
            VGroup(code_chip("%", 34), caption("mod: the remainder, what's left over", 26)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, buff=0.25, aligned_edge=LEFT).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(names))
        with self.voice(N["sw8"]):
            no = VGroup(code_chip("%", 30), caption("is not a percentage", 26, RED)).arrange(RIGHT, buff=0.25)
            no.next_to(head, DOWN, buff=0.3).to_edge(LEFT, buff=0.5)   # clear of the shell
            self.play(FadeIn(no))
            self.wait(2)
        self.play(FadeOut(no))
        quote = VGroup(caption("S2 Lab 9 · Simple Calculator, sample output", 22, MUTED),
                       caption("Where quotient is 2 with a remainder of 1", 28, INK)).arrange(DOWN, buff=0.15)
        quote.scale_to_fit_width(min(quote.width, sh.get_left()[0] + 7.11 - 1.1))   # clear of the shell on the right
        quote.next_to(head, DOWN, buff=0.25).to_edge(LEFT, buff=0.5)
        with self.voice(N["sw9"]):
            self.play(FadeIn(quote))
            self.wait(1)
        self.play(FadeOut(quote))
        check = caption("check:  2 × 4 + 1 = 9", 30, ACCENT).next_to(head, DOWN, buff=0.35)
        with self.voice(N["sw10"]):
            self.play(FadeIn(check))
        with self.voice(N["sw11"]):
            sh.ask(self, "type(9 // 4)", "<class 'int'>")
        self.clear(head, pic, sh, shown(sh), names, check)

    # ------------------------------------------------------------------ dry run
    def dry_run(self):
        ed, mem, sh, wt = self.layout(PENS, "pens.py")
        steps = trace(PENS)
        with self.voice(N["dw1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "pens.py")
        wt.step(steps[0], say=N["dw2"])
        wt.step(steps[1], say=N["dw3"])
        calc_step(self, wt, steps[2], ["pens // per_box", "250 // 12", "20"], self.work_at, say=N["dw4"],
                  looks=[("pens", "250", 0), ("per_box", "12", 0)])
        calc_step(self, wt, steps[3], ["pens % per_box", "250 % 12", "10"], self.work_at, say=N["dw5"],
                  looks=[("pens", "250", 0), ("per_box", "12", 0)])
        wt.step(steps[4], say=N["dw6"], lookup="boxes")
        with self.voice(N["dw7"]):
            wt.step(steps[5], lookup="left_over", pause=0.3)
            chk = caption("check:  20 × 12 + 10 = 250", 28, ACCENT).move_to(self.work_at, aligned_edge=UL)
            self.play(FadeIn(chk), ed.clear_pointer())
        self.clear(ed, mem, sh, shown(sh), mem.contents(), chk)

    # ------------------------------------------------------------------ the week
    def clock(self):
        head = caption("% and the week", 40, ACCENT).to_edge(UP, buff=0.45)
        centre = LEFT * 3.6 + DOWN * 0.45
        r = 2.25
        ring = Circle(radius=r, color=PANEL_EDGE, stroke_width=3).move_to(centre)
        labels = VGroup()
        for k, d in enumerate(DAYS):
            ang = PI / 2 - k * TAU / 7
            pos = centre + r * np.array([np.cos(ang), np.sin(ang), 0])
            lab = VGroup(Text(str(k), font=MONO, font_size=30, color=ACCENT),
                         Text(d, font=UI, font_size=22, color=INK)).arrange(DOWN, buff=0.04)
            disc = Circle(radius=0.48, fill_color=PANEL, fill_opacity=1, stroke_color=PANEL_EDGE, stroke_width=2)
            labels.add(VGroup(disc, lab).move_to(pos))
        hub = Dot(centre, radius=0.08, color=ACCENT)

        def pointer_at(k):
            ang = PI / 2 - k * TAU / 7
            return Line(centre, centre + (r - 0.62) * np.array([np.cos(ang), np.sin(ang), 0]), color=ACCENT,
                        stroke_width=6)

        ptr = pointer_at(3)
        with self.voice(N["ck1"]):
            self.play(FadeIn(head))
            self.play(Create(ring), FadeIn(hub))
        with self.voice(N["ck2"]):
            for lab in labels:
                self.play(FadeIn(lab, scale=0.6), run_time=0.45)
            wrap = CurvedArrow(labels[6].get_left() + UP * 0.2, labels[0].get_left() + LEFT * 0.05,
                               angle=-PI / 4, color=MUTED)
            self.play(Create(wrap))
            self.wait(0.6)
            self.play(FadeOut(wrap))
        x0 = 0.6
        q = VGroup(caption("today: day 3 (Thursday)", 28), caption("in 54 days: which day?", 28)).arrange(
            DOWN, buff=0.2, aligned_edge=LEFT).move_to([x0, 2.4, 0], aligned_edge=UL)
        with self.voice(N["ck3"]):
            self.play(Create(ptr), labels[3][0].animate.set_stroke(ACCENT, width=4))
            self.play(FadeIn(q))
        weeks = VGroup(code_chip("54 // 7", 30), caption("→  7", 30), caption("full weeks", 24, MUTED))
        weeks.arrange(RIGHT, buff=0.25).next_to(q, DOWN, buff=0.5, aligned_edge=LEFT)
        extra = VGroup(code_chip("54 % 7", 30), caption("→  5", 30), caption("extra days", 24, MUTED))
        extra.arrange(RIGHT, buff=0.25).next_to(weeks, DOWN, buff=0.3, aligned_edge=LEFT)
        with self.voice(N["ck4"]):
            self.play(FadeIn(weeks[0]))
            self.wait(1.2)
            self.play(FadeIn(weeks[1]))
            def lap_text(n):
                return caption(f"{n} weeks" if n != 1 else "1 week", 28, ACCENT).next_to(labels, DOWN, buff=0.15)
            laps = lap_text(0)
            lap_lab = VGroup()
            self.add(laps)
            for i in range(7):
                self.play(Rotate(ptr, -TAU, about_point=centre), run_time=0.55, rate_func=linear)
                new = lap_text(i + 1)
                self.remove(laps)
                self.add(new)
                laps = new
            self.play(FadeIn(weeks[2]))
        with self.voice(N["ck5"]):
            self.play(FadeIn(extra[:2]))
            for k in range(4, 9):
                self.play(Rotate(ptr, -TAU / 7, about_point=centre), run_time=0.5)
                self.play(Circumscribe(labels[k % 7][0], shape=Circle, color=ACCENT, buff=0.04), run_time=0.45)
            self.play(FadeIn(extra[2]), labels[1][0].animate.set_stroke(ACCENT, width=5))
        self.play(FadeOut(VGroup(laps, lap_lab)))
        code = code_chip("day = (today + days) % 7", 30).next_to(extra, DOWN, buff=0.55, aligned_edge=LEFT)
        w = Working(["(3 + 54) % 7", "57 % 7", "1"], fs=28).next_to(code, DOWN, buff=0.3, aligned_edge=LEFT)
        with self.voice(N["ck6"]):
            self.play(FadeIn(code))
            play_working(self, w, marks={0: "(3 + 54)", 1: "57 % 7"}, gap=0.4)
            tue = caption("Tuesday", 28, ACCENT).next_to(w.rows[-1], RIGHT, buff=0.3)
            self.play(FadeIn(tue), Circumscribe(labels[1][0], shape=Circle, color=ACCENT, buff=0.04))
        with self.voice(N["ck7"]):
            rng = caption("always 0 to 6", 26, ACCENT).next_to(labels, DOWN, buff=0.15)
            self.play(FadeIn(rng), *[Circumscribe(l[0], shape=Circle, color=ACCENT, buff=0.04) for l in labels])
        self.play(FadeOut(VGroup(q, weeks, extra, w, tue)))
        sh = IdleShell(width=6.2, rows=5, font_size=26, menu=True).move_to([x0, 2.4, 0], aligned_edge=UL)
        code.generate_target()
        code.target.next_to(sh, DOWN, buff=0.4, aligned_edge=LEFT)
        with self.voice(N["ck8"]):
            self.play(FadeIn(sh), MoveToTarget(code))
            sh.ask(self, "3 + 54 % 7", "8")
            sh.ask(self, "(3 + 54) % 7", "1")
            self.play(Circumscribe(chip_part(code, "day = (today + days) % 7", "(today + days)"), color=ACCENT, buff=0.05))
        with self.voice(N["ck9"]):
            lab = caption("Lab: days numbered 1 to 7  →  lab guide", 26, MUTED).next_to(code, DOWN, buff=0.4,
                                                                                         aligned_edge=LEFT)
            self.play(FadeIn(lab))
            self.wait(1)
        self.play(FadeOut(VGroup(ring, labels, hub, ptr, rng, code, lab)), FadeOut(VGroup(sh, shown(sh))))
        sh = IdleShell(width=8, rows=5, font_size=28, menu=True).next_to(head, DOWN, buff=0.5)
        with self.voice(N["ck10"]):
            self.play(FadeIn(sh))
            sh.ask(self, "14 % 2", "0")
            sh.ask(self, "15 % 2", "1")
            ev = VGroup(caption("0: even", 28, TYPE_COL["str"]), caption("1: odd", 28, TYPE_COL["int"])).arrange(
                RIGHT, buff=0.8).next_to(sh, DOWN, buff=0.4)
            self.play(FadeIn(ev))
        self.clear(head, sh, shown(sh), ev)

    # ------------------------------------------------------------------ the pattern card
    def pattern(self):
        head = caption("Patterns", 40, ACCENT).to_edge(UP, buff=0.45)
        three = VGroup(caption("9 sweets, boxes of 4", 26), caption("250 pens, boxes of 12", 26),
                       caption("54 days from Thursday", 26)).arrange(RIGHT, buff=0.7).next_to(head, DOWN, buff=0.6)
        same = caption("the same trick:  //  and  %", 30, ACCENT).next_to(three, DOWN, buff=0.5)
        with self.voice(N["pt1"]):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in three], lag_ratio=0.5), run_time=2)
            self.play(FadeIn(same))
        defn = VGroup(caption("A pattern: a reusable way of solving", 30, INK),
                      caption("a common kind of problem", 30, INK)).arrange(DOWN, buff=0.15).next_to(same, DOWN, buff=0.7)
        with self.voice(N["pt2"]):
            self.play(FadeIn(defn))
            self.wait(1)
        self.play(FadeOut(VGroup(three, same, defn)))
        card = pattern_card("Remainder tricks", "// counts the full groups;  % gives what's left over", SKELETON,
                            used_in="S2 Lab 9 calculator  ·  S2 Lab 9A weekdays  ·  odd and even (unit 4)",
                            width=11.0, code_fs=26)
        card.next_to(head, DOWN, buff=0.35)
        if card.get_bottom()[1] < -3.85:
            card.scale_to_fit_height(3.85 + card.get_top()[1] - 0.05)
            card.next_to(head, DOWN, buff=0.35)

        def ring_round(m):
            return SurroundingRectangle(m, color=ACCENT, buff=0.08, corner_radius=0.06, stroke_width=3).set_z_index(5)

        body = card[2]
        with self.voice(N["pt3"]):
            self.play(FadeIn(card[0]), FadeIn(card[1]), FadeIn(body[0]), FadeIn(card.name))
            r = ring_round(card.name)
            self.play(Create(r))
        with self.voice(N["pt4"]):
            self.play(FadeIn(card.idea))
            self.play(Transform(r, ring_round(card.idea)))
        code_block = body[3]
        with self.voice(N["pt5"]):
            self.play(FadeIn(code_block[0]))
            self.play(LaggedStart(*[FadeIn(l) for l in card.code], lag_ratio=0.4), run_time=1.6)
            self.play(Transform(r, ring_round(code_block)))
            blanks = VGroup(*[chip_like for chip_like in self.blank_marks(card)])
            self.play(FadeOut(r), Create(blanks))
            self.wait(0.8)
            self.play(FadeOut(blanks))
        with self.voice(N["pt6"]):
            for line in card.code:
                hl = ring_round(line)
                self.play(Create(hl), run_time=0.5)
                self.wait(1.3)
                self.play(FadeOut(hl), run_time=0.3)
        with self.voice(N["pt7"]):
            self.play(FadeIn(card.used_in))
            r = ring_round(card.used_in)
            self.play(Create(r))
        with self.voice(N["pt8"]):
            self.play(FadeOut(r))
            self.wait(1)
        self.clear(head, card)

    def blank_marks(self, card):
        out = []
        for line_src, line in zip(SKELETON.split("\n"), card.code):
            start = 0
            while True:
                i = line_src.find("___", start)
                if i < 0:
                    break
                a = len(line_src[:i].replace(" ", ""))
                out.append(SurroundingRectangle(VGroup(*line[a:a + 3]), color=ACCENT, buff=0.03, stroke_width=3))
                start = i + 3
        return out

    # ------------------------------------------------------------------ powers
    def powers(self):
        head = caption("Powers: **", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = IdleShell(width=7.0, rows=6, font_size=28, menu=True).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        with self.voice(N["pw1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.prompt(self)
            sh.write(self, "9 ** 4\n", "in")
            expand = caption("9 × 9 × 9 × 9", 36, INK).next_to(sh, RIGHT, buff=0.8).shift(UP * 0.6)
            self.play(FadeIn(expand))
        with self.voice(N["pw2"]):
            sh.write(self, "6561\n", "out")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
            lab = VGroup(caption("S2 Lab 9 sample output:", 22, MUTED),
                         caption("9 raised to the power of 4 is 6561", 24, INK)).arrange(DOWN, buff=0.12,
                                                                                         aligned_edge=LEFT)
            lab.next_to(expand, DOWN, buff=0.6).align_to(expand, LEFT)
            self.play(FadeIn(lab))
        with self.voice(N["pw3"]):
            sh.ask(self, "9 ^ 4", "13")
            bad = caption("^ is not a power", 30, RED).next_to(lab, DOWN, buff=0.6).align_to(lab, LEFT)
            self.play(FadeIn(bad), Circumscribe(sh.content[-1], color=RED, buff=0.06))
        self.play(FadeOut(VGroup(expand, lab, bad)))
        lad = VGroup(
            VGroup(caption("1", 26, ACCENT), code_chip("( )", 26), caption("brackets", 26)),
            VGroup(caption("2", 26, ACCENT), code_chip("**", 26), caption("powers  (the O)", 26)),
            VGroup(caption("3", 26, ACCENT), code_chip("*  /  //  %", 26), caption("times, divide", 26)),
            VGroup(caption("4", 26, ACCENT), code_chip("+  -", 26), caption("add, subtract", 26)),
        )
        for row in lad:
            row.arrange(RIGHT, buff=0.3)
        lad.arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(sh, RIGHT, buff=0.6).align_to(sh, UP)
        w = Working(["2 * 3 ** 2", "2 * 9", "18"], fs=30).next_to(lad, DOWN, buff=0.5, aligned_edge=LEFT)
        with self.voice(N["pw4"]):
            self.play(LaggedStart(*[FadeIn(row, shift=LEFT * 0.2) for row in lad], lag_ratio=0.3), run_time=1.6)
            self.play(Circumscribe(lad[1], color=ACCENT, buff=0.08))
            play_working(self, w, marks={0: "3 ** 2", 1: "2 * 9"}, gap=0.3)
            sh.ask(self, "2 * 3 ** 2", "18")
        self.clear(head, sh, shown(sh), lad, w)

    # ------------------------------------------------------------------ round
    def rounding(self):
        head = caption("Rounding: round()", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = IdleShell(width=9.0, rows=9, font_size=26, menu=True).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.5)
        side_x = sh.get_right()[0] + 0.4
        with self.voice(N["rd1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.ask(self, "rupees = 277.19 * 12")
        with self.voice(N["rd2"]):
            sh.ask(self, "print(rupees)", "3326.2799999999997")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06), run_time=1.5)
        with self.voice(N["rd3"]):
            sh.ask(self, "round(rupees)", "3326")
            n1 = VGroup(code_chip("round(rupees)", 26), caption("nearest whole number", 22, MUTED)).arrange(DOWN, buff=0.12)
            n1.move_to([side_x, 1.5, 0], aligned_edge=LEFT)
            self.play(FadeIn(n1))
        with self.voice(N["rd4"]):
            sh.ask(self, "round(rupees, 2)", "3326.28")
            n2 = VGroup(code_chip("round(rupees, 2)", 26), caption("2 decimal places", 22, MUTED)).arrange(DOWN, buff=0.12)
            n2.next_to(n1, DOWN, buff=0.5, aligned_edge=LEFT)
            self.play(FadeIn(n2))
        with self.voice(N["rd5"]):
            sh.ask(self, "print(rupees)", "3326.2799999999997")
            self.wait(0.8)
            sh.ask(self, "rounded = round(rupees)")
            sh.ask(self, "print(rounded)", "3326")
        self.play(FadeOut(VGroup(sh, shown(sh), n1, n2)))
        self.idle_hints(head)
        sh = IdleShell(width=8.0, rows=5, font_size=28, menu=True).next_to(head, DOWN, buff=0.5)
        with self.voice(N["rd6"]):
            self.play(FadeIn(sh))
            sh.ask(self, "round(2.5)", "2")
            sh.ask(self, "round(3.5)", "4")
            note = caption("exactly .5  →  the even neighbour", 30, ACCENT).next_to(sh, DOWN, buff=0.45)
            self.play(FadeIn(note))
        self.clear(head, sh, shown(sh), note)

    # ------------------------------------------------------------------ IDLE's hints (inside the round chapter)
    def idle_hints(self, head):
        """Tab completion and the calltip, as IDLE 3.12 really shows them (see engine/idle_hints.py).
        idlelib.calltip.get_argspec(round) == ROUND_TIP; in a shell holding only rupees, 'rou' completes
        straight to round, and 'r' opens the list at raise."""
        sub = caption("IDLE's hints", 34, ACCENT).to_edge(UP, buff=0.45)
        sh = IdleShell(width=11.0, rows=5, font_size=26, menu=True).next_to(sub, DOWN, buff=0.35).to_edge(LEFT, buff=0.5)
        own = ("rupees",)
        with self.voice(N["ih1"]):
            self.play(FadeOut(head), FadeIn(sub), FadeIn(sh))
            sh.ask(self, "rupees = 277.19 * 12")
        tab = key_cap("Tab", 30).next_to(sh, RIGHT, buff=0.35).align_to(sh, UP).shift(DOWN * 0.9)
        with self.voice(N["ih2"], caption="The first hint is the Tab key. Type the start of a name, rou, and press Tab. "
                                          "Only one name starts with rou, so IDLE fills in the rest: round."):
            sh.prompt(self)
            sh.write(self, "rou", "in", type_speed=0.3)
            self.wait(0.6)
            self.play(FadeIn(tab, shift=LEFT * 0.2), run_time=0.5)
            press(self, tab)
            sh.write(self, "nd", "in", type_speed=0.06)
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=ACCENT, buff=0.05))
        row = sh.row
        with self.voice(N["ih3"]):
            self.play(FadeOut(tab), run_time=0.4)
            sh.write(self, "(", "in")
            tip = calltip(sh, row, sh.col - 1, ROUND_TIP)
            self.wait(0.3)
            self.play(FadeIn(tip), run_time=0.3)
            self.wait(1.0)
        with self.voice(N["ih4"]):
            r = tip.part(0, "number")
            self.play(Create(r))
        with self.voice(N["ih5"], caption="Then, after a comma, ndigits: how many decimal places to keep. "
                                          "=None means you're allowed to leave it out. "
                                          "That's why round(rupees), on its own, worked."):
            self.play(Transform(r, tip.part(0, "ndigits")))
            self.wait(1.2)
            self.play(Transform(r, tip.part(0, "=None")))
        with self.voice(N["ih6"]):
            self.play(Transform(r, tip.cols(1, 0, len(tip.src[1]))))
        self.play(FadeOut(r))
        with self.voice(N["ih7"]):
            word_col = sh.col
            sh.write(self, "r", "in", type_speed=0.3)
            self.play(FadeIn(tab, shift=LEFT * 0.2), run_time=0.4)
            press(self, tab)
            # Real IDLE/Tk opens the list scrolled so the selected name is the TOP row: Listbox.see() runs while
            # the popup is still withdrawn (checked with idlelib.autocomplete_w on 3.12, Windows). The engine
            # default (prev_top=0) assumes a laid-out list, so start the scroll at the selection itself.
            lst = completion_list(sh, row, word_col, "r", own=own, prev_top=idle_names(own).index("raise"))
            self.add(lst)
            self.wait(0.8)
            self.play(Circumscribe(lst.items["raise"], color=ACCENT, buff=0.04))
        with self.voice(N["ih8"]):
            sh.write(self, "u", "in", type_speed=0.3)
            lst2 = completion_list(sh, row, word_col, "ru", own=own, prev_top=lst.top)
            self.remove(lst)
            self.add(lst2)
            self.wait(0.6)
            self.play(Circumscribe(lst2.items["rupees"], color=ACCENT, buff=0.04))
            self.wait(1.2)
            enter = key_cap("Enter", 30).move_to(tab)
            self.play(FadeOut(tab), FadeIn(enter), run_time=0.4)
            press(self, enter)
            self.remove(lst2)
            sh.write(self, "pees", "in", type_speed=0.06)
            self.play(FadeOut(enter), run_time=0.4)
        with self.voice(N["ih9"], caption="Now a comma, and one decimal place. When you type the closing bracket, "
                                          "the calltip closes. Press Enter: 3326.3."):
            sh.write(self, ", 1", "in", type_speed=0.3)
            self.wait(0.3)
            sh.write(self, ")", "in")
            self.remove(tip)
            self.wait(0.8)
            sh.write(self, "\n", "in")
            sh.write(self, "3326.3\n", "out")
        with self.voice(N["ih10"]):
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
            self.wait(0.5)
        self.play(FadeOut(VGroup(sh, shown(sh))), FadeOut(sub), FadeIn(head))

    # ------------------------------------------------------------------ bug hunt
    def bug_hunt(self):
        ed, mem, sh, wt = self.layout(BUG, "pens.py", mem_fs=22, box_w=3.4, label_w=1.95)
        steps = trace(BUG, path="C:/DISC112 Labs/pens.py")
        exp = VGroup(caption("expected:", 26, MUTED), caption("20 full boxes, 10 left over", 26, INK)).arrange(RIGHT, buff=0.25)
        exp.move_to(self.work_at, aligned_edge=UL)
        with self.voice(N["bh1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.play(FadeIn(exp))
        self.play(exp.animate.scale(0.8).to_edge(DOWN, buff=0.35).align_to(exp, LEFT))
        sh.restart(self, "pens.py")
        wt.step(steps[0], say=N["bh2"])
        wt.step(steps[1], say=N["bh3"])
        calc_step(self, wt, steps[2], ["pens / per_box", "250 / 12", "20.833333333333332"], self.work_at,
                  say=N["bh4"], looks=[("pens", "250", 0), ("per_box", "12", 0)])
        with self.voice(N["bh5"]):
            self.play(Circumscribe(mem.row("boxes"), color=RED, buff=0.06), run_time=1.5)
            self.play(Circumscribe(mem.tag("boxes"), color=RED, buff=0.05))
        wt.step(steps[3], say=N["bh6"])
        wt.step(steps[4], say=N["bh7"], lookup="boxes")
        wt.step(steps[5], say=N["bh8"], lookup="left_over")
        with self.voice(N["bh9"]):
            self.play(ed.clear_pointer())
            self.play(Create(sl := ed.span_of(3, "/", color=RED)))
            self.wait(1.5)
            self.play(FadeOut(sl))
            ed.replace_line(self, 3, "boxes = pens // per_box")
            self.play(sh.reset(), mem.reset())
        with self.voice(N["bh10"]):
            sh.restart(self, "pens.py")
            for st in trace(PENS):
                wt.step(st, pause=0.25)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=ACCENT, buff=0.06))
        self.clear(ed, mem, sh, shown(sh), mem.contents(), exp)

    # ------------------------------------------------------------------ predict
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "predict.py", width=7.0, font_size=28, menu=True).move_to(UP * 0.1)
        with self.voice(N["pr1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        bar = pause_bar().next_to(ed, DOWN, buff=0.4)
        with self.voice(N["pr2"]):
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar), FadeOut(head))
        ed2, mem, sh, wt = self.layout(PREDICT, "predict.py", mem_h=2.6)
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "predict.py")
        steps = trace(PREDICT)
        wt.step(steps[0], say=N["pr3"])
        calc_step(self, wt, steps[1], ["minutes / 60", "135 / 60", "2.25"], self.work_at, say=N["pr4"],
                  looks=[("minutes", "135", 0)])
        calc_step(self, wt, steps[2], ["minutes // 60", "135 // 60", "2"], self.work_at, say=N["pr5"],
                  looks=[("minutes", "135", 0)])
        calc_step(self, wt, steps[3], ["minutes % 60", "135 % 60", "15"], self.work_at, say=N["pr6"],
                  looks=[("minutes", "135", 0)])
        wt.step(steps[4], say=N["pr7"], lookup="hours")
        wt.step(steps[5], say=N["pr8"], lookup="extra")
        with self.voice(N["pr9"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-3:]), color=ACCENT, buff=0.08))
        self.wait(0.6)
        self.clear(ed2, mem, sh, shown(sh), mem.contents())

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(code_chip("9 // 4", 26), caption("→ 2", 28), caption("floor division: how many whole times", 28)),
            VGroup(code_chip("9 % 4", 26), caption("→ 1", 28), caption("mod: the remainder (not a percentage)", 28)),
            VGroup(code_chip("day = (today + days) % 7", 26), code_chip("___ % 2", 26), caption("→ 0 even, 1 odd", 28)),
            VGroup(code_chip("9 ** 4", 26), caption("→ 6561", 28), caption("power  (never ^)", 28)),
            VGroup(code_chip("round(rupees)", 26), code_chip("round(rupees, 2)", 26),
                   caption("exactly .5 → the even neighbour", 28)),
            VGroup(caption("IDLE's hints:", 28), code_chip("round(", 26), caption("→ calltip", 28),
                   key_cap("Tab", 22), caption("→ finish a name, or a list", 28)),
            VGroup(caption("Pattern card:", 28), caption("Remainder tricks", 28, ACCENT)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows = VGroup(*rows).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(head, DOWN, buff=0.4)
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1]), ("rc3", [2]), ("rc4", [3]), ("rc5", [4]), ("rc5b", [5]),
                         ("rc6", [6])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Strings: text vs numbers", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc7"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
