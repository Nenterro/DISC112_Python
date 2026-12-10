"""Unit 1 · Video 3 — Arithmetic: + − * / and order of operations.  Builds on: 1.2.

New on screen: Python's working for a calculation (a column of stages under the editor, from the expression as
written to the answer). Explained the first time it appears, in "Storing a calculation".

Render:  ..\\.venv\\Scripts\\manim -qh u1_03_arithmetic.py Arithmetic
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *            # noqa: E402,F403
from engine.tracer import trace      # noqa: E402
from engine.u1_03_helpers import *   # noqa: E402,F403

N = dict(
    # ---- intro
    intro="In the last video, you stored values in boxes, and you had a first look at the types of value. "
          "In this video, we put numbers to work.",
    intro2="You'll add, subtract, multiply and divide, and see exactly what type of number each calculation gives you. "
           "You'll learn the order Python works out a long calculation in, and how brackets let you choose the order. "
           "And we'll catch a classic bug that gives a wrong answer, with no error message at all.",
    # ---- int and float
    n1="Back in video one point two, you met two types of number. Let's look at them properly now.",
    n2="An int is a whole number, with no decimal point. Like a quantity: three shirts. "
       "Or a price in whole rupees, like one hundred and twenty, or fifteen hundred.",
    n3="A float is a number with a decimal point. Like a price with paisa, forty nine point nine nine. "
       "Or a tax rate, zero point zero eight.",
    n4="Watch out for this pair. Five is an int. Five point zero is the same amount, but it's written with a decimal point, "
       "so its type is float. The decimal point decides the type, not the size of the number.",
    n5="One more thing about writing numbers: never use a comma. Fifteen hundred is written one, five, zero, zero. "
       "In Python, a comma means something else, so one comma five hundred is not fifteen hundred.",
    # ---- the four operators
    op1="You can do arithmetic straight in the shell. Type a calculation at the prompt, press Enter, "
        "and the shell shows the answer. Seven plus three: ten.",
    op2="Minus is the ordinary minus sign. Seven minus three: four.",
    op3="For multiplication, Python doesn't use the letter x. It uses the star, also called an asterisk. "
        "On most keyboards it's shift and eight. Seven times three: twenty one.",
    op4="And for division, Python uses the forward slash. Ten divided by four: two point five.",
    op5="Notice the spaces around each operator. Python doesn't need them, but they make code much easier to read, "
        "so we'll always use them.",
    op6="The shell shows answers by itself, but a program file doesn't. In a program, you print. "
        "print can show a calculation directly: Python works out what's inside the brackets first, "
        "then prints the answer.",
    # ---- / always gives a float
    dv1="Now something that surprises almost everyone. What do you think ten divided by two gives?",
    dv2="Not five. Five point zero. Division with a slash always gives a float, even when the answer is a whole number.",
    dv3="Nine divided by three: three point zero. And if we ask type, Python confirms it. "
        "Ten divided by two is a float.",
    dv4="Why does this matter? In your labs, the output has to match the sample exactly. "
        "If the sample shows five, and your program shows five point zero, that's a mismatch. "
        "In the next video, you'll meet a different kind of division, for whole numbers.",
    # ---- mixing int and float
    mx1="What about the other three operators? With two ints, plus, minus and times all give an int. "
        "Seven plus three is ten, an int.",
    mx2="But if either number is a float, the answer is a float. Seven plus two point five: nine point five.",
    mx3="Even when the answer looks whole. Two times one point five is three point zero. "
        "It's a float, because one point five is a float.",
    mx4="So here's the whole rule. Plus, minus and times: an int with an int gives an int. "
        "If a float is involved, you get a float. And division always gives a float.",
    # ---- storing a calculation
    sc1="In the last video, the right side of an equals sign was always a plain value. Now it can be a calculation. "
        "Here's a line from our shop: total gets one hundred and twenty times three.",
    sc2="Remember: right side first. Python works out the whole right side before it touches any box.",
    sc2b="Under the code, we'll show Python's working: the calculation as it's written, then each step, "
         "down to the answer. This isn't part of IDLE. We draw it so you can see the steps Python takes.",
    sc3="Line one. One hundred and twenty times three is three hundred and sixty. Only then does Python store the result. "
        "The total box now holds three hundred and sixty, an int.",
    sc4="The box holds the answer, not the calculation. Python doesn't remember that the three hundred and sixty "
        "came from a multiplication.",
    sc5="Line two: print total. Python looks in the total box, and shows three hundred and sixty.",
    # ---- calculating with boxes
    cb1="A calculation can use boxes too. Here, the price and the quantity each get their own box, "
        "and the subtotal is worked out from them.",
    cb2="Line one: the price box gets one hundred and twenty.",
    cb3="Line two: the quantity box gets three.",
    cb4="Line three. Right side first: price times quantity. Python looks in the price box, and copies one hundred and twenty. "
        "Then it looks in the quantity box, and copies three. One hundred and twenty times three is three hundred and sixty. "
        "That goes into a new box, subtotal.",
    cb5="Line four: print subtotal. Three hundred and sixty.",
    cb6="Now the price goes up to one hundred and fifty. We change line one, and run the program again.",
    cb7="Same formula, new answer: four hundred and fifty. That's why we calculate with boxes. "
        "The formula is written once, and it works for any values in the boxes.",
    # ---- order of operations
    bo1="When a calculation has more than one operator, which part does Python work out first? "
        "Here's a bill: a delivery charge of fifty rupees, plus two items at one hundred and twenty rupees each.",
    bo2="If you worked strictly left to right, you'd do fifty plus two, that's fifty two, then times one hundred and twenty: "
        "six thousand two hundred and forty. That's not what we meant, and it's not what Python does.",
    bo3="Python follows the same rules as maths class, which you may know as BODMAS, or PEMDAS. "
        "Brackets first. Then multiplication and division. Then addition and subtraction.",
    bo4="So in this bill, the multiplication goes first: two times one hundred and twenty is two hundred and forty. "
        "Then fifty plus two hundred and forty: two hundred and ninety. The shell agrees.",
    bo5="When operators are on the same level, Python works left to right. Twelve divided by two, times three. "
        "Divide and multiply are on the same level, so it's left to right: twelve divided by two is six point zero, "
        "then times three is eighteen point zero.",
    bo6="Careful here. In BODMAS, the D comes before the M, but that doesn't mean division goes first. "
        "They're equal partners: whichever comes first, reading left to right.",
    bo7="The same goes for plus and minus. Ten minus four minus three: ten minus four is six, then six minus three is three.",
    # ---- brackets
    br1="To choose a different order, use brackets. Python always works out what's inside brackets first. "
        "Here's a sale: the price is one hundred and twenty, we take twenty rupees off each item, "
        "and the customer buys three.",
    br2="Without brackets, Python multiplies first: twenty times three is sixty. One hundred and twenty minus sixty: "
        "sixty rupees for three items. A very cheap sale.",
    br3="With brackets around the price minus the discount, that part is worked out first: one hundred. "
        "Then one hundred times three: three hundred. That's the bill we meant.",
    br4="So when in doubt, add brackets. Extra brackets never change a correct answer, "
        "and they make your meaning clear to anyone reading your code.",
    # ---- float surprises
    fp1="One honest warning about floats. Let's try zero point one plus zero point two in the shell.",
    fp2="You might expect zero point three. Python shows zero point three, then a long row of zeros, and a four at the end. "
        "This isn't a mistake in your code.",
    fp3="Computers store decimals in binary, and some decimals can't be stored exactly. It's like one third, "
        "which can't be written exactly as a decimal: zero point three three three goes on forever. "
        "The difference is tiny, but sometimes it shows when you print. "
        "In the next video, you'll learn round, which tidies numbers like this.",
    # ---- bug hunt
    bg1="Bug hunt. Our shop sold six hundred rupees' worth in January, nine hundred in February, and three hundred in March. "
        "This program should print the average sales per month.",
    bg2="Before running anything, work out the answer you expect, by hand. Six hundred plus nine hundred plus three hundred "
        "is eighteen hundred. Divided by three months: six hundred.",
    bg3="Now let's dry run it. Line one: jan gets six hundred.",
    bg4="Line two: feb gets nine hundred.",
    bg5="Line three: mar gets three hundred.",
    bg6="Line four. Right side first. Python looks up the three boxes: six hundred, nine hundred, and three hundred.",
    bg6b="Now the order of operations. The first two operators are both plus. Same level, so left to right: "
         "six hundred plus nine hundred is fifteen hundred.",
    bg6c="Next comes plus three hundred divided by three. Division comes before addition, so Python divides before it adds. "
         "And the division takes only the number right next to it, the three hundred. "
         "Three hundred divided by three: one hundred point zero.",
    bg6d="Then fifteen hundred plus one hundred point zero: sixteen hundred point zero. "
         "The average box now holds sixteen hundred point zero.",
    bg7="Line five prints sixteen hundred point zero. There's no error message. Just a wrong answer.",
    bg8="A quick sense check catches it. An average can never be bigger than all of the values it's the average of. "
        "Sixteen hundred is bigger than every single month.",
    bg9="The fix is brackets. Add up the three months first, then divide. Let's run it again.",
    bg9b="Lines one to three fill the same three boxes as before.",
    bg10="Line four. Python looks up the same three boxes.",
    bg10b="Now the brackets go first: six hundred plus nine hundred plus three hundred is eighteen hundred.",
    bg10c="Then divided by three: six hundred point zero. It's a float, because division always gives a float.",
    bg11="Line five prints six hundred point zero, which matches our answer by hand. "
         "This bug is so common it's worth remembering: an average needs brackets around the total.",
    # ---- predict
    pr1="Your turn. Dry run this program on paper. Keep track of each box, and write down exactly what the shell shows. "
        "Be careful with line three, and with the type of each answer.",
    pr2="Pause the video now.",
    pr3="Let's check. Line one: price gets two hundred and fifty.",
    pr4="Line two: quantity gets four.",
    pr5="Line three. Right side first. Times comes before plus: two hundred and fifty times four is one thousand. "
        "Then one hundred and fifty plus one thousand: eleven hundred and fifty. Two ints, so it's an int.",
    pr6="Line four prints eleven hundred and fifty.",
    pr7="Line five. Eleven hundred and fifty divided by four is two hundred and eighty seven point five. "
        "Division, so it's a float.",
    pr8="Line six prints two hundred and eighty seven point five.",
    pr9="Eleven hundred and fifty, then two hundred and eighty seven point five. "
        "If you got both, including the order of operations on line three, well done.",
    # ---- recap
    rc1="Let's recap. Python has two kinds of number: int, a whole number, and float, which has a decimal point.",
    rc2="Plus, minus and times on two ints give an int. If a float is involved, you get a float. "
        "And division with a slash always gives a float.",
    rc3="The right side of an equals sign can be a calculation, using values and boxes. "
        "Python works it out first, then stores the answer in the box on the left.",
    rc4="Python follows BODMAS: brackets, then multiply and divide, then add and subtract. "
        "Operators on the same level go left to right.",
    rc5="Use brackets to choose the order you mean, like the brackets around the total when you work out an average.",
    rc6="In the next video: more operators. Whole number division, remainders, powers, and rounding.",
)

STORE = """total = 120 * 3
print(total)
"""
BOXES = """price = 120
quantity = 3
subtotal = price * quantity
print(subtotal)
"""
BUG = """jan = 600
feb = 900
mar = 300
average = jan + feb + mar / 3
print(average)
"""
FIXED = BUG.replace("jan + feb + mar / 3", "(jan + feb + mar) / 3")
PREDICT = """price = 250
quantity = 4
total = 150 + price * quantity
print(total)
per_item = total / quantity
print(per_item)
"""


def arrow_to(fs=30):
    return caption("→", fs, MUTED)


class Arithmetic(NarratedScene):

    def construct(self):
        for title, part in [("Intro", self.intro), ("Two kinds of number: int and float", self.numbers),
                            ("The four operators", self.operators), ("Division always gives a float", self.division),
                            ("Mixing int and float", self.mixing), ("Storing a calculation", self.storing),
                            ("Calculating with boxes", self.with_boxes), ("Order of operations", self.order),
                            ("Brackets", self.brackets), ("Float surprises", self.float_surprise),
                            ("Bug hunt: the wrong average", self.bug_hunt), ("Predict the output", self.predict),
                            ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # editor on the left (Python's working goes under it); Memory top right; Shell bottom right
    def layout(self, code, filename, rows=4, mem_h=3.0, min_lines=6):
        ed = IdleEditor(code, filename, width=7.0, font_size=24, menu=True, min_lines=min_lines)
        ed.to_corner(UL, buff=0.4).shift(DOWN * 0.15)
        mem = MemoryPanel(width=6.0, height=mem_h, font_size=24, label_w=2.15).to_corner(UR, buff=0.4)
        sh = IdleShell(width=6.0, rows=rows, font_size=18, menu=True).to_corner(DR, buff=0.4)
        self.work_at = ed.frame.get_corner(DL) + DOWN * 0.4 + RIGHT * 0.3
        return ed, mem, sh, Walkthrough(self, ed, mem, sh)

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    def big_shell(self, rows=8, width=10, fs=28):
        return IdleShell(width=width, rows=rows, font_size=fs, menu=True)

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 3", "Arithmetic", "+  −  *  /  and the order of operations")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ int and float
    def numbers(self):
        head = caption("Two kinds of number", 40, ACCENT).to_edge(UP, buff=0.5)
        with self.voice(N["n1"]):
            self.play(FadeIn(head))
        ints = VGroup(*[type_chip(t, "int") for t in ("3", "120", "1500")]).arrange(RIGHT, buff=0.8)
        floats = VGroup(*[type_chip(t, "float") for t in ("49.99", "0.08")]).arrange(RIGHT, buff=0.8)
        il = caption("whole number", 28, TYPE_COL["int"])
        fl = caption("has a decimal point", 28, TYPE_COL["float"])
        left = VGroup(il, ints).arrange(DOWN, buff=0.5)
        right = VGroup(fl, floats).arrange(DOWN, buff=0.5)
        VGroup(left, right).arrange(RIGHT, buff=1.6).next_to(head, DOWN, buff=0.8)
        with self.voice(N["n2"]):
            self.play(FadeIn(il))
            for c in ints:
                self.play(FadeIn(c[0], shift=UP * 0.2), run_time=0.6)
                self.play(FadeIn(c[1], scale=1.4), run_time=0.5)
                self.wait(0.6)
        with self.voice(N["n3"]):
            self.play(FadeIn(fl))
            for c in floats:
                self.play(FadeIn(c[0], shift=UP * 0.2), run_time=0.6)
                self.play(FadeIn(c[1], scale=1.4), run_time=0.5)
                self.wait(0.8)
        pair = VGroup(type_chip("5", "int", 48), caption("≠", 48, MUTED), type_chip("5.0", "float", 48))
        pair.arrange(RIGHT, buff=0.8).next_to(VGroup(left, right), DOWN, buff=0.8)
        with self.voice(N["n4"]):
            self.play(FadeIn(pair[0]))
            self.wait(1.5)
            self.play(FadeIn(pair[2]), FadeIn(pair[1]))
            dot = chip_part(pair[2][0], "5.0", ".")
            self.play(Circumscribe(dot, color=ACCENT, buff=0.08), run_time=1.2)
            self.play(Circumscribe(pair[2][1], color=ACCENT, buff=0.08), run_time=1.2)
        self.play(FadeOut(VGroup(left, right, pair)))
        tick = Text("✓", font=UI, font_size=44, color=TYPE_COL["str"])
        cross = Text("✗", font=UI, font_size=44, color=RED)
        good = VGroup(tick, code_chip("1500", 44)).arrange(RIGHT, buff=0.3)
        bad = VGroup(cross, code_chip("1,500", 44), caption("not fifteen hundred", 28, MUTED)).arrange(RIGHT, buff=0.3)
        VGroup(good, bad).arrange(DOWN, buff=0.6, aligned_edge=LEFT).move_to(DOWN * 0.2)
        with self.voice(N["n5"]):
            self.play(FadeIn(good, shift=RIGHT * 0.2))
            self.wait(1.5)
            self.play(FadeIn(bad, shift=RIGHT * 0.2))
        self.clear(head, good, bad)

    # ------------------------------------------------------------------ the four operators
    def operators(self):
        head = caption("The four operators", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = self.big_shell(rows=7, width=7.6).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        legend = VGroup()
        chips = [code_chip(sym, 40) for sym in "+-*/"]
        cw, chh = max(c[0].width for c in chips), max(c[0].height for c in chips)
        for c in chips:   # every chip the same size (the '-' glyph is short, so its chip would be too)
            c[0].stretch_to_fit_width(cw).stretch_to_fit_height(chh).move_to(c[1])
        for c, words in zip(chips, ("add", "subtract", "multiply", "divide")):
            legend.add(VGroup(c, caption(words, 30)).arrange(RIGHT, buff=0.35))
        legend.arrange(DOWN, buff=0.45, aligned_edge=LEFT).next_to(sh, RIGHT, buff=0.8)
        with self.voice(N["op1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.ask(self, "7 + 3", "10")
            self.play(FadeIn(legend[0], shift=LEFT * 0.2))
        with self.voice(N["op2"]):
            sh.ask(self, "7 - 3", "4")
            self.play(FadeIn(legend[1], shift=LEFT * 0.2))
        with self.voice(N["op3"]):
            self.play(FadeIn(legend[2], shift=LEFT * 0.2))
            self.play(Circumscribe(legend[2][0], color=ACCENT, buff=0.08), run_time=1.2)
            sh.ask(self, "7 * 3", "21")
        with self.voice(N["op4"]):
            self.play(FadeIn(legend[3], shift=LEFT * 0.2))
            sh.ask(self, "10 / 4", "2.5")
        with self.voice(N["op5"]):
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.06), run_time=1.5)
            self.wait(1)
        with self.voice(N["op6"]):
            sh.ask(self, "print(7 + 3)", "10")
            br = SurroundingRectangle(sh.content[-2], color=ACCENT, buff=0.05)
            self.play(Create(br))
            self.wait(0.8)
            self.play(FadeOut(br))
        self.clear(head, sh, shown(sh), legend)

    # ------------------------------------------------------------------ / always gives a float
    def division(self):
        head = caption("Division always gives a float", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = self.big_shell(rows=7).next_to(head, DOWN, buff=0.4)
        with self.voice(N["dv1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.prompt(self)
            sh.write(self, "10 / 2\n", "in")
            self.wait(1.5)
        with self.voice(N["dv2"]):
            sh.write(self, "5.0\n", "out")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06), run_time=1.5)
        with self.voice(N["dv3"]):
            sh.ask(self, "9 / 3", "3.0")
            sh.ask(self, "type(10 / 2)", "<class 'float'>")
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["float"], buff=0.06))
        with self.voice(N["dv4"]):
            mism = VGroup(caption("sample:", 28, MUTED), code_chip("5", 32), caption("yours:", 28, MUTED),
                          code_chip("5.0", 32), caption("✗", 34, RED)).arrange(RIGHT, buff=0.3)
            mism.next_to(sh, DOWN, buff=0.4)
            self.play(FadeIn(mism))
            self.wait(1)
        self.clear(head, sh, shown(sh), mism)

    # ------------------------------------------------------------------ mixing int and float
    def mixing(self):
        head = caption("Mixing int and float", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = self.big_shell(rows=6, width=7.6).next_to(head, DOWN, buff=0.4).to_edge(LEFT, buff=0.6)
        with self.voice(N["mx1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.ask(self, "7 + 3", "10")
            sh.ask(self, "type(7 + 3)", "<class 'int'>")
        with self.voice(N["mx2"]):
            sh.ask(self, "7 + 2.5", "9.5")
        with self.voice(N["mx3"]):
            sh.ask(self, "2 * 1.5", "3.0")
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["float"], buff=0.06))

        def pill(kind):
            return MemoryPanel()._make_tag({"int": 1, "float": 1.0}[kind]).scale(1.4)

        rows = VGroup(
            VGroup(caption("int  + − *  int", 28), arrow_to(), pill("int")),
            VGroup(caption("a float involved", 28), arrow_to(), pill("float")),
            VGroup(code_chip("/", 30), caption("always", 28), arrow_to(), pill("float")),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows.arrange(DOWN, buff=0.55, aligned_edge=LEFT).next_to(sh, RIGHT, buff=0.6)
        with self.voice(N["mx4"]):
            for r in rows:
                self.play(FadeIn(r, shift=LEFT * 0.2), run_time=0.8)
                self.wait(1.2)
        self.clear(head, sh, shown(sh), rows)

    # ------------------------------------------------------------------ storing a calculation
    def storing(self):
        ed, mem, sh, wt = self.layout(STORE, "total.py", mem_h=2.2, min_lines=4)
        steps = trace(STORE)
        with self.voice(N["sc1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.play(Create(rhs := ed.span_of(1, "120 * 3")))
            self.wait(1)
        with self.voice(N["sc2"]):
            self.play(Circumscribe(rhs, color=ACCENT, buff=0.04), run_time=1.5)
        with self.voice(N["sc2b"]):
            self.play(FadeOut(rhs))
            demo = Working(["120 * 3", "360"], fs=24).move_to(self.work_at, aligned_edge=UL)
            lab = VGroup(caption("as written", 22, MUTED).next_to(demo.rows[0], RIGHT, buff=0.4),
                         caption("the answer", 22, MUTED).next_to(demo.rows[1], RIGHT, buff=0.4))
            self.play(FadeIn(demo.rows[0]), FadeIn(lab[0]))
            self.wait(1)
            self.play(FadeIn(demo.rows[1]), FadeIn(lab[1]))
            self.wait(1)
        self.play(FadeOut(VGroup(demo, lab)))
        sh.restart(self, "total.py")
        calc_step(self, wt, steps[0], ["120 * 3", "360"], self.work_at, say=N["sc3"], marks={0: "120 * 3"})
        with self.voice(N["sc4"]):
            self.play(Circumscribe(mem.value_mob("total"), color=ACCENT, buff=0.08), run_time=1.5)
        wt.step(steps[1], say=N["sc5"], lookup="total")
        self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, shown(sh), mem.contents())

    # ------------------------------------------------------------------ calculating with boxes
    def with_boxes(self):
        ed, mem, sh, wt = self.layout(BOXES, "subtotal.py", mem_h=2.6, min_lines=5)
        steps = trace(BOXES)
        with self.voice(N["cb1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "subtotal.py")
        wt.step(steps[0], say=N["cb2"])
        wt.step(steps[1], say=N["cb3"])
        calc_step(self, wt, steps[2], ["price * quantity", "120 * 3", "360"], self.work_at, say=N["cb4"],
                  looks=[("price", "120", 0), ("quantity", "3", 0)])
        wt.step(steps[3], say=N["cb5"], lookup="subtotal")
        with self.voice(N["cb6"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 1, "price = 150")
        with self.voice(N["cb7"]):
            self.play(sh.reset(), mem.reset())
            sh.restart(self, "subtotal.py")
            for st in trace(BOXES.replace("120", "150")):
                wt.step(st, pause=0.3, lookup="subtotal" if st.line == 4 else None)
            self.play(ed.clear_pointer())
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        self.clear(ed, mem, sh, shown(sh), mem.contents())

    # ------------------------------------------------------------------ order of operations
    def ladder(self, fs=28):
        rows = VGroup(
            VGroup(caption("1", fs, ACCENT), code_chip("( )", fs), caption("brackets", fs)),
            VGroup(caption("2", fs, ACCENT), code_chip("*  /", fs), caption("multiply, divide", fs)),
            VGroup(caption("3", fs, ACCENT), code_chip("+  -", fs), caption("add, subtract", fs)),
        )
        for r in rows:
            r.arrange(RIGHT, buff=0.35)
        rows.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        note = caption("same level: left to right", fs - 4, MUTED).next_to(rows, DOWN, buff=0.35, aligned_edge=LEFT)
        box = SurroundingRectangle(VGroup(rows, note), buff=0.3, corner_radius=0.15, color=PANEL_EDGE,
                                   fill_color=PANEL, fill_opacity=1)
        return VGroup(box, rows, note)

    def order(self):
        head = caption("Order of operations", 40, ACCENT).to_edge(UP, buff=0.45)
        bill = "50 + 2 * 120"
        chip = code_chip(bill, 48).move_to(UP * 1.6)
        words = caption("delivery 50  +  2 items at 120 each", 28, MUTED).next_to(chip, DOWN, buff=0.35)
        with self.voice(N["bo1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(chip, shift=UP * 0.2))
            self.play(FadeIn(words))
        wrong = Working([bill, "52 * 120", "6240"], fs=32).next_to(words, DOWN, buff=0.5)
        wlab = caption("strictly left to right:  NOT what Python does", 26, RED).next_to(wrong, DOWN, buff=0.3)
        with self.voice(N["bo2"]):
            self.play(FadeIn(wrong.rows[0]), FadeIn(wlab))
            self.play(Create(b := wrong.mark(0, "50 + 2", color=RED)))
            self.play(FadeIn(wrong.rows[1]), FadeOut(b))
            self.wait(0.8)
            self.play(FadeIn(wrong.rows[2]))
        self.play(FadeOut(VGroup(wrong, wlab, words, chip)))
        lad = self.ladder().to_edge(LEFT, buff=0.6).shift(UP * 0.4)
        with self.voice(N["bo3"]):
            self.play(FadeIn(lad[0]))
            for r in lad[1]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.8)
                self.wait(0.6)
        sh = IdleShell(width=6.0, rows=4, font_size=24, menu=True).to_corner(DR, buff=0.45)
        good = Working([bill, "50 + 240", "290"], fs=32).next_to(lad, RIGHT, buff=0.8).align_to(lad, UP)
        with self.voice(N["bo4"]):
            play_working(self, good, marks={0: "2 * 120", 1: "50 + 240"})
            self.play(FadeIn(sh))
            sh.ask(self, bill, "290")
        self.play(FadeOut(good))
        with self.voice(N["bo5"]):
            self.play(FadeIn(lad[2]))
            self.play(Circumscribe(lad[1][1], color=ACCENT, buff=0.08), run_time=1.2)
            w = Working(["12 / 2 * 3", "6.0 * 3", "18.0"], fs=32).next_to(lad, RIGHT, buff=0.8).align_to(lad, UP)
            play_working(self, w, marks={0: "12 / 2", 1: "6.0 * 3"})
            sh.ask(self, "12 / 2 * 3", "18.0")
        with self.voice(N["bo6"]):
            alt = caption("not  12 / 6  =  2.0", 28, RED).next_to(w.rows[0], RIGHT, buff=0.6)
            self.play(FadeIn(alt))
            self.wait(1.5)
        self.play(FadeOut(VGroup(w, alt)))
        with self.voice(N["bo7"]):
            w = Working(["10 - 4 - 3", "6 - 3", "3"], fs=32).next_to(lad, RIGHT, buff=0.8).align_to(lad, UP)
            play_working(self, w, marks={0: "10 - 4", 1: "6 - 3"})
            sh.ask(self, "10 - 4 - 3", "3")
        self.wait(0.5)
        self.lad = lad
        self.clear(head, w, sh, shown(sh))

    # ------------------------------------------------------------------ brackets
    def brackets(self):
        lad = self.lad
        head = caption("Brackets: choose the order", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = IdleShell(width=6.0, rows=4, font_size=24, menu=True).to_corner(DR, buff=0.45)
        words = caption("price 120  ·  20 off each item  ·  3 items", 28, MUTED).to_edge(UP, buff=1.25)
        with self.voice(N["br1"]):
            self.play(FadeIn(head), Circumscribe(lad[1][0], color=ACCENT, buff=0.08), run_time=1.2)
            self.play(FadeIn(words))
        w1 = Working(["120 - 20 * 3", "120 - 60", "60"], fs=32)
        w1.move_to([-6.3, 1.9, 0], aligned_edge=UL)
        with self.voice(N["br2"]):
            self.play(FadeOut(lad), FadeIn(sh))
            play_working(self, w1, marks={0: "20 * 3", 1: "120 - 60"})
            cr = caption("✗", 44, RED).next_to(w1.rows[-1], RIGHT, buff=0.4)
            self.play(FadeIn(cr))
            sh.ask(self, "120 - 20 * 3", "60")
        w2 = Working(["(120 - 20) * 3", "100 * 3", "300"], fs=32)
        w2.next_to(w1, RIGHT, buff=0.9).align_to(w1, UP)
        with self.voice(N["br3"]):
            play_working(self, w2, marks={0: "(120 - 20)", 1: "100 * 3"})
            ok = caption("✓", 44, TYPE_COL["str"]).next_to(w2.rows[-1], RIGHT, buff=0.4)
            self.play(FadeIn(ok))
            sh.ask(self, "(120 - 20) * 3", "300")
        with self.voice(N["br4"]):
            self.play(Circumscribe(w2.rows[0], color=ACCENT, buff=0.08), run_time=1.5)
            self.wait(1)
        self.clear(head, words, w1, w2, cr, ok, sh, shown(sh))

    # ------------------------------------------------------------------ float surprises
    def float_surprise(self):
        head = caption("Float surprises", 40, ACCENT).to_edge(UP, buff=0.45)
        sh = self.big_shell(rows=4).next_to(head, DOWN, buff=0.5)
        with self.voice(N["fp1"]):
            self.play(FadeIn(head), FadeIn(sh))
            sh.prompt(self)
            sh.write(self, "0.1 + 0.2\n", "in")
        with self.voice(N["fp2"]):
            sh.write(self, "0.30000000000000004\n", "out")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06), run_time=1.5)
        third = VGroup(caption("one third  =  0.3333333…", 34, INK), caption("never exact as a decimal", 26, MUTED))
        third.arrange(DOWN, buff=0.25).next_to(sh, DOWN, buff=0.6)
        with self.voice(N["fp3"]):
            self.wait(4)
            self.play(FadeIn(third, shift=UP * 0.2))
            self.wait(1)
        self.clear(head, sh, shown(sh), third)

    # ------------------------------------------------------------------ bug hunt
    def bug_hunt(self):
        ed, mem, sh, wt = self.layout(BUG, "average.py", mem_h=3.0, min_lines=5)
        steps = trace(BUG, path="C:/DISC112 Labs/average.py")
        with self.voice(N["bg1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        exp = VGroup(caption("expected:", 26, MUTED), caption("(600 + 900 + 300) ÷ 3  =  600", 26, INK))
        exp.arrange(RIGHT, buff=0.25).move_to(self.work_at, aligned_edge=UL)
        with self.voice(N["bg2"]):
            self.play(FadeIn(exp))
        exp_small = exp.copy().scale(0.8).to_edge(DOWN, buff=0.22).align_to(exp, LEFT)
        work_at = self.work_at + UP * 0.2   # five rows of working must clear the "expected" line
        self.play(exp.animate.become(exp_small))
        sh.restart(self, "average.py")
        wt.step(steps[0], say=N["bg3"])
        wt.step(steps[1], say=N["bg4"])
        wt.step(steps[2], say=N["bg5"])
        calc_step(self, wt, steps[3], ["jan + feb + mar / 3", "600 + 900 + 300 / 3", "1500 + 300 / 3", "1500 + 100.0",
                   "1600.0"],
                  work_at, fs=22, looks=[("jan", "600", 0), ("feb", "900", 0), ("mar", "300", 0)],
                  marks={1: "600 + 900", 2: "300 / 3", 3: "1500 + 100.0"},
                  beats={0: N["bg6"], 2: (N["bg6b"], 4.0, 1.6), 3: (N["bg6c"], 0, 13.0), 4: (N["bg6d"], 0, 2.0)})
        wt.step(steps[4], say=N["bg7"], lookup="average")
        with self.voice(N["bg8"]):
            self.play(Circumscribe(mem.value_mob("average"), color=RED, buff=0.08), run_time=1.5)
            self.play(Circumscribe(exp, color=ACCENT, buff=0.08), run_time=1.2)
            self.wait(1)
        with self.voice(N["bg9"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 4, "average = (jan + feb + mar) / 3")
            self.play(sh.reset(), mem.reset())
        sh.restart(self, "average.py")
        steps = trace(FIXED)
        with self.voice(N["bg9b"]):
            for st in steps[:3]:
                wt.step(st, pause=0.3)
        calc_step(self, wt, steps[3], ["(jan + feb + mar) / 3", "(600 + 900 + 300) / 3", "1800 / 3", "600.0"],
                  work_at, fs=22, looks=[("jan", "600", 0), ("feb", "900", 0), ("mar", "300", 0)],
                  marks={1: "(600 + 900 + 300)", 2: "1800 / 3"},
                  beats={0: N["bg10"], 2: (N["bg10b"], 0, 3.6), 3: (N["bg10c"], 0, 1.0)})
        wt.step(steps[4], say=N["bg11"], lookup="average")
        self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, shown(sh), mem.contents(), exp)

    # ------------------------------------------------------------------ predict
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "predict.py", width=7.8, font_size=28, menu=True).move_to(UP * 0.1)
        with self.voice(N["pr1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        bar = pause_bar().next_to(ed, DOWN, buff=0.4)
        with self.voice(N["pr2"]):
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar), FadeOut(head))
        ed2, mem, sh, wt = self.layout(PREDICT, "predict.py", mem_h=3.0)
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "predict.py")
        steps = trace(PREDICT)
        wt.step(steps[0], say=N["pr3"])
        wt.step(steps[1], say=N["pr4"])
        calc_step(self, wt, steps[2], ["150 + price * quantity", "150 + 250 * 4", "150 + 1000", "1150"],
                  self.work_at, say=N["pr5"], looks=[("price", "250", 0), ("quantity", "4", 0)],
                  marks={1: "250 * 4", 2: "150 + 1000"})
        wt.step(steps[3], say=N["pr6"], lookup="total")
        calc_step(self, wt, steps[4], ["total / quantity", "1150 / 4", "287.5"], self.work_at, say=N["pr7"],
                  looks=[("total", "1150", 0), ("quantity", "4", 0)])
        wt.step(steps[5], say=N["pr8"], lookup="per_item")
        with self.voice(N["pr9"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-2:]), color=ACCENT, buff=0.08))
        self.wait(0.6)
        self.clear(ed2, mem, sh, shown(sh), mem.contents())

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)

        def pill(kind):
            return MemoryPanel()._make_tag({"int": 1, "float": 1.0}[kind]).scale(1.2)

        rows = [
            VGroup(code_chip("120", 26), pill("int"), caption("whole number", 28),
                   code_chip("49.99", 26), pill("float"), caption("decimal point", 28)),
            VGroup(caption("int  + − *  int  →  int  ·  a float involved  →  float  ·", 28), code_chip("10 / 2", 26),
                   caption("→", 28), code_chip("5.0", 26)),
            VGroup(code_chip("subtotal = price * quantity", 26), caption("right side first, then store", 28)),
            VGroup(caption("Order:  ( )   then   * /   then   + −   ·  same level: left to right", 28)),
            VGroup(code_chip("average = (jan + feb + mar) / 3", 26), caption("brackets choose the order", 28)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        rows = VGroup(*rows).arrange(DOWN, buff=0.38, aligned_edge=LEFT).next_to(head, DOWN, buff=0.5)
        if rows.width > 13.2:
            rows.scale_to_fit_width(13.2)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1]), ("rc3", [2]), ("rc4", [3]), ("rc5", [4])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  More operators: // % ** and round()", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc6"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
