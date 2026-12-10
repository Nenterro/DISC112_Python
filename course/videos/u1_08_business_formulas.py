"""Unit 1 · Video 8 — P: Business formulas in code.  Builds on: 1.7.

Pattern video. Introduces the pattern card "Formula from words": work one example by hand, write the formula,
run it with the same numbers and check the answers match. Percentages, sales tax, discount, profit and profit
margin, currency conversion; floats that are a tiny bit off.
The ways to tidy a float are shown honestly: reorder (exact), round (changes the value: 255.6 -> 256, so only when the
task asks for the nearest rupee), or leave it; match the sheet's sample, and if unclear ask the TA or instructor.
int() on a float is not taught before 1.8, so it isn't used here.

Numbers differ from the lab samples on purpose (S2 Lab 9 invoice uses 80/20/8%, S2 Lab 9A uses 277.19).

Render:  ..\\.venv\\Scripts\\manim -qh u1_08_business_formulas.py BusinessFormulas
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402
from engine.u1_08_helpers import *  # noqa: E402,F403

N = dict(
    # ---- intro
    intro="Last video, your programs started asking the user for values: input, process, output. This video is about "
          "the middle step, process. That's where the business maths happens.",
    intro2="You'll learn to turn a sentence like 'add seventeen percent sales tax' into a line of Python, "
           "and the habit that catches most mistakes: work one example out by hand, before you trust the code.",
    # ---- words into code
    fw1="Lab sheets describe calculations in words, like these. Python only understands formulas, so your job is "
        "to translate.",
    fw2="A few words come up again and again. Percent means out of a hundred, so a percentage is divided by a hundred. "
        "And 'of' usually means multiply. Eight percent of the price is the price, times eight, divided by a hundred.",
    fw3="Per means for each. If one dollar costs two hundred and eighty rupees, you multiply the dollars by the "
        "rate.",
    fw4="Plus, and add, mean the plus sign. Off, less, and minus mean subtract.",
    fw5="And 'as a percentage of' something means: divide by that something, then multiply by a hundred.",
    pc1="Translating words into a formula is our next pattern: Formula from words. The idea: turn the words into a "
        "line of code, and check it by hand.",
    pc2="The skeleton has three steps. First, work one example out by hand, on paper, and write down the answer. "
        "Second, write the formula in Python: a box for the answer, then the values the words tell you to combine. "
        "The star is only an example. Use whichever operator the words ask for.",
    pc3="Third, run the code with the same numbers, and check it gives the same answer as your hand working. If it "
        "doesn't, you've caught a mistake before your marker does.",
    pc3b="The bottom line lists where you'll use it.",
    pc4="It fills the middle step of input, process, output. The values come in, the formula processes them, and "
        "you print the result.",
    # ---- percentages
    p1="Let's start with percentages, because almost every business formula uses one.",
    p2="There are two ways to write eight percent of a price: times zero point zero eight, or times eight, "
       "divided by a hundred. Let's try both in the shell, with a price of four hundred and fifty.",
    p3="By hand, eight percent of four fifty is thirty six. Python agrees, but it shows thirty six point zero.",
    p4="That's because zero point zero eight is a float, and when a float is part of a calculation, the answer is a float too. "
       "And dividing with a single slash always gives a float. So the point zero appears, even when the answer is a whole number.",
    p5="To turn a percentage into a decimal, divide it by a hundred. That moves the decimal point two places to the left. "
       "Fifteen percent is zero point one five. Seventeen percent is zero point one seven.",
    p6="Careful with the small ones. Five percent is zero point zero five, not zero point five. "
       "Zero point five would be fifty percent.",
    # ---- sales tax
    t1="Now a real job. A shop sells an item for fifteen hundred rupees, and adds seventeen percent sales tax. "
       "What does the customer pay?",
    t2="Step one: by hand. Draw the invoice. The price is fifteen hundred.",
    t3="Seventeen percent of fifteen hundred. One percent is fifteen, so seventeen percent is seventeen times fifteen: "
       "two hundred and fifty five.",
    t4="The total is fifteen hundred plus two fifty five: one thousand, seven hundred and fifty five.",
    t5="Step two: the code. The tax rate goes in its own variable, with a name that says what it is. The price "
       "comes from the user, as a whole number. Then tax is price times tax rate, total is price plus tax, and "
       "three prints.",
    t6="Step three: run it, with the same price, fifteen hundred.",
    w1="Line one: tax rate gets zero point one seven. A float.",
    w2="Line two: the prompt appears, the user types fifteen hundred, and int stores it as a whole number.",
    w3="Line three: tax gets price times tax rate. Look closely at the box. Two hundred and fifty five, point, "
       "a long row of zeros, and a three at the very end.",
    w4="Line four: total gets price plus tax. One thousand seven hundred and fifty five point zero.",
    w5="Line five prints the price.",
    w6="Line six prints the tax.",
    w7="And line seven prints the total.",
    t7="Now compare with the hand working. The price and the total match. But the tax has that long tail: "
       "thirteen zeros, and a three.",
    # ---- floats a tiny bit off
    f1="Is the formula wrong? No, it's exactly right. The difference is a three in the fourteenth decimal place: "
       "far less than one paisa.",
    f2="It happens because the computer stores numbers in binary, and most decimals, like zero point one seven, "
       "can't be stored exactly. It's like writing one third as a decimal: zero point three three three, and you "
       "have to stop somewhere. So Python stores the closest value it can.",
    f3="You can see it in the shell too. Zero point one plus zero point two gives zero point three, "
       "then a row of zeros, and a four.",
    f4="So when an answer has a long tail like this, compare its first few digits with your hand working. "
       "If they match, your formula is right.",
    f5="If you want a tidier answer, there are three ways, and they don't all do the same thing. One: multiply "
       "the price by seventeen first, and then divide by a hundred. Here, Python gives exactly two fifty five "
       "point zero. The order matters: seventeen divided by a hundred, on its own, is just zero point one seven "
       "again.",
    f6="Two: round to the nearest rupee, with round, from video one point four. "
       "Round of fifteen hundred times zero point one seven is two hundred and fifty five: a whole number.",
    f6b="But round does more than tidy. It changes the value whenever the answer isn't whole. If the tax were two "
        "hundred and fifty five point six, round would give two hundred and fifty six: a different amount. So "
        "round only when the task asks for it, for example, to the nearest rupee.",
    f6c="Three: leave the answer as Python gives it. The formula is right, so the value is right.",
    f7="Which one should you use? Match the form that your lab sheet's sample output shows. "
       "If the sheet doesn't make the expected form clear, ask your TA or instructor in the lab.",
    # ---- discounts
    d1="Next, discounts. A jacket costs twelve hundred rupees, and the tag says fifteen percent off. "
       "What's the sale price?",
    d2="By hand. Ten percent of twelve hundred is a hundred and twenty. Five percent is half of that, sixty. "
       "So fifteen percent is one hundred and eighty.",
    d3="Twelve hundred minus one eighty is one thousand and twenty.",
    d4="In code, there are two correct ways. Way one follows the hand working: work out the discount, then "
       "subtract it.",
    d5="Way two thinks about what's left. Fifteen percent off means you pay eighty five percent: one, minus zero "
       "point one five. So the sale price is price times, open bracket, one minus zero point one five, close "
       "bracket.",
    d6="Both ways give one thousand and twenty point zero, and both match the hand working.",
    d7="The brackets in way two matter. Without them, Python multiplies first, because of the order of operations "
       "from video one point three. Price times one is twelve hundred, then it takes away zero point one five: a "
       "discount of fifteen paisa!",
    d8="Use the way that matches the lab's steps. If the lab asks you to store the discount, use way one.",
    # ---- profit and margin
    m1="Now, profit. A shop buys a pair of shoes for nineteen hundred rupees. That's the cost price. "
       "It sells them for twenty five hundred. That's the selling price.",
    m2="Profit is what's left after paying for the item: selling price minus cost price. "
       "Twenty five hundred minus nineteen hundred is six hundred.",
    m3="The profit margin is the profit as a percentage of the selling price. 'As a percentage of' means: "
       "divide by the selling price, then multiply by a hundred.",
    m4="Six hundred divided by twenty five hundred is zero point two four. Times a hundred, that's twenty four. "
       "A twenty four percent margin.",
    m5="Read the words carefully. 'Of the selling price' puts the selling price on the bottom. Dividing by the "
       "cost price gives about thirty one point six, and that's not what the task asks for.",
    m6="Here's the program: two inputs, two formulas, two prints. We'll run it with the same numbers.",
    m7="Line one: the prompt, the user types twenty five hundred, and int stores it in selling.",
    m8="Line two: the cost price, nineteen hundred, goes into cost.",
    m9="Line three: profit gets selling minus cost. Six hundred. Both are ints, so the answer is an int.",
    m10="Line four. Division and multiplication have the same priority, so Python works left to right. "
        "Profit divided by selling is zero point two four. Then times a hundred: twenty four point zero. "
        "A float, because of the division.",
    m11="Line five prints the profit.",
    m12="Line six joins three pieces: the label, the margin turned into text, and a percent sign.",
    m13="Six hundred, and twenty four: both match the hand working. The point zero is just how Python shows a "
        "float.",
    # ---- currency
    c1="Last formula: currency conversion. Say one US dollar costs two hundred and eighty point two five rupees. "
       "A customer changes thirty five dollars. How many rupees is that, to the nearest rupee?",
    c2="By hand. Thirty five times two hundred and eighty is nine thousand eight hundred. "
       "Thirty five times zero point two five is eight point seven five.",
    c3="Altogether, nine thousand eight hundred and eight point seven five. To the nearest rupee, "
       "that's nine thousand eight hundred and nine.",
    c4="In code, the rate goes in a variable. The dollars come in with float, because a customer might change "
       "twelve dollars fifty. And rupees is dollars times rate, rounded, because this task asks for the nearest "
       "rupee.",
    c5="Line one: rate gets two hundred and eighty point two five.",
    c6="Line two: the user types thirty five, and float stores it as thirty five point zero.",
    c7="Line three. Inside the brackets first: thirty five point zero times the rate is nine thousand eight hundred "
       "and eight point seven five. Then round gives the nearest whole number: nine thousand eight hundred and nine. An int.",
    c8="Line four prints it: nine thousand eight hundred and nine rupees. It matches the hand working.",
    # ---- bug hunt
    b1="Bug hunt. Here's the invoice program again, with one small change. Let's run it with fifteen hundred.",
    b2="No error message. But compare with the hand working. We expected two hundred and fifty five rupees of "
       "tax. Python says twenty five thousand five hundred.",
    b3="A quick sense check makes it obvious. A seventeen percent tax can never be bigger than the price itself.",
    b4="Can you spot the bug? It's on line one. Seventeen percent is zero point one seven, or seventeen divided "
       "by a hundred, never just seventeen. With the fix, we're back to the answer we checked earlier.",
    b5="Here's another one. Someone skipped the profit variable, and wrote the margin in one line. Same inputs: "
       "twenty five hundred and nineteen hundred.",
    b6="A profit margin of two thousand four hundred and twenty four percent? The hand working says twenty four.",
    b7="Python followed the order of operations: division and multiplication before subtraction. "
       "So it divided the cost by the selling price first, multiplied by a hundred, and only then "
       "subtracted the result from the selling price.",
    b8="The fix: brackets around selling minus cost, so the profit is worked out first. Now the margin is twenty "
       "four point zero. The hand check caught the bug again.",
    # ---- predict
    pr1="Your turn. A shop has twenty five percent off everything. Work out exactly what this program prints. "
        "Watch the types.",
    pr2="Pause the video now.",
    pr3="Let's check. Line one: price gets two thousand. An int.",
    pr4="Line two: two thousand times zero point two five is five hundred. A float is part of the calculation, "
        "so it's five hundred point zero.",
    pr5="Line three: two thousand minus five hundred point zero is fifteen hundred point zero. Still a float.",
    pr6="Line four: You save Rs. five hundred point zero.",
    pr7="Line five: You pay Rs. fifteen hundred point zero.",
    pr8="If you wrote five hundred and fifteen hundred without the point zero, your maths was right, but the "
        "output wasn't. Python shows a float with its decimal point, every time.",
    # ---- recap
    rc1="Let's recap. Formula from words: work one example out by hand, write the formula, run it with the same "
        "numbers, and check the answers match.",
    rc2="Percent means out of a hundred. Eight percent is times zero point zero eight, or times eight, divided by a hundred.",
    rc3="Tax is price times the rate. A discount is subtracted from the price, or you multiply by one minus the rate, in brackets.",
    rc4="Profit is selling price minus cost price. Margin is the profit divided by the selling price, times a hundred.",
    rc5="Currency: amount times rate. Round only when the task asks for the nearest rupee, "
        "because round changes the value.",
    rc6="A float can be a tiny bit off. Check its first digits against your hand working. "
        "And if the sheet doesn't make the expected form clear, ask your TA or instructor.",
    rc7="In the next video: what to do when Python stops, and shows you an error message.",
)

TAX = """tax_rate = 0.17
price = int(input('Item price:\\n'))
tax = price * tax_rate
total = price + tax
print('Price: Rs. ' + str(price))
print('Sales tax: Rs. ' + str(tax))
print('Total: Rs. ' + str(total))
"""
MARGIN = """selling = int(input('Selling price:\\n'))
cost = int(input('Cost price:\\n'))
profit = selling - cost
margin = profit / selling * 100
print('Profit: Rs. ' + str(profit))
print('Margin: ' + str(margin) + '%')
"""
CURRENCY = """rate = 280.25
dollars = float(input('Amount in $:\\n'))
rupees = round(dollars * rate)
print('Rs. ' + str(rupees))
"""
TAX_BUG = TAX.replace("tax_rate = 0.17", "tax_rate = 17")
MARGIN_BUG = """selling = int(input('Selling price:\\n'))
cost = int(input('Cost price:\\n'))
margin = selling - cost / selling * 100
print('Margin: ' + str(margin) + '%')
"""
MARGIN_FIX = MARGIN_BUG.replace("selling - cost / selling", "(selling - cost) / selling")
PREDICT = """price = 2000
discount = price * 0.25
sale_price = price - discount
print('You save Rs. ' + str(discount))
print('You pay Rs. ' + str(sale_price))
"""

CARD = dict(name="Formula from words", idea="Turn the words into a line of code, and check it by hand",
            skeleton="# 1. by hand:  ___\n# 2. in code:\n___ = ___ * ___\n# 3. run it: same answer?",
            used_in="invoice, discounts, profit margin, currency")


class BusinessFormulas(NarratedScene):

    def construct(self):
        for title, part in [("Intro", self.intro), ("Words into code", self.words),
                            ("Pattern: Formula from words", self.card),
                            ("Percentages", self.percentages), ("Sales tax on an invoice", self.sales_tax),
                            ("When a float is a tiny bit off", self.float_tail),
                            ("Discounts", self.discounts), ("Profit and profit margin", self.margin),
                            ("Currency conversion", self.currency), ("Bug hunt", self.bug_hunt),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # editor on the left, Memory and Shell on the right
    def layout(self, code, filename, fs=22, ed_w=7.1, rows=7, mem_h=3.0, label_w=1.75, box_w=3.25, min_lines=7):
        ed = IdleEditor(code, filename, width=ed_w, font_size=fs, menu=True, min_lines=min_lines)
        ed.to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        right_w = 14.2 - 0.4 - ed_w - 0.3 - 0.4
        mem = MemoryPanel(width=right_w, height=mem_h, font_size=22, label_w=label_w, box_w=box_w).to_corner(UR, buff=0.4)
        sh = IdleShell(width=right_w, rows=rows, font_size=18, menu=True).to_corner(DR, buff=0.4)
        return ed, mem, sh, Walkthrough(self, ed, mem, sh)

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    def quick_run(self, wt, steps):
        """Run a program the students already know at a brisk pace (same recorded trace, no narration per line):
        used in the bug hunt, where the point is the output, not a line-by-line dry run."""
        for st in steps:
            self.play(wt.ed.point_to(st.line), run_time=0.4)
            for kind, text in st.output:
                wt.sh.write(self, text, kind, type_speed=0.08, run_time=0.3)
            for k, v in st.after.items():
                if k not in st.before or st.before[k] != v or type(st.before[k]) is not type(v):
                    self.play(wt.mem.set_var(k, v), run_time=0.7)
            self.wait(0.1)

    def option_label(self, text, sh, line):
        """Label one of the three ways to tidy a float, just right of the shell, level with its input line."""
        lab = caption(text, 26, ACCENT)
        lab.next_to(sh, RIGHT, buff=0.3).set_y(line.get_y())
        return lab

    def marks_next_to(self, mobs, kinds, buff=0.25):
        g = VGroup()
        for m, ok in zip(mobs, kinds):
            g.add((tick(30) if ok else cross(30)).next_to(m, RIGHT, buff=buff).set_z_index(6))
        return g

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 8", "Business formulas in code", "tax, discounts, profit margin, currency")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ words into code
    def words(self):
        head = caption("Words into code", 40, ACCENT).to_edge(UP, buff=0.5)
        quotes = VGroup(*[caption(t, 28, INK) for t in (
            "“Calculate the sales tax”", "“Find the profit margin”", "“Convert the amount to rupees”")]
        ).arrange(DOWN, buff=0.35).shift(UP * 0.3)
        with self.voice(N["fw1"]):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(q, shift=RIGHT * 0.2) for q in quotes], lag_ratio=0.5), run_time=2)
        self.play(FadeOut(quotes))

        def row(words, code):
            return VGroup(caption(words, 28, INK), caption("→", 30, MUTED), code_chip(code, 28))

        rows = [row("percent (%)", "/ 100"), row("of", "*"), row("per  (for each)", "*"),
                row("plus, add", "+"), row("off, less, minus", "-"), row("as a percentage of X", "/ X * 100")]
        table = VGroup(*rows)
        for r in rows:
            r[0].move_to(ORIGIN, aligned_edge=RIGHT)
            r[1].next_to(r[0], RIGHT, buff=0.4)
            r[2].next_to(r[1], RIGHT, buff=0.4)
        table.arrange(DOWN, buff=0.3)
        for r in rows:                      # line the arrows up in one column
            r.shift(RIGHT * (rows[0][1].get_x() - r[1].get_x()))
        table.next_to(head, DOWN, buff=0.5).set_x(0)
        example = caption("8% of the price   →   price * 8 / 100", 28, ACCENT).to_edge(DOWN, buff=0.6)
        with self.voice(N["fw2"]):
            self.play(FadeIn(rows[0], shift=RIGHT * 0.2))
            self.play(FadeIn(rows[1], shift=RIGHT * 0.2))
            self.play(FadeIn(example))
        with self.voice(N["fw3"]):
            self.play(FadeOut(example), FadeIn(rows[2], shift=RIGHT * 0.2))
        with self.voice(N["fw4"]):
            self.play(FadeIn(rows[3], shift=RIGHT * 0.2))
            self.play(FadeIn(rows[4], shift=RIGHT * 0.2))
        with self.voice(N["fw5"]):
            self.play(FadeIn(rows[5], shift=RIGHT * 0.2))
            self.play(Circumscribe(rows[5][2], color=ACCENT, buff=0.06))
        self.clear(head, table)

    # ------------------------------------------------------------------ pattern card
    def card(self):
        card = pattern_card(**CARD).move_to(UP * 0.2)
        with self.voice(N["pc1"]):
            self.play(FadeIn(card, shift=UP * 0.3))
            self.play(Circumscribe(card.name, color=ACCENT, buff=0.06))
            self.play(Circumscribe(card.idea, color=ACCENT, buff=0.06))
        with self.voice(N["pc2"]):
            self.play(Circumscribe(card.code[0], color=ACCENT, buff=0.05))
            self.play(Circumscribe(VGroup(card.code[1], card.code[2]), color=ACCENT, buff=0.05))
        with self.voice(N["pc3"]):
            self.play(Circumscribe(card.code[3], color=ACCENT, buff=0.05))
        with self.voice(N["pc3b"]):
            self.play(Circumscribe(card.used_in, color=ACCENT, buff=0.06))
        self.play(card.animate.scale(0.6).to_edge(UP, buff=0.35))
        boxes = VGroup()
        for words in ("input", "process", "output"):
            t = caption(words, 30, INK)
            b = RoundedRectangle(corner_radius=0.12, width=2.6, height=0.9, stroke_color=MUTED, stroke_width=2)
            boxes.add(VGroup(b, t))
        boxes.arrange(RIGHT, buff=0.9).shift(DOWN * 1.6)
        arrows = VGroup(*[Arrow(boxes[i].get_right(), boxes[i + 1].get_left(), buff=0.1, color=MUTED)
                          for i in range(2)])
        link = Arrow(card.get_bottom(), boxes[1].get_top(), buff=0.12, color=ACCENT)
        with self.voice(N["pc4"]):
            self.play(FadeIn(boxes), FadeIn(arrows))
            self.play(boxes[1][0].animate.set_stroke(ACCENT, width=4), GrowArrow(link))
        self.clear(card, boxes, arrows, link)

    # ------------------------------------------------------------------ percentages
    def percentages(self):
        head = caption("Percentages", 40, ACCENT).to_edge(UP, buff=0.5)
        with self.voice(N["p1"]):
            self.play(FadeIn(head))
        sh = IdleShell(width=8, rows=5, font_size=30, menu=True).next_to(head, DOWN, buff=0.4)
        with self.voice(N["p2"]):
            self.play(FadeIn(sh))
            sh.ask(self, "450 * 0.08", "36.0")
            sh.ask(self, "450 * 8 / 100", "36.0")
        byhand = hand_sheet(["8% of 450 = 36"], fs=30).next_to(sh, DOWN, buff=0.4)
        with self.voice(N["p3"]):
            self.play(FadeIn(byhand))
            self.play(Circumscribe(VGroup(sh.content[2], sh.content[5]), color=ACCENT, buff=0.06))
        with self.voice(N["p4"]):
            self.play(Circumscribe(sh.content[1][-4:], color=TYPE_COL["float"], buff=0.06))
            self.play(Circumscribe(sh.content[4][-4:], color=TYPE_COL["float"], buff=0.06))
        self.play(FadeOut(VGroup(sh, sh.content, byhand)))

        def row(pct, dec, bad=None):
            r = VGroup(caption(pct, 36, INK), caption("→", 34, MUTED), code_chip(dec, 34)).arrange(RIGHT, buff=0.5)
            return r

        table = VGroup(row("8%", "0.08"), row("15%", "0.15"), row("17%", "0.17"), row("5%", "0.05")
                       ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6).shift(LEFT * 1.5)
        rule = caption("÷ 100:  the point moves two places left", 28, MUTED).next_to(table, DOWN, buff=0.5).set_x(0)
        with self.voice(N["p5"]):
            self.play(FadeIn(rule))
            for r in table[:3]:
                self.play(FadeIn(r, shift=RIGHT * 0.2), run_time=0.7)
        wrong = VGroup(cross(36), code_chip("0.5", 34), caption("= 50%", 30, RED)).arrange(RIGHT, buff=0.3)
        wrong.next_to(table[3], RIGHT, buff=1.0)
        with self.voice(N["p6"]):
            self.play(FadeIn(table[3], shift=RIGHT * 0.2))
            self.play(FadeIn(wrong))
        self.wait(0.5)
        self.clear(head, table, rule, wrong)

    # ------------------------------------------------------------------ sales tax
    def sales_tax(self):
        head = caption("Sales tax on an invoice", 40, ACCENT).to_edge(UP, buff=0.5)
        task = caption("Item price Rs. 1500  ·  17% sales tax  ·  what does the customer pay?", 28, INK)
        task.next_to(head, DOWN, buff=0.4)
        with self.voice(N["t1"]):
            self.play(FadeIn(head), FadeIn(task))
        inv = invoice([("Item price", "Rs. 1500"), ("Sales tax 17%", "Rs. 255")], ("Total", "Rs. 1755"),
                      width=5.6, fs=30).move_to(LEFT * 3.2 + DOWN * 0.9)
        step1 = caption("1.  by hand", 28, ACCENT).next_to(inv, UP, buff=0.25).align_to(inv, LEFT)
        work = hand_sheet(["1% of 1500 = 15", "17% = 17 × 15 = 255", "1500 + 255 = 1755"], fs=28)
        work.move_to(RIGHT * 3.4 + DOWN * 0.9)
        with self.voice(N["t2"]):
            self.play(FadeIn(step1), FadeIn(inv[0]), FadeIn(inv[1][0]), FadeIn(inv.labels), FadeIn(inv.rule))
            self.play(Write(inv.amounts[0]))
        with self.voice(N["t3"]):
            self.play(FadeIn(work[0]))
            self.play(Write(work.lines[0]))
            self.play(Write(work.lines[1]))
            self.play(Write(inv.amounts[1]))
        with self.voice(N["t4"]):
            self.play(Write(work.lines[2]))
            self.play(Write(inv.amounts[2]))
            self.play(Circumscribe(inv.amounts[2], color=ACCENT))
        self.clear(head, task, step1, inv, work)

        ed, mem, sh, wt = self.layout(TAX, "invoice.py")
        step2 = caption("2.  in code", 26, ACCENT).next_to(ed, DOWN, buff=0.3).align_to(ed, LEFT)
        with self.voice(N["t5"]):
            self.play(FadeIn(ed), FadeIn(step2))
            for n, txt in ((1, "tax_rate"), (2, "int(input("), (3, "price * tax_rate"), (4, "price + tax")):
                r = ed.span_of(n, txt)
                self.play(Create(r), run_time=0.6)
                self.play(FadeOut(r), run_time=0.4)
            self.play(Circumscribe(VGroup(ed.code[4], ed.code[5], ed.code[6]), color=ACCENT, buff=0.05))
        step3 = caption("3.  run it with 1500, and compare", 26, ACCENT).move_to(step2, aligned_edge=LEFT)
        with self.voice(N["t6"]):
            self.play(FadeIn(mem), FadeIn(sh), ReplacementTransform(step2, step3))
        steps = trace(TAX, inputs=["1500"])
        sh.restart(self, "invoice.py")
        for st, key, look in zip(steps, ("w1", "w2", "w3", "w4", "w5", "w6", "w7"),
                                 (None, None, "price", "price", "price", "tax", "total")):
            wt.step(st, say=N[key], lookup=look, pause=0.5)
        self.play(ed.clear_pointer())
        sh.prompt(self)
        # compare with the hand working: the paper invoice replaces the Memory panel
        inv = invoice([("Item price", "Rs. 1500"), ("Sales tax 17%", "Rs. 255")], ("Total", "Rs. 1755"),
                      width=mem.bg.width, fs=26, title="BY HAND")
        inv.scale_to_fit_height(min(inv.height, mem.bg.height)).move_to(mem.bg)
        price_l, tax_l, total_l = sh.content[-4], sh.content[-3], sh.content[-2]
        with self.voice(N["t7"]):
            self.play(FadeOut(VGroup(mem, mem.contents())), FadeIn(inv), FadeOut(step3))
            self.play(FadeIn(tick(30).next_to(price_l, RIGHT, buff=0.15).set_z_index(6)))
            m_total = tick(30).next_to(total_l, RIGHT, buff=0.15).set_z_index(6)
            self.play(FadeIn(m_total))
            q = Text("?", font=UI, font_size=34, color=ACCENT).next_to(tax_l, RIGHT, buff=0.15).set_z_index(6)
            self.play(FadeIn(q), Circumscribe(tax_l, color=ACCENT, buff=0.05), Circumscribe(inv.amounts[1], color=ACCENT, buff=0.05))
        self.wait(0.5)
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ float tail
    def float_tail(self):
        head = caption("When a float is a tiny bit off", 40, ACCENT).to_edge(UP, buff=0.5)
        got = VGroup(caption("Python:", 30, MUTED), Text("255.00000000000003", font=MONO, font_size=44,
                                                         color=TYPE_COL["float"])).arrange(RIGHT, buff=0.4)
        exp = VGroup(caption("by hand:", 30, MUTED), hand("255", 44, INK)).arrange(RIGHT, buff=0.4)
        pair = VGroup(exp, got).arrange(DOWN, buff=0.4, aligned_edge=LEFT).next_to(head, DOWN, buff=0.6)
        with self.voice(N["f1"]):
            self.play(FadeIn(head), FadeIn(pair))
            self.play(Circumscribe(got[1][-1], color=ACCENT, buff=0.06))
        third = VGroup(caption("1 ÷ 3  =", 32, INK), Text("0.333333…", font=MONO, font_size=36, color=INK)
                       ).arrange(RIGHT, buff=0.3)
        note = caption("0.17 can't be stored exactly in binary, so Python keeps the closest value it can", 26, MUTED)
        VGroup(third, note).arrange(DOWN, buff=0.35).next_to(pair, DOWN, buff=0.6)
        with self.voice(N["f2"]):
            self.wait(4)
            self.play(FadeIn(third))
            self.wait(3)
            self.play(FadeIn(note))
        self.play(FadeOut(VGroup(pair, third, note)))
        sh = IdleShell(width=9, rows=7, font_size=30, menu=True).next_to(head, DOWN, buff=0.35)
        with self.voice(N["f3"]):
            self.play(FadeIn(sh))
            sh.ask(self, "0.1 + 0.2", "0.30000000000000004")
        with self.voice(N["f4"]):
            first = sh.content[-1][:3]
            self.play(Circumscribe(first, color=ACCENT, buff=0.06))
        with self.voice(N["f5"]):
            sh.ask(self, "1500 * 17 / 100", "255.0")
            opt1 = self.option_label("1  reorder", sh, sh.content[-2])
            self.play(FadeIn(opt1), Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
            sh.ask(self, "17 / 100", "0.17")
        with self.voice(N["f6"]):
            self.play(sh.reset(), FadeOut(opt1))
            sh.ask(self, "round(1500 * 0.17)", "255")
            opt2 = self.option_label("2  round()", sh, sh.content[-2])
            self.play(FadeIn(opt2), Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        with self.voice(N["f6b"]):
            sh.ask(self, "round(255.6)", "256")
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.06))
            warn = caption("round changes the value: use it only when the task asks", 26, RED)
            warn.next_to(sh, DOWN, buff=0.3)
            self.play(FadeIn(warn))
        with self.voice(N["f6c"]):
            sh.ask(self, "1500 * 0.17", "255.00000000000003")
            opt3 = self.option_label("3  leave it", sh, sh.content[-2])
            self.play(FadeIn(opt3))
        rule = VGroup(caption("Match the sheet's sample output.", 26, ACCENT),
                      caption("Not clear?  Ask your TA or instructor.", 26, ACCENT)
                      ).arrange(RIGHT, buff=0.5).next_to(sh, DOWN, buff=0.3)
        with self.voice(N["f7"]):
            self.play(FadeOut(warn))
            self.play(FadeIn(rule[0]))
            self.wait(1.5)
            self.play(FadeIn(rule[1]))
        self.clear(head, sh, sh.content, rule, opt2, opt3)

    # ------------------------------------------------------------------ discounts
    def discounts(self):
        head = caption("Discounts", 40, ACCENT).to_edge(UP, buff=0.5)
        tag = price_tag("Rs. 1200", "15% OFF").move_to(LEFT * 3.6 + DOWN * 0.3)
        with self.voice(N["d1"]):
            self.play(FadeIn(head), FadeIn(tag, shift=DOWN * 0.3))
        work = hand_sheet(["10% of 1200 = 120", "5% = 60", "15% = 180", "1200 − 180 = 1020"], title="BY HAND", fs=30)
        work.move_to(RIGHT * 2.6 + DOWN * 0.3)
        with self.voice(N["d2"]):
            self.play(FadeIn(work[0]), FadeIn(work.head))
            for i in range(3):
                self.play(Write(work.lines[i]))
        with self.voice(N["d3"]):
            self.play(Write(work.lines[3]))
            self.play(Circumscribe(work.lines[3], color=ACCENT))
        self.play(FadeOut(tag), work.animate.scale(0.75).to_corner(DR, buff=0.4))
        sh = IdleShell(width=9.0, rows=9, font_size=26, menu=True).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.4)
        with self.voice(N["d4"]):
            self.play(FadeIn(sh))
            sh.ask(self, "price = 1200")
            sh.ask(self, "discount = price * 0.15")
            sh.ask(self, "price - discount", "1020.0")
            way1 = caption("way 1", 24, ACCENT).next_to(sh.content[-2], RIGHT, buff=0.5)
            self.play(FadeIn(way1))
        with self.voice(N["d5"]):
            sh.ask(self, "price * (1 - 0.15)", "1020.0")
            self.play(FadeIn(caption("way 2", 24, ACCENT).next_to(sh.content[-2], RIGHT, buff=0.5)))
        with self.voice(N["d6"]):
            self.play(Circumscribe(sh.content[-4], color=ACCENT, buff=0.05), Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
            self.play(FadeIn(tick(34).next_to(sh.content[-4], RIGHT, buff=0.2).set_z_index(6)),
                      FadeIn(tick(34).next_to(sh.content[-1], RIGHT, buff=0.2).set_z_index(6)))
            self.play(Circumscribe(work.lines[3], color=ACCENT, buff=0.05))
        with self.voice(N["d7"]):
            sh.ask(self, "price * 1 - 0.15", "1199.85")
            self.play(FadeIn(cross(34).next_to(sh.content[-1], RIGHT, buff=0.2).set_z_index(6)))
        with self.voice(N["d8"]):
            self.play(Circumscribe(sh.content[3], color=ACCENT, buff=0.06))
            self.play(Circumscribe(way1, color=ACCENT, buff=0.06))
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ profit and margin
    def margin(self):
        head = caption("Profit and profit margin", 40, ACCENT).to_edge(UP, buff=0.5)
        buy = VGroup(caption("bought for  (cost price)", 26, MUTED), hand("Rs. 1900", 40, INK)).arrange(DOWN, buff=0.15)
        sell = VGroup(caption("sold for  (selling price)", 26, MUTED), hand("Rs. 2500", 40, INK)).arrange(DOWN, buff=0.15)
        VGroup(buy, sell).arrange(RIGHT, buff=2.2).next_to(head, DOWN, buff=0.6)
        arr = Arrow(buy.get_right(), sell.get_left(), buff=0.3, color=MUTED)
        with self.voice(N["m1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(buy, shift=UP * 0.2))
            self.play(GrowArrow(arr), FadeIn(sell, shift=UP * 0.2))
        work = hand_sheet(["profit = 2500 − 1900 = 600",
                           "margin = 600 ÷ 2500 = 0.24",
                           "0.24 × 100 = 24  →  24%"], title="BY HAND", fs=30)
        work.next_to(VGroup(buy, sell), DOWN, buff=0.45)
        with self.voice(N["m2"]):
            self.play(FadeIn(work[0]), FadeIn(work.head))
            self.play(Write(work.lines[0]))
        with self.voice(N["m3"]):
            self.wait(4)
            self.play(Circumscribe(sell[1], color=ACCENT, buff=0.08))
        with self.voice(N["m4"]):
            self.play(Write(work.lines[1]))
            self.play(Write(work.lines[2]))
        bottom = Underline(work.lines[1][-9:-5], color=ACCENT)
        with self.voice(N["m5"]):
            self.play(Create(bottom))
            wrong = VGroup(cross(30), hand("600 ÷ 1900 × 100 ≈ 31.6", 26, RED)).arrange(RIGHT, buff=0.25)
            wrong.next_to(work, DOWN, buff=0.2)
            self.play(FadeIn(wrong))
        self.play(FadeOut(VGroup(head, buy, sell, arr, wrong, bottom, work)))

        ed, mem, sh, wt = self.layout(MARGIN, "margin.py", fs=20, ed_w=7.4, rows=8, mem_h=3.0, box_w=2.9)
        with self.voice(N["m6"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        steps = trace(MARGIN, inputs=["2500", "1900"])
        sh.restart(self, "margin.py")
        for st, key, look in zip(steps, ("m7", "m8", "m9", "m10", "m11", "m12"),
                                 (None, None, "selling", "profit", "profit", "margin")):
            wt.step(st, say=N[key], lookup=look, pause=0.5)
        self.play(ed.clear_pointer())
        sh.prompt(self)
        with self.voice(N["m13"]):
            p_l, m_l = sh.content[-3], sh.content[-2]
            self.play(FadeIn(tick(30).next_to(p_l, RIGHT, buff=0.15).set_z_index(6)),
                      FadeIn(tick(30).next_to(m_l, RIGHT, buff=0.15).set_z_index(6)))
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ currency
    def currency(self):
        head = caption("Currency conversion", 40, ACCENT).to_edge(UP, buff=0.5)
        rate = VGroup(caption("$1", 40, INK), caption("=", 40, MUTED), caption("Rs. 280.25", 40, INK)).arrange(RIGHT, buff=0.3)
        ask = caption("$35  =  Rs. ?   (to the nearest rupee)", 32, ACCENT)
        VGroup(rate, ask).arrange(DOWN, buff=0.35).next_to(head, DOWN, buff=0.5)
        with self.voice(N["c1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(rate))
            self.play(FadeIn(ask))
        work = hand_sheet(["35 × 280 = 9800", "35 × 0.25 = 8.75", "9800 + 8.75 = 9808.75",
                           "nearest rupee:  9809"], title="BY HAND", fs=30)
        work.next_to(ask, DOWN, buff=0.4)
        with self.voice(N["c2"]):
            self.play(FadeIn(work[0]), FadeIn(work.head))
            self.play(Write(work.lines[0]))
            self.play(Write(work.lines[1]))
        with self.voice(N["c3"]):
            self.play(Write(work.lines[2]))
            self.play(Write(work.lines[3]))
        self.play(FadeOut(VGroup(head, rate, ask, work)))

        ed, mem, sh, wt = self.layout(CURRENCY, "currency.py", fs=20, ed_w=7.4, rows=6, mem_h=2.4, box_w=2.9, min_lines=5)
        with self.voice(N["c4"]):
            self.play(FadeIn(ed))
            for n, txt in ((1, "rate"), (2, "float(input("), (3, "round(dollars * rate)")):
                r = ed.span_of(n, txt)
                self.play(Create(r), run_time=0.6)
                self.play(FadeOut(r), run_time=0.4)
            self.play(FadeIn(mem), FadeIn(sh))
        steps = trace(CURRENCY, inputs=["35"])
        sh.restart(self, "currency.py")
        wt.step(steps[0], say=N["c5"], pause=0.5)
        wt.step(steps[1], say=N["c6"], pause=0.5)
        calc = VGroup(code_chip("35.0 * 280.25", 26), caption("→", 28, MUTED), code_chip("9808.75", 26),
                      caption("→ round →", 26, MUTED), code_chip("9809", 26)).arrange(RIGHT, buff=0.2)
        if calc.width > ed.frame.width:       # keep it under the editor, clear of the shell
            calc.scale_to_fit_width(ed.frame.width)
        calc.next_to(ed.frame, DOWN, buff=0.4).align_to(ed.frame, LEFT)
        with self.voice(N["c7"]):
            self.play(ed.point_to(3), run_time=0.8)
            inner = ed.span_of(3, "dollars * rate")
            self.play(Create(inner))
            self.play(FadeIn(calc[0]))
            self.play(FadeIn(calc[1]), FadeIn(calc[2]))
            outer = ed.span_of(3, "round(dollars * rate)")
            self.play(FadeOut(inner), Create(outer))
            self.play(FadeIn(calc[3]), FadeIn(calc[4]))
            wt.step(steps[2], pause=0.3)
            self.play(FadeOut(outer))
        with self.voice(N["c8"]):
            wt.step(steps[3], lookup="rupees", pause=0.3)
            self.play(FadeIn(tick(30).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)))
        self.play(ed.clear_pointer())
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ bug hunt
    def bug_hunt(self):
        head = caption("Bug hunt", 34, ACCENT).to_edge(DOWN, buff=0.35).to_edge(LEFT, buff=0.5)
        ed, mem, sh, wt = self.layout(TAX_BUG, "invoice.py", rows=7)
        steps = trace(TAX_BUG, inputs=["1500"])
        with self.voice(N["b1"]):
            self.play(FadeIn(head), FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "invoice.py")
            self.quick_run(wt, steps)
            self.play(ed.clear_pointer())
        hand_tax = hand_sheet(["by hand:  tax = 255,  total = 1755"], fs=24).next_to(ed, DOWN, buff=0.3).align_to(ed.frame, LEFT)
        with self.voice(N["b2"]):
            self.play(FadeIn(hand_tax))
            tax_l = sh.content[-2]
            self.play(Circumscribe(tax_l, color=RED, buff=0.05))
            self.play(FadeIn(cross(30).next_to(tax_l, RIGHT, buff=0.15).set_z_index(6)),
                      FadeIn(cross(30).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)))
        with self.voice(N["b3"]):
            self.play(Circumscribe(mem.box("tax"), color=RED, buff=0.05))
            self.play(Circumscribe(mem.box("price"), color=ACCENT, buff=0.05))
        with self.voice(N["b4"]):
            bar = ed.flash_line(1)
            self.play(FadeIn(bar))
            self.wait(1.5)
            ed.replace_line(self, 1, "tax_rate = 0.17")
            self.play(FadeOut(bar), sh.reset(), mem.reset(), *[FadeOut(m) for m in self.mobjects
                                                               if isinstance(m, Text) and m.text in ("✓", "✗")])
            sh.restart(self, "invoice.py")
            self.quick_run(wt, trace(TAX, inputs=["1500"]))
            self.play(ed.clear_pointer())
        self.play(*[FadeOut(m) for m in self.mobjects if m is not head])

        ed, mem, sh, wt = self.layout(MARGIN_BUG, "margin.py", fs=21, ed_w=7.6, rows=7, mem_h=2.4, box_w=2.7,
                                      min_lines=5)
        steps = trace(MARGIN_BUG, inputs=["2500", "1900"])
        with self.voice(N["b5"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "margin.py")
            self.quick_run(wt, steps)
            self.play(ed.clear_pointer())
        hand_m = hand_sheet(["by hand:  margin = 24%"], fs=24).next_to(ed, DOWN, buff=0.3).align_to(ed.frame, LEFT)
        with self.voice(N["b6"]):
            self.play(FadeIn(hand_m))
            self.play(Circumscribe(sh.content[-1], color=RED, buff=0.05))
            self.play(FadeIn(cross(30).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)))
        order = VGroup(code_chip("cost / selling", 24), caption("→ 0.76", 24, INK),
                       code_chip("* 100", 24), caption("→ 76.0", 24, INK),
                       code_chip("selling -", 24), caption("→ 2424.0", 24, RED)).arrange(RIGHT, buff=0.15)
        order.next_to(hand_m, DOWN, buff=0.3).align_to(ed.frame, LEFT)
        if order.width > ed.frame.width:
            order.scale_to_fit_width(ed.frame.width).align_to(ed.frame, LEFT)
        with self.voice(N["b7"]):
            wrong_part = ed.span_of(3, "cost / selling * 100")
            self.play(Create(wrong_part))
            for i in range(0, 6, 2):
                self.play(FadeIn(order[i]), FadeIn(order[i + 1]), run_time=0.9)
                self.wait(0.6)
        with self.voice(N["b8"]):
            self.play(FadeOut(wrong_part), FadeOut(order))
            ed.replace_line(self, 3, "margin = (selling - cost) / selling * 100")
            self.play(sh.reset(), mem.reset(), *[FadeOut(m) for m in self.mobjects
                                                 if isinstance(m, Text) and m.text in ("✓", "✗")])
            sh.restart(self, "margin.py")
            self.quick_run(wt, trace(MARGIN_FIX, inputs=["2500", "1900"]))
            self.play(ed.clear_pointer())
            self.play(FadeIn(tick(30).next_to(sh.content[-1], RIGHT, buff=0.15).set_z_index(6)))
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ predict
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.45)
        ed = IdleEditor(PREDICT, "sale.py", width=9.8, font_size=26, menu=True).move_to(UP * 0.1)
        with self.voice(N["pr1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        bar = pause_bar().next_to(ed, DOWN, buff=0.4)
        with self.voice(N["pr2"]):
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar), FadeOut(head))
        ed2, mem, sh, wt = self.layout(PREDICT, "sale.py", fs=20, ed_w=7.4, rows=6, mem_h=2.4, label_w=2.0, box_w=2.6, min_lines=5)
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "sale.py")
        steps = trace(PREDICT)
        for st, key, look in zip(steps, ("pr3", "pr4", "pr5", "pr6", "pr7"),
                                 (None, "price", "price", "discount", "sale_price")):
            wt.step(st, say=N[key], lookup=look, pause=0.4)
        with self.voice(N["pr8"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=ACCENT, buff=0.06))
        self.wait(0.5)
        self.play(*[FadeOut(m) for m in self.mobjects])

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        card = pattern_card(**CARD, width=6.8, code_fs=22).scale(0.92).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.2)
        spec = [("8%", "* 0.08"), ("", "or  * 8 / 100"), ("tax", "price * tax_rate"), ("discount", "price - discount"),
                ("", "or  price * (1 - 0.15)"), ("margin", "profit / selling * 100"), ("currency", "round(dollars * rate)")]
        rows = VGroup()
        for lab, code in spec:
            l = caption(lab, 26)
            if code.startswith("or  "):
                c = VGroup(caption("or", 24, MUTED), code_chip(code[4:], 24)).arrange(RIGHT, buff=0.2)
            else:
                c = code_chip(code, 24)
            rows.add(VGroup(l, c))
        y = 2.5
        for r in rows:
            r[0].move_to([-6.6, y, 0], aligned_edge=LEFT)
            r[1].move_to([-4.9, y, 0], aligned_edge=LEFT)
            y -= 0.58
        only = caption("round() changes the value: only if the task asks", 22)
        last = VGroup(caption("a float can be a tiny bit off: check the first digits", 22),
                      caption("form unclear?  ask your TA or instructor", 22, ACCENT)
                      ).arrange(DOWN, buff=0.1, aligned_edge=LEFT)
        only.next_to(rows[6], DOWN, buff=0.22).align_to([-6.6, 0, 0], LEFT)
        last.next_to(only, DOWN, buff=0.3).align_to([-6.6, 0, 0], LEFT)
        rows[6].add(only)
        rows.add(last)
        self.play(FadeIn(head))
        with self.voice(N["rc1"]):
            self.play(FadeIn(card, shift=LEFT * 0.3))
        for key, idx in (("rc2", [0, 1]), ("rc3", [2, 3, 4]), ("rc4", [5]), ("rc5", [6]), ("rc6", [7])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Reading error messages", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc7"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, card, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
