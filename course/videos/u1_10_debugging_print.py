"""Unit 1 · Video 10 — D: Debugging wrong answers with print.  Builds on: 1.9.

First appearance of the debug print tool (print('DEBUG tax: ' + str(tax)): temporary, delete before submitting).
Logic errors; the four-step method (by hand, debug prints, first mismatch, fix + rerun + remove); the habit
'build a bit, run it, check it' quoted from the lab sheets.

Render:  ..\\.venv\\Scripts\\manim -qh u1_10_debugging_print.py DebuggingWithPrint
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402
from engine.u1_08_helpers import *  # noqa: E402,F403

N = dict(
    # ---- intro
    intro="In the last video, Python stopped, and told you what went wrong. In this video, we tackle a sneakier kind of bug. "
          "The program runs to the end, no red text appears, but the answer is wrong.",
    intro2="You'll learn a four-step method to find these bugs, using a new tool: the debug print. "
           "And you'll learn the habit that stops them piling up in the first place: build a bit, run it, check it.",
    # ---- a wrong answer, no error
    w1="Here's the task. An item's price is its cost plus the shop's profit. Sales tax is seventeen percent of the price. "
       "The bill is the price plus the tax. And members get ten percent off the bill.",
    w2="And here's a program someone wrote for it. Let's run it, with a cost of four hundred, and a profit of one hundred.",
    w3="Python starts at the top. The prompts appear, and we type four hundred for the cost, and one hundred for the profit. "
       "Then Python works through the calculations, one line at a time, and prints the answer.",
    w3b="Total to pay, Rs. five hundred and sixty seven point nine.",
    w4="No error message. No red text. The program ran from top to bottom. But is the answer right? "
       "Python can't tell you. Every line is valid Python, and Python did exactly what the code says. "
       "It just isn't what the task meant.",
    w5="This is called a logic error: the program runs, but the logic is wrong. "
       "Python can't find these for you. So you need a method.",
    # ---- step 1
    h1="Step one: work out the expected answer by hand, for one example, one step at a time. "
       "Use the same numbers: cost four hundred, profit one hundred.",
    h2="The price is cost plus profit: five hundred.",
    h3="Tax is seventeen percent of the price. One percent of five hundred is five, so seventeen percent is eighty five.",
    h4="The bill is five hundred plus eighty five: five hundred and eighty five.",
    h5="Then ten percent off. Ten percent of five eighty five is fifty eight point five. "
       "Five eighty five minus fifty eight point five is five hundred and twenty six point five.",
    h6="So the answer should be five twenty six point five, and the program said five sixty seven point nine. "
       "Something is wrong. But where? There are four calculations, and any of them could be the culprit.",
    # ---- step 2: debug prints
    d1="Step two: make the program show you its working. For that, we use a new tool: the debug print.",
    d2="A debug print is an extra print line that you add for yourself, not for the user. "
       "It shows what a variable holds at that moment in the program.",
    d3="Start the text with the word DEBUG, in capitals. It stands out in the output, and it makes the line easy to find later, "
       "when you delete it.",
    d4="Then the variable's name, so you know which value you're looking at. "
       "And then its value, joined on with str, the class way.",
    d5="Put one after each calculation. Now, when the program runs, it reports every value it works out, in order.",
    d6="In our walkthroughs, the Memory panel shows you the boxes. Real IDLE has no Memory panel. "
       "Debug prints are how you look inside the boxes in real IDLE.",
    d7="And they're temporary. When the bug is fixed, you delete them. The lab's checker compares your output exactly, "
       "so a leftover DEBUG line would cost you marks.",
    # ---- step 3: first mismatch
    f1="Step three: run it, with the same numbers as the hand working.",
    f2="This time, the shell shows the working. Watch it as it runs. We type the same inputs: four hundred, and one hundred. "
       "Then, straight after each calculation, its debug print reports the value: the price, then the tax, "
       "then the bill, then the total to pay. And last, the normal output line.",
    f3="Now compare each DEBUG line with the hand working, starting from the top.",
    f4="Price: five hundred. We expected five hundred. A match.",
    f5="Tax: sixty eight point zero. We expected eighty five. That's the first mismatch.",
    f6="The bill and the total to pay are wrong too. But look why. The bill is worked out from the tax, "
       "and the total from the bill. Once one value is wrong, everything worked out from it is wrong too.",
    f7="So ignore those for now. The first wrong value is the one that matters. "
       "The bug is in the line that worked it out.",
    # ---- step 4: fix and run again
    x1="So, look at the tax line. Tax equals cost times tax rate. But the task says seventeen percent of the price, "
       "not the cost. Python did exactly what we wrote. We wrote the wrong variable.",
    x2="The fix: price times tax rate. And run again, with the same numbers: four hundred, and one hundred.",
    x3="Price, five hundred. Tax, eighty five point zero. Bill, five eighty five point zero. All three match now. "
       "But the total to pay is five hundred and eighty four point nine. We expected five twenty six point five.",
    x4="Fixing one bug can uncover the next one. Now the first mismatch is the total to pay. "
       "Look at its line: bill times one, minus zero point one zero.",
    x5="Order of operations again. Python multiplies first. Bill times one is just the bill, "
       "and then it takes away zero point one. We meant: bill times, one minus zero point one. So it needs brackets.",
    x6="Fix it: brackets around one minus zero point one, so the subtraction happens first. "
       "Then run again, with the same numbers.",
    x7="Every DEBUG line matches the hand working, and the total to pay is five hundred and twenty six point five.",
    x8="Last step: delete the debug prints. They were only there for you. Then run once more, with the same numbers.",
    x9="Now the shell shows only what the task asks for: the two prompts, and the total to pay, "
       "five hundred and twenty six point five. No DEBUG lines left.",
    # ---- the method
    m1="Here's the whole method.",
    m2="One: work out the expected answer by hand, for one example.",
    m3="Two: add a debug print after each step.",
    m4="Three: run it, and find the first value that doesn't match your hand working.",
    m5="Four: fix that line, and run again. When everything matches, remove the debug prints.",
    # ---- build a bit
    b1="Even better than finding bugs is catching them the moment you make them. Your lab sheets say so, in these words.",
    b2="Write code bit by bit, and test run after each bit, to catch bugs as and when they occur. "
       "Print variables at every stage, to confirm that they contain the values they're supposed to contain.",
    b3="Here's what that looks like. Write the inputs, and the price. Add a debug print. Run it. "
       "We haven't written the tax or the bill yet, and that's fine. A program doesn't have to be finished to run. "
       "Python runs the lines that are there, and stops at the end.",
    b4="Price is five hundred. It matches the hand working, so this part is done.",
    b5="Now add the next bit: the tax, and its debug print. Run again, with the same inputs. "
       "This time there are two DEBUG lines to check: the price, which we already know is right, and the new one, the tax.",
    b6="Sixty eight point zero. Wrong. And you know exactly where to look: the line you just added. "
       "Fix it now, before you write anything else.",
    b6b="Price times tax rate. And run it again, with the same inputs.",
    b6c="Eighty five point zero. That matches the hand working, so this bit is done.",
    b7="When you only add a line or two at a time, a new bug can only be in those lines. "
       "When you write the whole program at once, it could be anywhere.",
    # ---- your turn
    y1="Your turn. This program converts dollars to rupees, at two hundred and eighty point two five rupees per dollar. "
       "The user typed twenty dollars. Here's the output, with its debug lines.",
    y2="Work out the expected values by hand, and find the first DEBUG line that doesn't match. "
       "Which line of code has the bug? Pause the video.",
    y3="By hand, dollars should be twenty point zero, and that matches. Rupees should be twenty times two eighty point two five: "
       "five thousand six hundred and five. But the debug line says three hundred point two five. That's the first mismatch.",
    y4="So the bug is on line four, where rupees is worked out. It adds the rate, instead of multiplying by it. "
       "Per dollar means multiply. With a star, the output is Rs. five thousand six hundred and five.",
    # ---- recap
    rc1="Let's recap. A logic error means the program runs, but gives the wrong answer. "
        "Python can't find it for you, because it did exactly what you wrote.",
    rc2="To find it: work out the expected answer by hand, add debug prints after each step, run it, "
        "and find the first value that doesn't match.",
    rc3="The bug is in the line that made the first wrong value. Fix it, run again, "
        "and remove the debug prints before you submit.",
    rc4="And build a bit at a time: write a little, run it, check the values, then add the next bit.",
    rc5="In the next video, we put it all together, with a routine for tackling any lab task.",
)

BUGGY = """tax_rate = 0.17
cost = int(input('Item cost:\\n'))
profit = int(input('Profit:\\n'))
price = cost + profit
tax = cost * tax_rate
bill = price + tax
to_pay = bill * 1 - 0.10
print('Total to pay: Rs. ' + str(to_pay))
"""
DEBUG = """tax_rate = 0.17
cost = int(input('Item cost:\\n'))
profit = int(input('Profit:\\n'))
price = cost + profit
print('DEBUG price: ' + str(price))
tax = cost * tax_rate
print('DEBUG tax: ' + str(tax))
bill = price + tax
print('DEBUG bill: ' + str(bill))
to_pay = bill * 1 - 0.10
print('DEBUG to_pay: ' + str(to_pay))
print('Total to pay: Rs. ' + str(to_pay))
"""
DEBUG_FIX1 = DEBUG.replace("tax = cost * tax_rate", "tax = price * tax_rate")
DEBUG_FIX2 = DEBUG_FIX1.replace("bill * 1 - 0.10", "bill * (1 - 0.10)")
CLEAN = BUGGY.replace("tax = cost * tax_rate", "tax = price * tax_rate").replace("bill * 1 - 0.10", "bill * (1 - 0.10)")
DEBUG_LINES = (5, 7, 9, 11)
INPUTS = ["400", "100"]
FILE = "bill.py"
CURRENCY = """rate = 280.25
dollars = float(input('Amount in $:\\n'))
print('DEBUG dollars: ' + str(dollars))
rupees = dollars + rate
print('DEBUG rupees: ' + str(rupees))
rounded = round(rupees)
print('Rs. ' + str(rounded))
"""
CURRENCY_FIX = CURRENCY.replace("dollars + rate", "dollars * rate")

TASK = ["price = cost + profit", "sales tax = 17% of the price", "bill = price + tax", "members get 10% off the bill"]
HAND = [("price", "500"), ("tax", "85"), ("bill", "585"), ("to_pay", "526.5")]


class DebuggingWithPrint(NarratedScene):

    def construct(self):
        for title, part in [("Intro", self.intro), ("A wrong answer, no error", self.wrong_answer),
                            ("Step 1: the answer by hand", self.by_hand),
                            ("Step 2: debug prints", self.debug_prints),
                            ("Step 3: find the first mismatch", self.first_mismatch),
                            ("Step 4: fix, run again, clean up", self.fix),
                            ("The method", self.method), ("Build a bit, run it, check it", self.build_a_bit),
                            ("Your turn", self.your_turn), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    def editor(self, code, hidden=False):
        ed = IdleEditor(code, FILE, width=7.6, font_size=20, menu=True, min_lines=8, hidden=hidden)
        return ed.to_corner(UL, buff=0.4).shift(DOWN * 0.15)

    def shell(self, rows=12):
        return IdleShell(width=14.2 - 0.4 - 7.6 - 0.3 - 0.4, rows=rows, font_size=18, menu=True).to_corner(UR, buff=0.4).shift(DOWN * 0.15)

    def run_code(self, wt, code, inputs=INPUTS, pause=0.15):
        wt.sh.restart(self, FILE)
        for st in trace(code, inputs=inputs):
            wt.step(st, pause=pause)
        self.play(wt.ed.clear_pointer())

    def quick_run(self, sh, code, inputs=INPUTS, filename=FILE):
        """A plain F5 run for a re-run: the shell output appears with no line-by-line pointer
        (the stepped runs earlier already showed the order)."""
        sh.restart(self, filename)
        for st in trace(code, inputs=inputs):
            for kind, t in st.output:
                sh.write(self, t, kind)

    def clear_all(self):
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 10", "Debugging wrong answers with print", "when there's no error message")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ a wrong answer
    def task_card(self):
        lines = VGroup(*[caption("·  " + t, 26, INK) for t in TASK]).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
        head = caption("The task", 26, ACCENT, ).next_to(lines, UP, buff=0.25, aligned_edge=LEFT)
        bg = RoundedRectangle(corner_radius=0.15, width=VGroup(head, lines).width + 0.7, height=VGroup(head, lines).height + 0.5,
                              fill_color=PANEL, fill_opacity=1, stroke_color=PANEL_EDGE, stroke_width=1.5)
        bg.move_to(VGroup(head, lines))
        return VGroup(bg, head, lines)

    def wrong_answer(self):
        task = self.task_card().move_to(UP * 0.3)
        with self.voice(N["w1"]):
            self.play(FadeIn(task[0]), FadeIn(task[1]))
            for l in task[2]:
                self.play(FadeIn(l, shift=RIGHT * 0.2), run_time=0.7)
                self.wait(0.6)
        ed = self.editor(BUGGY)
        sh = self.shell(rows=8)
        wt = Walkthrough(self, ed, None, sh)
        with self.voice(N["w2"]):
            self.play(task.animate.scale(0.7).to_corner(DL, buff=0.35))
            self.play(FadeIn(ed), FadeIn(sh))
        with self.voice(N["w3"]):
            self.run_code(wt, BUGGY, pause=0.1)
        with self.voice(N["w3b"]):
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        with self.voice(N["w4"]):
            q = Text("?", font=UI, font_size=40, color=ACCENT).next_to(sh.content[-1], RIGHT, buff=0.2).set_z_index(6)
            self.play(FadeIn(q, scale=1.5))
            self.wait(2)
            self.play(Circumscribe(ed.code, color=ACCENT, buff=0.1), run_time=1.5)
        label = caption("logic error: it runs, but the answer is wrong", 28, RED)
        label.scale_to_fit_width(sh.width).next_to(sh, DOWN, buff=0.35)
        with self.voice(N["w5"]):
            self.play(FadeIn(label))
        self.wait(0.5)
        self.ed, self.sh, self.wt, self.q, self.task = ed, sh, wt, q, task
        self.play(FadeOut(label))

    # ------------------------------------------------------------------ step 1
    def by_hand(self):
        ed, sh = self.ed, self.sh
        self.play(FadeOut(VGroup(ed, self.task)))
        work = hand_sheet(["price = 400 + 100 = 500",
                           "tax = 17% of 500 = 17 × 5 = 85",
                           "bill = 500 + 85 = 585",
                           "10% of 585 = 58.5",
                           "to_pay = 585 − 58.5 = 526.5"], title="STEP 1:  BY HAND", fs=28)
        work.to_corner(UL, buff=0.5).shift(DOWN * 0.3)
        with self.voice(N["h1"]):
            self.play(FadeIn(work[0]), FadeIn(work.head))
        for key, idx in (("h2", [0]), ("h3", [1]), ("h4", [2]), ("h5", [3, 4])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(Write(work.lines[i]), run_time=1.2)
        with self.voice(N["h6"]):
            ans = work.lines[4][-5:]
            self.play(Circumscribe(ans, color=GOOD, buff=0.06))
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.05))
        self.play(FadeOut(VGroup(work, self.q)), FadeIn(ed))
        self.hand_work = work

    # ------------------------------------------------------------------ step 2: debug prints
    def debug_prints(self):
        ed, sh = self.ed, self.sh
        chip = code_chip("print('DEBUG tax: ' + str(tax))", 44).move_to(UP * 1.2)
        g = chip[1]          # glyphs without spaces: p r i n t ( ' D E B U G t a x : ' + s t r ( t a x ) )
        head = caption("The debug print", 40, ACCENT).to_edge(UP, buff=0.5)
        with self.voice(N["d1"]):
            self.play(FadeOut(VGroup(ed, sh, sh.content)))
            self.play(FadeIn(head))
        with self.voice(N["d2"]):
            self.play(FadeIn(chip, shift=UP * 0.2))
        debug_w, name_w, val_w = g[7:12], g[12:16], g[18:26]
        l1 = caption("stands out; easy to find and delete", 26, ACCENT).next_to(chip, UP, buff=0.6).shift(LEFT * 2.5)
        l2 = caption("which variable", 26, INK).next_to(chip, DOWN, buff=0.6).shift(RIGHT * 0.3)
        l3 = caption("its value right now", 26, TYPE_COL["str"]).next_to(chip, DOWN, buff=0.6).shift(RIGHT * 3.6)
        a1 = Arrow(l1.get_bottom(), debug_w.get_top(), buff=0.1, color=ACCENT)
        a2 = Arrow(l2.get_top(), name_w.get_bottom(), buff=0.1, color=INK)
        a3 = Arrow(l3.get_top(), val_w.get_bottom(), buff=0.1, color=TYPE_COL["str"])
        with self.voice(N["d3"]):
            self.play(Circumscribe(debug_w, color=ACCENT, buff=0.08))
            self.play(GrowArrow(a1), FadeIn(l1))
        with self.voice(N["d4"]):
            self.play(Circumscribe(name_w, color=ACCENT, buff=0.08))
            self.play(GrowArrow(a2), FadeIn(l2))
            self.play(Circumscribe(val_w, color=ACCENT, buff=0.08))
            self.play(GrowArrow(a3), FadeIn(l3))
        self.play(FadeOut(VGroup(head, chip, l1, l2, l3, a1, a2, a3)))

        ed2 = self.editor(DEBUG)
        with self.voice(N["d5"]):
            self.play(FadeIn(ed2))
            bars = VGroup(*[ed2.flash_line(n, color=ACCENT) for n in DEBUG_LINES])
            self.play(LaggedStart(*[FadeIn(b) for b in bars], lag_ratio=0.4), run_time=1.6)
        mem_ghost = MemoryPanel(width=5.5, height=2.2, font_size=22).to_corner(UR, buff=0.4).shift(DOWN * 0.3)
        no = caption("not in real IDLE", 26, RED).next_to(mem_ghost, DOWN, buff=0.25)
        with self.voice(N["d6"]):
            self.play(FadeIn(mem_ghost))
            self.play(FadeIn(no))
            self.play(FadeOut(mem_ghost), FadeOut(no))
            self.play(LaggedStart(*[Circumscribe(b, color=ACCENT, buff=0.03) for b in bars], lag_ratio=0.3), run_time=2)
        with self.voice(N["d7"]):
            tmp = caption("temporary: delete them before you submit", 28, ACCENT).next_to(ed2, DOWN, buff=0.3)
            tmp.align_to(ed2, LEFT)
            self.play(FadeIn(tmp))
            self.wait(1)
        self.play(FadeOut(VGroup(bars, tmp)))
        self.ed = ed2

    # ------------------------------------------------------------------ step 3
    def compare_table(self, actual, x_left=-6.7, y_top=2.9):
        """Rows: variable | by hand | DEBUG shows | mark. Returns (group, rows, marks list)."""
        cols = [x_left, x_left + 1.7, x_left + 3.4]
        hdr = VGroup(*[caption(t, 24, "#7a6a4a") for t in ("variable", "by hand", "DEBUG shows")])
        for t, x in zip(hdr, cols):
            t.move_to([x, y_top, 0], aligned_edge=LEFT)
        rows = VGroup()
        for i, ((var, exp), act) in enumerate(zip(HAND, actual)):
            y = y_top - 0.75 - i * 0.7
            r = VGroup(Text(var, font=MONO, font_size=26, color="#3a3020"), hand(exp, 28),
                       Text(act, font=MONO, font_size=26, color=IDLE["stdout"]))
            for t, x in zip(r, cols):
                t.move_to([x, y, 0], aligned_edge=LEFT)
            rows.add(r)
        rule = Line([x_left, y_top - 0.32, 0], [x_left + 6.4, y_top - 0.32, 0], color=PAPER_EDGE, stroke_width=1.5)
        bg = RoundedRectangle(corner_radius=0.15, width=7.5, height=0.75 + len(HAND) * 0.7 + 0.35, fill_color=PAPER,
                              fill_opacity=1, stroke_color=PAPER_EDGE, stroke_width=1.5)
        bg.move_to([x_left + 3.5, y_top - (0.75 + len(HAND) * 0.7) / 2 + 0.15, 0])
        return VGroup(bg, hdr, rule, rows), rows

    def first_mismatch(self):
        ed = self.ed
        sh = self.shell()
        wt = Walkthrough(self, ed, None, sh)
        with self.voice(N["f1"]):
            self.play(FadeIn(sh))
        with self.voice(N["f2"]):
            self.set_texts(DEBUG)
            self.run_code(wt, DEBUG, pause=0.1)
        self.play(FadeOut(ed))
        table, rows = self.compare_table(["500", "68.0", "568.0", "567.9"])
        with self.voice(N["f3"]):
            self.play(FadeIn(table[0]), FadeIn(table[1]), FadeIn(table[2]))
            for r in rows:
                self.play(FadeIn(r[0]), FadeIn(r[1]), run_time=0.5)
        debug_pieces = self.shell_debug(sh)
        marks = []
        with self.voice(N["f4"]):
            self.play(Circumscribe(debug_pieces[0], color=ACCENT, buff=0.05))
            self.play(FadeIn(rows[0][2]))
            m = tick(30).next_to(rows[0], RIGHT, buff=0.3); marks.append(m)
            self.play(FadeIn(m))
        with self.voice(N["f5"]):
            self.play(Circumscribe(debug_pieces[1], color=ACCENT, buff=0.05))
            self.play(FadeIn(rows[1][2]))
            m = cross(30).next_to(rows[1], RIGHT, buff=0.3); marks.append(m)
            first = caption("first mismatch", 22, RED).next_to(m, RIGHT, buff=0.15)
            self.play(FadeIn(m), FadeIn(first))
        with self.voice(N["f6"]):
            for i in (2, 3):
                self.play(FadeIn(rows[i][2]), run_time=0.6)
                m = cross(30).next_to(rows[i], RIGHT, buff=0.3).set_opacity(0.5); marks.append(m)
                self.play(FadeIn(m), run_time=0.5)
            chain = VGroup(*[Arrow(rows[i][2].get_bottom(), rows[i + 1][2].get_top(), color=RED, buff=0.05,
                                   stroke_width=3, max_tip_length_to_length_ratio=0.35)
                             for i in (1, 2)])
            self.play(Create(chain))
        with self.voice(N["f7"]):
            self.play(Circumscribe(VGroup(rows[1], marks[1]), color=RED, buff=0.08))
        self.play(FadeOut(VGroup(table, *marks, first, chain, *[r[2] for r in rows])))
        self.sh, self.wt = sh, wt

    def shell_debug(self, sh):
        """Shell pieces that are DEBUG lines, found by their column count and order of writing."""
        return [g for g, txt in zip(sh.content, self._shell_texts(sh)) if txt.startswith("DEBUG")]

    def _shell_texts(self, sh):
        return self._texts

    # ------------------------------------------------------------------ step 4
    def fix(self):
        ed, sh, wt = self.ed, self.sh, self.wt
        with self.voice(N["x1"]):
            self.play(FadeIn(ed))
            self.play(Create(ed.span_of(6, "cost")))
            self.wait(1)
        with self.voice(N["x2"]):
            self.remove_spans()
            ed.replace_line(self, 6, "tax = price * tax_rate")
            self.play(sh.reset())
            self.set_texts(DEBUG_FIX1)
            self.quick_run(sh, DEBUG_FIX1)
        dp = self.shell_debug(sh)
        with self.voice(N["x3"]):
            ms = VGroup()
            for i in range(3):
                m = tick(26).next_to(dp[i], RIGHT, buff=0.15).set_z_index(6)
                ms.add(m)
                self.play(FadeIn(m), run_time=0.5)
            self.wait(1.5)
            m = cross(26).next_to(dp[3], RIGHT, buff=0.15).set_z_index(6)
            ms.add(m)
            self.play(FadeIn(m))
            exp = hand("expected 526.5", 24, GOOD).next_to(sh, DOWN, buff=0.2)
            exp_bg = paper(exp.width + 0.4, exp.height + 0.2).move_to(exp)
            self.play(FadeIn(exp_bg), FadeIn(exp))
        with self.voice(N["x4"]):
            self.play(Create(ed.span_of(10, "bill * 1 - 0.10")))
        with self.voice(N["x5"]):
            steps = VGroup(code_chip("bill * 1", 24), caption("→ 585.0", 24, INK), code_chip("- 0.10", 24),
                           caption("→ 584.9", 24, RED)).arrange(RIGHT, buff=0.15)
            steps.next_to(ed, DOWN, buff=0.3).align_to(ed, LEFT)
            self.play(FadeIn(steps[0]), FadeIn(steps[1]))
            self.play(FadeIn(steps[2]), FadeIn(steps[3]))
            self.wait(2)
        with self.voice(N["x6"]):
            self.remove_spans()
            self.play(FadeOut(steps), FadeOut(ms))
            ed.replace_line(self, 10, "to_pay = bill * (1 - 0.10)")
            self.play(sh.reset())
            self.set_texts(DEBUG_FIX2)
            self.quick_run(sh, DEBUG_FIX2)
        dp = self.shell_debug(sh)
        with self.voice(N["x7"]):
            ms = VGroup(*[tick(26).next_to(d, RIGHT, buff=0.15).set_z_index(6) for d in dp])
            self.play(LaggedStart(*[FadeIn(m) for m in ms], lag_ratio=0.4))
            self.play(Circumscribe(VGroup(sh.content[-1], exp), color=GOOD, buff=0.05))
        with self.voice(N["x8"]):
            self.play(FadeOut(ms), FadeOut(VGroup(exp, exp_bg)))
            bars = VGroup(*[ed.flash_line(n, color=RED) for n in DEBUG_LINES])
            self.play(FadeIn(bars))
            clean = self.editor(CLEAN)
            self.play(FadeOut(bars), FadeTransform(ed, clean), sh.reset())
            self.quick_run(sh, CLEAN)
        with self.voice(N["x9"]):
            self.play(FadeIn(tick(30).next_to(sh.content[-1], RIGHT, buff=0.2).set_z_index(6)))
            self.play(Circumscribe(sh.content[-1], color=GOOD, buff=0.05))
        self.clear_all()

    def remove_spans(self):
        spans = [m for m in self.mobjects if isinstance(m, RoundedRectangle) and m.z_index == 3]
        if spans:
            self.play(*[FadeOut(s) for s in spans], run_time=0.4)

    def set_texts(self, code, inputs=INPUTS):
        """Remember the text of each shell piece the next run writes (to find DEBUG lines in sh.content)."""
        texts = [f"= RESTART: C:/DISC112 Labs/{FILE}"]
        for st in trace(code, inputs=inputs):
            for kind, t in st.output:
                texts += [p for p in t.split("\n") if p]
        self._texts = texts

    # ------------------------------------------------------------------ the method
    def method(self):
        head = caption("Debugging a wrong answer", 40, ACCENT).to_edge(UP, buff=0.5)
        steps = VGroup(*[caption(t, 30, INK) for t in (
            "1.  Work out the expected answer by hand, for one example",
            "2.  Add a debug print after each step",
            "3.  Run it; find the FIRST value that doesn't match",
            "4.  Fix that line, run again; then remove the debug prints")]).arrange(DOWN, buff=0.45, aligned_edge=LEFT)
        steps.next_to(head, DOWN, buff=0.7)
        if steps.width > 13.2:
            steps.scale_to_fit_width(13.2)
        with self.voice(N["m1"]):
            self.play(FadeIn(head))
        for key, s in zip(("m2", "m3", "m4", "m5"), steps):
            with self.voice(N[key]):
                self.play(FadeIn(s, shift=RIGHT * 0.3))
        self.wait(1)
        self.clear_all()

    # ------------------------------------------------------------------ build a bit
    def build_a_bit(self):
        quote = Text("“Good programming practice dictates that you write code bit by bit\n"
                     "and test run after each bit, to catch bugs as and when they occur.\n"
                     "Print variables at every stage to confirm that they contain\n"
                     "the values they’re supposed to contain.”", font=UI, font_size=28, color=INK, line_spacing=1.2)
        src = caption("— your DISC 112 lab sheets", 24, MUTED)
        g = VGroup(quote, src).arrange(DOWN, buff=0.35, aligned_edge=RIGHT).move_to(UP * 0.3)
        with self.voice(N["b1"]):
            self.play(FadeIn(quote, shift=UP * 0.2), FadeIn(src), run_time=1.5)
        with self.voice(N["b2"]):
            self.play(Circumscribe(quote, color=ACCENT, buff=0.15), run_time=1.5)
        self.play(FadeOut(g))

        ed = self.editor(DEBUG, hidden=True)
        sh = self.shell()
        wt = Walkthrough(self, ed, None, sh)
        part1 = "\n".join(DEBUG.split("\n")[:5]) + "\n"
        part2 = "\n".join(DEBUG.split("\n")[:7]) + "\n"
        with self.voice(N["b3"]):
            self.play(FadeIn(ed), FadeIn(sh))
            ed.type_lines(self, 1, 5, cps=30, gap=0.05)
            self.run_code(wt, part1, pause=0.1)
        with self.voice(N["b4"]):
            m1 = tick(26).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)
            self.play(FadeIn(m1))
        with self.voice(N["b5"]):
            ed.type_lines(self, 6, 7, cps=30, gap=0.05)
            self.play(sh.reset(), FadeOut(m1))
            self.run_code(wt, part2, pause=0.1)
        with self.voice(N["b6"]):
            m2 = cross(26).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)
            self.play(FadeIn(m2))
            new = VGroup(ed.flash_line(6, color=ACCENT), ed.flash_line(7, color=ACCENT))
            self.play(FadeIn(new))
            self.wait(0.6)
        with self.voice(N["b6b"]):
            ed.replace_line(self, 6, "tax = price * tax_rate")
            self.play(FadeOut(new), FadeOut(m2), sh.reset())
            self.quick_run(sh, "\n".join(DEBUG_FIX1.split("\n")[:7]) + "\n")
        with self.voice(N["b6c"]):
            self.play(FadeIn(tick(26).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)))
        with self.voice(N["b7"]):
            self.wait(1)
        self.clear_all()

    # ------------------------------------------------------------------ your turn
    def your_turn(self):
        head = caption("Your turn: find the first wrong value", 36, ACCENT).to_edge(UP, buff=0.35)
        ed = IdleEditor(CURRENCY, "currency.py", width=7.4, font_size=20, menu=True).to_corner(UL, buff=0.4).shift(DOWN * 0.6)
        sh = IdleShell(width=5.7, rows=7, font_size=18, menu=True).to_corner(UR, buff=0.4).shift(DOWN * 0.6)
        wt = Walkthrough(self, ed, None, sh)
        with self.voice(N["y1"]):
            self.play(FadeIn(head), FadeIn(ed), FadeIn(sh))
            sh.restart(self, "currency.py")
            for st in trace(CURRENCY, inputs=["20"]):
                wt.step(st, pause=0.05)
            self.play(ed.clear_pointer())
        bar = pause_bar(28).next_to(VGroup(ed, sh), DOWN, buff=0.4)
        with self.voice(N["y2"]):
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar))
        work = hand_sheet(["dollars = 20.0", "rupees = 20 × 280.25 = 5605"], title="BY HAND", fs=24)
        work.next_to(sh, DOWN, buff=0.3).align_to(sh, LEFT)
        # shell pieces: RESTART, prompt, typed, DEBUG dollars, DEBUG rupees, Rs.
        d_dollars, d_rupees = sh.content[3], sh.content[4]
        with self.voice(N["y3"]):
            self.play(FadeIn(work[0]), FadeIn(work.head), Write(work.lines[0]))
            self.play(FadeIn(tick(24).next_to(d_dollars, RIGHT, buff=0.15).set_z_index(6)))
            self.play(Write(work.lines[1]))
            self.play(FadeIn(cross(24).next_to(d_rupees, RIGHT, buff=0.15).set_z_index(6)))
            self.play(Circumscribe(d_rupees, color=RED, buff=0.05))
        with self.voice(N["y4"]):
            self.play(Create(ed.span_of(4, "dollars + rate")))
            self.wait(4.5)
            self.remove_spans()
            ed.replace_line(self, 4, "rupees = dollars * rate")
            self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, Text) and m.text in ("✓", "✗")], sh.reset())
            self.quick_run(sh, CURRENCY_FIX, inputs=["20"], filename="currency.py")
            self.play(Circumscribe(sh.content[-1], color=GOOD, buff=0.05))
        self.wait(1.5)
        self.clear_all()

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            caption("Logic error: it runs, no red text, but the answer is wrong", 28),
            caption("1. by hand   2. debug prints   3. first mismatch   4. fix, rerun, remove", 28),
            VGroup(code_chip("print('DEBUG tax: ' + str(tax))", 26), caption("temporary: delete before submitting", 26, ACCENT)),
            caption("Build a bit, run it, check it, then add the next bit", 28),
        ]
        rows[2].arrange(RIGHT, buff=0.35)
        rows = VGroup(*rows).arrange(DOWN, buff=0.5, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        rows.set_x(0)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1]), ("rc3", [2]), ("rc4", [3])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  How to tackle a lab task", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc5"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
