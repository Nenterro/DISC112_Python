"""Unit 1 · Video 2 — Variables & the dry run.  Builds on: 1.1.

Introduces (first appearance in the course): the Memory panel (no type tags yet: those come in 1.3),
the 'look it up' animation, memory on paper, the four-step dry run routine.

Render:  ..\\.venv\\Scripts\\manim -qh u1_02_variables.py Variables
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402

N = dict(
    # ---- intro
    intro="In the last video, every print showed text that we typed straight into the code. "
          "In this video, your programs will learn to remember things, using variables.",
    intro2="You'll learn how to store a value, how to use it, and how to change it. "
           "And you'll learn one of the most important skills in this course: the dry run. "
           "That means running code yourself, one line at a time, to work out exactly what it does.",
    # ---- why
    why1="Here's a small program for our shop. It prints our customer, Sara, in two places.",
    why2="Now a different customer walks in: Bilal. We have to find and change every place Sara appears. "
         "Here it's two lines. In a real program it could be fifty, and missing just one is a bug.",
    why3="With a variable, Sara is written once, at the top, in a variable called customer. "
         "Both prints use customer. To change the customer, we change one line.",
    why4="And soon, in video one point seven, the customer won't be written in the code at all. "
         "The user will type it while the program runs, and the program will need somewhere to keep it. "
         "That's what variables are for.",
    # ---- the box
    bx1="Here's a good way to picture a variable: a box with a label on it. "
        "The label is the variable's name. What's inside the box is its value.",
    bx2="You choose what the label says. Python doesn't read English, so price, cost, or even just p, would all work "
        "exactly the same way. The name isn't part of Python's rules. It's simply how you find the box again.",
    bx3="A box holds one value at a time. Put sixty in, and the fifty comes out, and is gone for good.",
    bx4="Looking inside a box doesn't empty it. When Python uses a value, it takes a copy, "
        "and the box keeps what it had.",
    bx5="In this course, we'll draw each box like this: the label on the left, and what's inside, on the right.",
    # ---- storing
    st1="Here's how you create a variable in Python. The variable's name, then an equals sign, then a value. "
        "Here, the name is customer, and the value is the text Sara, in quotes.",
    st2="In Python, this equals sign doesn't mean 'is equal to', like in maths. It's an instruction. "
        "It means: put the value on the right into the box named on the left.",
    st3="A good way to read it out loud is: customer gets Sara.",
    st4="Python always deals with the right side first. It works out the value, then puts it in the box. "
        "Right now the right side is just a value we typed, but soon it will be a calculation, and this order will matter.",
    mem1="Normally, you can't see the boxes Python keeps. So in this course, we'll draw them, in this panel called Memory. "
         "It isn't part of IDLE. It's a picture we add, to show you something that's normally invisible.",
    mem2="Each variable gets one row: its label on the left, and the value it currently holds, in the box.",
    mem3="Let's run it. The yellow highlight is on line one. Python puts Sara in a box labelled customer. "
         "Notice that nothing appears in the shell. Storing a value doesn't show anything.",
    mem4="The box shows quotes, to remind us the value is text. When it's printed, the quotes won't appear, "
         "just like in the last video.",
    num1="Line two: price gets fifty. There are no quotes around fifty, because it's a number, not text. "
         "You'll learn all about numbers in the next video.",
    # ---- using
    use1="Line three: print, customer. There are no quotes around customer. When Python sees a variable name without quotes, "
         "it looks in that box, and uses a copy of the value it finds there.",
    use2="Line four does the same with price, and the shell shows fifty.",
    q1="Now, a very common mix-up. In the shell, let's put Sara in customer again. "
       "Then compare print with quotes around customer, and print without them.",
    q2="With quotes, it's text. Python prints the word customer, exactly as written.",
    q3="Without quotes, it's a variable name. Python looks in the customer box, and prints what's inside: Sara.",
    q4="So remember: quotes mean 'exactly this text'. No quotes means 'look in this box'.",
    # ---- types
    ty1="So far, our boxes have held two kinds of value: text, like Sara, and a number, like fifty. "
        "Python keeps track of what kind of value is in every box. The kind of value is called its type.",
    ty2="Here are the types you'll use in this course. This is just a first look. Each one gets its own video when you need it.",
    ty3="Text is called a string, s t r for short. A string is always inside quotes.",
    ty4="A whole number is called an integer, i n t for short. No quotes, and no decimal point.",
    ty5="A number with a decimal point is called a float. Prices like forty nine point nine nine are floats.",
    ty6="True and False, with capital letters, are their own type, called a boolean, b o o l for short. "
        "You'll use them when your programs start making decisions, in unit two.",
    ty7="And a list holds several values in one box, inside square brackets. You'll meet lists in unit four.",
    ty8="Careful: the quotes and the decimal point decide the type, not how the value looks. "
        "Fifty in quotes is a string, even though it looks like a number. Fifty point zero is a float. "
        "And plain fifty is an int.",
    ty9="You can always ask Python for a value's type, with type. Ignore the word class. "
        "The part in quotes is the type.",
    ty10="From now on, the Memory panel shows each box's type in a small coloured tag. "
         "You'll learn what you can do with each type, starting with numbers in the next video.",
    # ---- changing
    re1="Variables can change while the program runs. That's why they're called variables. Look at this program.",
    re2="Line one: price gets fifty.",
    re3="Line two prints price. Python looks it up, and shows fifty.",
    re4="Line three: price gets sixty. A box holds one value at a time, so fifty is replaced. "
        "It's gone. Python doesn't keep the old value anywhere.",
    re5="Line four is exactly the same instruction as line two. But this time it shows sixty.",
    re6="The same line can show different things, depending on when it runs. "
        "What a variable holds depends on which lines have already run.",
    # ---- copying
    cp1="Here's a trickier one. Before we run it, predict what the last two lines show. Pause the video if you need to.",
    cp2="Line one: price gets sixty.",
    cp3="Line two: old price equals price. Right side first. The right side is price, with no quotes, "
        "so Python looks in the price box, and copies sixty. Then it puts that sixty in a new box, old price.",
    cp4="Line three: price gets seventy. Only the price box changes. Old price still holds sixty. "
        "Line two copied the value sixty. It didn't connect the two boxes.",
    cp5="So line four shows sixty,",
    cp6="and line five shows seventy.",
    cp7="If you predicted seventy twice, that's a very common mistake. The cure is to follow the lines in order, "
        "and keep track of memory after each one. That's the dry run, and we'll practise it at the end of this video.",
    # ---- naming
    nm1="You choose your own variable names, but there are a few rules.",
    nm2="A name can use letters, digits, and the underscore. It can't start with a digit. And it can't contain spaces, "
        "or symbols like the minus sign.",
    nm3="If you break a rule, Python won't run the line at all. In the shell, it shows a syntax error, "
        "which means: this isn't valid Python.",
    nm4="Capitals matter. price with a small p and Price with a capital P are two different names, "
        "just like print and Print in the last video.",
    nm5="And don't use print as a variable name. Python will let you, but after that, print stops working.",
    nm6="Good names say what they hold. price is better than p. old price is better than x. "
        "When a name needs two words, join them with an underscore.",
    # ---- bug hunt
    bug1="Bug hunt. This program should print the customer. Let's run it.",
    bug2="Python stops at line two, with an error. Read the last line first. NameError: name Customer, with a capital C, "
         "is not defined.",
    bug3="Python looked for a box labelled Customer, with a capital C, and found nothing. "
         "There is only customer, with a small c. Python even suggests it: did you mean customer?",
    bug4="The line above the message shows the code that failed, print Customer, so you know exactly where to look.",
    bug5="The fix: make the spelling match exactly. Now it prints Sara.",
    bug6="Here's another way to get the same error. Can you see the problem before we run it?",
    bug7="NameError again: price is not defined. And this time, Python's suggestion, print, is no help at all. "
         "A suggestion is only a guess, based on similar spelling.",
    bug8="The real problem is the order. Line one runs first, and asks for price, but there's no box labelled price yet. "
         "Line two hasn't run.",
    bug9="The fix: store the value before you use it. Swap the lines, and it works.",
    # ---- the dry run
    dr1="You've now watched several programs run line by line, with memory drawn next to them. "
        "That's exactly what a dry run is: running the code yourself, without the computer.",
    dr2="Here's the routine. Start at line one.",
    dr3="Ask: does this line store a value? If yes, update memory.",
    dr4="Ask: does it print? If yes, write down exactly what appears.",
    dr5="Then move to the next line, and repeat, until you reach the end.",
    dr6="On paper, memory is just a small table, with a column for each variable. "
        "When a value changes, cross out the old one, and write the new one next to it.",
    dr7="Why bother, when you could just run the code? Because when a program gives the wrong answer, "
        "and no error message appears, a dry run is how you find the line that went wrong. "
        "We'll use it in every lab guide in this course.",
    # ---- predict
    pr1="Your turn. Dry run this program on paper, and write down exactly what the shell will show.",
    pr2="Pause the video now.",
    pr3="Let's check, one line at a time. Line one: item gets Tea.",
    pr4="Line two: price gets fifty.",
    pr5="Line three: item gets Coffee. Tea is replaced.",
    pr6="Line four: print item, no quotes. Look it up: Coffee.",
    pr7="Line five: print, with quotes around price. Quotes mean text, so it prints the word price.",
    pr8="Line six: price gets eighty.",
    pr9="Line seven: print price, no quotes. Eighty.",
    pr10="Coffee, price, eighty. If you got all three, well done.",
    # ---- recap
    rc1="Let's recap. A variable is a labelled box that holds one value. You choose the label. "
        "The equals sign means store: work out the right side first, then put it in the box named on the left.",
    rc2="A variable name without quotes means: look in that box. Text in quotes is just text.",
    rc3="Storing a new value replaces the old one, so what a variable holds depends on which lines have run.",
    rcT="Every value has a type. Text in quotes is a string, a whole number is an int, and a number with a decimal point is a float.",
    rc4="Names use letters, digits and underscores, can't start with a digit, and capitals matter. "
        "A NameError usually means a spelling mismatch, or a variable used before it was stored.",
    rc5="A dry run means following the code line by line, keeping track of memory and output.",
    rc6="In the next video, we'll put numbers to work, with arithmetic.",
)

# subtitles for lines where the voice spells a word out
CAP = dict(
    ty3="Text is called a string, str for short. A string is always inside quotes.",
    ty4="A whole number is called an integer, int for short. No quotes, and no decimal point.",
    ty6="True and False, with capital letters, are their own type, called a boolean, bool for short. "
        "You'll use them when your programs start making decisions, in unit two.",
)

WHY_OLD = """print('Customer:')
print('Sara')
print('Order for:')
print('Sara')
"""
WHY_NEW = """customer = 'Sara'
print('Customer:')
print(customer)
print('Order for:')
print(customer)
"""
STORE = """customer = 'Sara'
price = 50
print(customer)
print(price)
"""
CHANGE = """price = 50
print(price)
price = 60
print(price)
"""
COPY = """price = 60
old_price = price
price = 70
print(old_price)
print(price)
"""
BUG1 = """customer = 'Sara'
print(Customer)
"""
BUG2 = """print(price)
price = 50
"""
PREDICT = """item = 'Tea'
price = 50
item = 'Coffee'
print(item)
print('price')
price = 80
print(price)
"""


def pause_bar(fs=30):
    bars = VGroup(*[Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                    for _ in range(2)]).arrange(RIGHT, buff=0.15)
    return VGroup(bars, caption("Pause the video now", fs, ACCENT)).arrange(RIGHT, buff=0.3)


class Variables(NarratedScene):
    tags_on = False      # type tags appear in the Memory panel once the types chapter has explained them

    def construct(self):
        for title, part in [("Intro", self.intro), ("Why programs need to remember", self.why),
                            ("A variable is a labelled box", self.box),
                            ("Storing a value: =", self.storing), ("Using a variable", self.using),
                            ("Quotes or no quotes?", self.quotes),
                            ("Kinds of value: types", self.types), ("Changing a variable", self.changing),
                            ("Right side first", self.copying), ("Naming rules", self.naming),
                            ("Bug hunt: NameError", self.bug_hunt), ("The dry run", self.dry_run),
                            ("Predict the output", self.predict), ("Recap", self.recap)]:
            self.chapter(title)
            part()

    # three-window layout used by every walkthrough in this video
    def layout(self, code, filename, rows=5, mem_h=2.5, wide=False):
        if wide:      # error demos: a full-width shell, so tracebacks don't wrap
            ed = IdleEditor(code, filename, width=6.6, font_size=26, menu=True, min_lines=3).to_corner(UL, buff=0.4)
            mem = MemoryPanel(width=6.3, height=mem_h, font_size=24, show_tags=self.tags_on, label_w=2.15).to_corner(UR, buff=0.4)
            sh = IdleShell(width=13.3, rows=rows, font_size=20, menu=True).to_edge(DOWN, buff=0.35)
            return ed, mem, sh, Walkthrough(self, ed, mem, sh)
        ed = IdleEditor(code, filename, width=6.6, font_size=26, menu=True, min_lines=7)
        ed.to_corner(UL, buff=0.4).shift(DOWN * 0.3)
        mem = MemoryPanel(width=6.3, height=mem_h, font_size=24, show_tags=self.tags_on, label_w=2.15).to_corner(UR, buff=0.4)
        sh = IdleShell(width=6.3, rows=rows, font_size=18, menu=True).to_corner(DR, buff=0.4)
        return ed, mem, sh, Walkthrough(self, ed, mem, sh)

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · VIDEO 2", "Variables & the dry run", "storing values, using them, changing them")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ why
    def why(self):
        ed = IdleEditor(WHY_OLD, "customer.py", width=6.4, font_size=28, menu=True, min_lines=5)
        ed.move_to(LEFT * 3.4 + UP * 0.3)
        with self.voice(N["why1"]):
            self.play(FadeIn(ed))
            marks = VGroup(ed.span_of(2, "'Sara'"), ed.span_of(4, "'Sara'"))
            self.play(Create(marks))
        with self.voice(N["why2"]):
            self.play(FadeOut(marks))
            for n in (2, 4):
                bar = ed.flash_line(n, color=ACCENT)
                self.add(bar)
                ed.replace_line(self, n, "print('Bilal')")
                self.play(FadeOut(bar), run_time=0.4)
                self.wait(0.6)
            cnt = caption("2 edits  ·  in a big program: 50?", 26, RED).next_to(ed, DOWN, buff=0.35)
            self.play(FadeIn(cnt))
        ed2 = IdleEditor(WHY_NEW, "customer.py", width=6.4, font_size=28, menu=True, min_lines=5)
        ed2.move_to(RIGHT * 3.4 + UP * 0.3)
        with self.voice(N["why3"]):
            self.play(FadeIn(ed2, shift=LEFT * 0.3))
            top = ed2.span_of(1, "'Sara'")
            uses = VGroup(ed2.span_of(3, "customer"), ed2.span_of(5, "customer"))
            self.play(Create(top))
            self.play(Create(uses))
            one = caption("1 edit", 26, TYPE_COL["str"]).next_to(ed2, DOWN, buff=0.35)
            self.play(FadeIn(one))
        with self.voice(N["why4"]):
            self.wait(1)
        self.clear(ed, ed2, cnt, one, top, uses)

    # ------------------------------------------------------------------ the box analogy
    def box(self):
        head = caption("A variable is a labelled box", 40, ACCENT).to_edge(UP, buff=0.5)
        brown, dark = "#c8a06a", "#8a6a3a"
        front = Rectangle(width=3.6, height=2.3, fill_color=brown, fill_opacity=0.28, stroke_color=brown, stroke_width=5)
        back = Polygon(front.get_corner(UL), front.get_corner(UL) + UP * 0.45 + RIGHT * 0.5,
                       front.get_corner(UR) + UP * 0.45 + LEFT * 0.5, front.get_corner(UR),
                       fill_color=dark, fill_opacity=0.5, stroke_color=brown, stroke_width=3)
        crate = VGroup(back, front).shift(DOWN * 0.5 + LEFT * 2.2)

        def tag(text):
            t = Text(text, font=MONO, font_size=34, color="#222222")
            bg = RoundedRectangle(corner_radius=0.08, width=max(1.3, t.width + 0.4), height=0.62,
                                  fill_color=WHITE, fill_opacity=1, stroke_color="#999999", stroke_width=1.5)
            t.move_to(bg)
            return VGroup(bg, t).next_to(front, UP, buff=0.6).align_to(front, LEFT).shift(LEFT * 0.4)

        label = tag("price")
        string = Line(label.get_bottom(), front.get_corner(UL) + RIGHT * 0.35, color="#999999", stroke_width=2)
        tag_lab = caption("label = the variable's name", 26, INK).next_to(front, RIGHT, buff=0.9).shift(UP * 0.5)
        val_lab = caption("inside = its value", 26, TYPE_COL["int"]).next_to(tag_lab, DOWN, buff=0.5, aligned_edge=LEFT)

        def val(v):
            return Text(str(v), font=MONO, font_size=56, color=TYPE_COL["int"])

        # new values wait above the box, right of the label and clear of the heading
        drop = front.get_top() + UP * 1.45 + RIGHT * 0.5
        v50 = val(50).move_to(drop)
        with self.voice(N["bx1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(crate, shift=UP * 0.2))
            self.play(FadeIn(label, shift=DOWN * 0.2), Create(string))
            self.play(FadeIn(tag_lab))
            self.play(FadeIn(v50))
            self.play(v50.animate.move_to(front.get_center()), run_time=1)
            self.play(FadeIn(val_lab))
        with self.voice(N["bx2"]):
            for text in ("cost", "p", "price"):
                self.wait(0.8)
                self.play(Transform(label, tag(text)), run_time=0.6)
            self.play(Circumscribe(label, color=ACCENT, buff=0.08), run_time=1.2)
        self.play(FadeOut(VGroup(tag_lab, val_lab)))
        with self.voice(N["bx3"]):
            v60 = val(60).move_to(drop)
            self.play(FadeIn(v60))
            self.play(v50.animate.shift(UP * 1.2 + RIGHT * 2.6).set_opacity(0.4), run_time=1)
            self.play(v60.animate.move_to(front.get_center()), FadeOut(v50, shift=RIGHT * 0.5), run_time=1)
            self.wait(0.6)
        with self.voice(N["bx4"]):
            copy = v60.copy()
            self.play(copy.animate.shift(RIGHT * 4.2 + UP * 0.3), run_time=1.2)
            note = caption("a copy", 26, MUTED).next_to(copy, DOWN, buff=0.2)
            self.play(FadeIn(note), Circumscribe(v60, color=ACCENT, buff=0.12), run_time=1.2)
            self.wait(0.8)
        # the same box, drawn the way the Memory panel draws it
        row_label = Text("price", font=MONO, font_size=40, color=INK)
        row_box = RoundedRectangle(corner_radius=0.1, width=3.6, height=0.8, stroke_color=MUTED, stroke_width=2,
                                   fill_color=BG, fill_opacity=1)
        row = VGroup(row_label, row_box).arrange(RIGHT, buff=0.6).shift(DOWN * 0.3)
        row_val = Text("60", font=MONO, font_size=40, color=TYPE_COL["int"]).move_to(row_box).set_z_index(1)
        with self.voice(N["bx5"]):
            self.play(FadeOut(VGroup(copy, note)))
            self.play(ReplacementTransform(label, row_label), ReplacementTransform(VGroup(crate, string), row_box),
                      ReplacementTransform(v60, row_val), run_time=1.6)
            self.wait(1)
        self.play(FadeOut(VGroup(head, row_label, row_box, row_val)))

    # ------------------------------------------------------------------ storing
    def storing(self):
        chip = code_chip("customer = 'Sara'", 60)
        # at this size the chip's standard padding leaves the end glyphs touching its edge
        chip[0].become(SurroundingRectangle(chip[1], buff=0.25, corner_radius=0.1, fill_color=WHITE, fill_opacity=1,
                                            stroke_width=0))
        chip.move_to(UP * 0.6)
        g = chip[1]          # glyphs (spaces have none): c u s t o m e r = ' S a r a '
        left, eq, right = g[0:8], g[8], g[9:15]
        with self.voice(N["st1"]):
            self.play(FadeIn(chip, shift=UP * 0.2))
            # braces under the chip (on the dark background), so every glyph stays readable
            parts = VGroup()
            for k, (part, words, col) in enumerate(((left, "a variable name", INK), (eq, "equals sign", ACCENT),
                                                    (right, "a value", TYPE_COL["str"]))):
                br = Brace(part, DOWN, color=col)
                br.next_to(chip, DOWN, buff=0.12).set_x(part.get_x())
                lab = caption(words, 26, col).next_to(br, DOWN, buff=0.15 + (0.45 if k == 1 else 0))
                parts.add(VGroup(br, lab))
                self.play(GrowFromCenter(br), FadeIn(lab), run_time=0.8)
                self.wait(0.4)
        with self.voice(N["st2"]):
            self.play(FadeOut(parts), run_time=0.4)
            ring = SurroundingRectangle(eq, color=ACCENT, buff=0.1)
            no = caption("not 'is equal to'", 28, MUTED).next_to(chip, DOWN, buff=0.5)
            self.play(Create(ring), FadeIn(no))
            self.wait(1.2)
            yes = caption("put the value on the right into the box named on the left", 28, ACCENT).move_to(no)
            self.play(FadeOut(no, shift=UP * 0.2), run_time=0.4)
            self.play(FadeIn(yes, shift=UP * 0.2), run_time=0.6)
        with self.voice(N["st3"]):
            say = caption("read it as:  customer gets 'Sara'", 30, INK).next_to(yes, DOWN, buff=0.4)
            self.play(FadeIn(say))
        with self.voice(N["st4"]):
            self.play(FadeOut(ring), FadeOut(say))
            arc = CurvedArrow(right.get_top() + UP * 0.3, left.get_top() + UP * 0.3, angle=PI / 3, color=ACCENT)
            # the step numbers sit beside the arrow's ends, not on them
            a1 = caption("1", 30, ACCENT).next_to(arc.get_start(), RIGHT, buff=0.2)
            a2 = caption("2", 30, ACCENT).next_to(arc.get_end(), LEFT, buff=0.25)
            self.play(FadeIn(a1), Circumscribe(right, color=ACCENT, buff=0.1))
            self.play(Create(arc), FadeIn(a2))
            self.wait(1)
        self.clear(chip, yes, a1, a2, arc)

        ed, mem, sh, wt = self.layout(STORE, "variables.py")
        self.ed, self.mem, self.sh, self.wt = ed, mem, sh, wt
        steps = trace(STORE)
        self.store_steps = steps
        with self.voice(N["mem1"]):
            self.play(FadeIn(ed), FadeIn(sh))
            self.wait(1.5)
            self.play(FadeIn(mem, shift=LEFT * 0.3))
            self.play(Circumscribe(mem, color=ACCENT, buff=0.06), run_time=1.5)
        with self.voice(N["mem2"]):
            demo = VGroup(caption("label", 24, MUTED), caption("value", 24, MUTED))
            demo[0].move_to(mem._row_pos(0), aligned_edge=LEFT)
            demo[1].move_to([mem.bg.get_left()[0] + mem.label_w + 1.45, mem._row_pos(0)[1], 0])
            box = RoundedRectangle(corner_radius=0.08, width=2.9, height=0.48, stroke_color=MUTED, stroke_width=2)
            box.move_to(demo[1])
            self.play(FadeIn(demo[0]))
            self.play(Create(box), FadeIn(demo[1]))
            self.wait(1.5)
            self.play(FadeOut(VGroup(demo, box)))
        sh.restart(self, "variables.py")
        wt.step(steps[0], say=N["mem3"])
        with self.voice(N["mem4"]):
            self.play(Circumscribe(mem.value_mob("customer"), color=TYPE_COL["str"], buff=0.06))
        wt.step(steps[1], say=N["num1"])

    # ------------------------------------------------------------------ using
    def using(self):
        ed, mem, sh, wt, steps = self.ed, self.mem, self.sh, self.wt, self.store_steps
        wt.step(steps[2], say=N["use1"], lookup="customer")
        wt.step(steps[3], say=N["use2"], lookup="price")
        self.play(ed.clear_pointer())
        sh.prompt(self)
        self.wait(0.6)
        self.clear(ed, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ quotes
    def quotes(self):
        sh = IdleShell(width=10, rows=6, font_size=28, menu=True).move_to(DOWN * 0.1)
        with self.voice(N["q1"]):
            self.play(FadeIn(sh))
            sh.ask(self, "customer = 'Sara'")
            self.wait(0.6)
        with self.voice(N["q2"]):
            sh.ask(self, "print('customer')", "customer")
            self.play(Circumscribe(sh.content[-1], color=TYPE_COL["str"], buff=0.06))
        with self.voice(N["q3"]):
            sh.ask(self, "print(customer)", "Sara")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        with self.voice(N["q4"]):
            rule = VGroup(
                VGroup(code_chip("'customer'", 30), caption("quotes: exactly this text", 28, TYPE_COL["str"])).arrange(RIGHT, buff=0.3),
                VGroup(code_chip("customer", 30), caption("no quotes: look in this box", 28, ACCENT)).arrange(RIGHT, buff=0.3),
            ).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(sh, DOWN, buff=0.3)
            # line the two explanations up in one column, whatever the chip widths
            cap_x = max(r[0].get_right()[0] for r in rule) + 0.3
            for r in rule:
                r[1].set_x(cap_x + r[1].width / 2)
            rule.set_x(0)
            # lift the shell AND its text together, so shell + rule sit centred in the frame
            dy = -VGroup(sh, rule).get_center()[1]
            self.play(VGroup(sh, sh.content).animate.shift(UP * dy))
            rule.next_to(sh, DOWN, buff=0.3)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rule], lag_ratio=0.6), run_time=1.6)
            self.wait(1.5)
        self.clear(sh, sh.content, rule)

    # ------------------------------------------------------------------ types (first look)
    def types(self):
        head = caption("Kinds of value: types", 40, ACCENT).to_edge(UP, buff=0.5)
        two = VGroup(
            VGroup(code_chip("'Sara'", 44), caption("text", 28, TYPE_COL["str"])).arrange(DOWN, buff=0.3),
            VGroup(code_chip("50", 44), caption("a number", 28, TYPE_COL["int"])).arrange(DOWN, buff=0.3),
        ).arrange(RIGHT, buff=2.0).shift(UP * 0.2)
        with self.voice(N["ty1"]):
            self.play(FadeIn(head))
            self.play(LaggedStart(*[FadeIn(t, shift=UP * 0.2) for t in two], lag_ratio=0.6), run_time=1.5)
        self.play(FadeOut(two))
        mem = MemoryPanel(width=8.0, height=3.95, font_size=28, label_w=2.3, box_w=4.3).to_edge(LEFT, buff=0.5).shift(DOWN * 0.3)
        mem.row_h = 0.66
        rows = [("customer", "Sara", "ty3", "text, always in quotes"),
                ("price", 50, "ty4", "whole number"),
                ("cost", 49.99, "ty5", "has a decimal point"),
                ("is_open", True, "ty6", "True or False  (unit 2)"),
                ("menu", ["tea", "coffee"], "ty7", "several values  (unit 4)")]
        with self.voice(N["ty2"]):
            self.play(FadeIn(mem))
        notes = VGroup()
        for i, (var, v, key, words) in enumerate(rows):
            with self.voice(N[key], caption=CAP.get(key)):
                self.play(mem.set_var(var, v))   # the engine fades long values in without the pop
                y = mem._row_pos(i)[1]
                note = caption(words, 26, TYPE_COL[type(v).__name__])
                note.move_to([mem.bg.get_right()[0] + 0.4, y, 0], aligned_edge=LEFT)
                self.play(FadeIn(note, shift=LEFT * 0.2), Circumscribe(mem.tag(var), color=ACCENT, buff=0.05))
                notes.add(note)
        self.wait(0.5)
        self.play(FadeOut(VGroup(mem, mem.contents(), notes)))

        trio = VGroup()
        for text, kind in (("'50'", "str"), ("50.0", "float"), ("50", "int")):
            chip = code_chip(text, 44)
            t = MemoryPanel()._make_tag({"str": "50", "float": 50.0, "int": 50}[kind]).scale(1.6)
            trio.add(VGroup(chip, t).arrange(DOWN, buff=0.35))
        trio.arrange(RIGHT, buff=1.6).shift(UP * 0.2)
        with self.voice(N["ty8"]):
            for item in trio:
                self.wait(0.8)
                self.play(FadeIn(item[0], shift=UP * 0.2))
                self.play(FadeIn(item[1], scale=1.4))
        self.play(FadeOut(trio))
        sh = IdleShell(width=10, rows=7, font_size=28, menu=True).next_to(head, DOWN, buff=0.4)
        with self.voice(N["ty9"]):
            self.play(FadeIn(sh))
            sh.ask(self, "type('Sara')", "<class 'str'>")
            sh.ask(self, "type(50)", "<class 'int'>")
            sh.ask(self, "type(49.99)", "<class 'float'>")
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.06))
        with self.voice(N["ty10"]):
            self.wait(1)
        self.play(FadeOut(VGroup(head, sh, sh.content)))
        self.tags_on = True

    # ------------------------------------------------------------------ changing
    def changing(self):
        ed, mem, sh, wt = self.layout(CHANGE, "change.py")
        steps = trace(CHANGE)
        with self.voice(N["re1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "change.py")
        wt.step(steps[0], say=N["re2"])
        wt.step(steps[1], say=N["re3"], lookup="price")
        wt.step(steps[2], say=N["re4"])
        wt.step(steps[3], say=N["re5"], lookup="price")
        with self.voice(N["re6"]):
            same = VGroup(ed.span_of(2, "print(price)"), ed.span_of(4, "print(price)"))
            self.play(Create(same))
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=ACCENT, buff=0.06))
            self.wait(1)
        self.play(ed.clear_pointer(), FadeOut(same))
        self.clear(ed, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ copying (right side first)
    def copying(self):
        ed, mem, sh, wt = self.layout(COPY, "copy.py")
        steps = trace(COPY)
        with self.voice(N["cp1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            bar = pause_bar(26).next_to(ed, DOWN, buff=0.35)
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar))
        sh.restart(self, "copy.py")
        wt.step(steps[0], say=N["cp2"])
        with self.voice(N["cp3"]):
            self.play(ed.point_to(2), run_time=0.8)
            rhs = ed.span_of(2, "price", occurrence=1)
            self.play(Create(rhs))
            self.wait(1)
            wt.step(steps[1], pause=0.4, lookup="price")
            self.play(FadeOut(rhs))
        wt.step(steps[2], say=N["cp4"])
        wt.step(steps[3], say=N["cp5"], lookup="old_price", pause=0.3)
        wt.step(steps[4], say=N["cp6"], lookup="price", pause=0.3)
        with self.voice(N["cp7"]):
            self.play(ed.clear_pointer())
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=ACCENT, buff=0.06))
        self.clear(ed, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ naming
    def naming(self):
        head = caption("Naming rules", 40, ACCENT).to_edge(UP, buff=0.5)
        with self.voice(N["nm1"]):
            self.play(FadeIn(head))
        good = ["price", "old_price", "item2"]
        bad = [("2nd_item", "starts with a digit"), ("total price", "has a space"), ("total-price", "has a symbol")]
        tick = lambda: Text("✓", font=UI, font_size=36, color=TYPE_COL["str"])
        cross = lambda: Text("✗", font=UI, font_size=36, color=RED)
        gcol = VGroup(*[VGroup(tick(), code_chip(n, 30)).arrange(RIGHT, buff=0.25) for n in good])
        bcol = VGroup(*[VGroup(cross(), code_chip(n, 30), caption(why, 24, MUTED)).arrange(RIGHT, buff=0.25)
                        for n, why in bad])
        for col in (gcol, bcol):
            col.arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        VGroup(gcol, bcol).arrange(RIGHT, buff=1.6, aligned_edge=UP).next_to(head, DOWN, buff=0.6)
        allowed = caption("letters  ·  digits  ·  _", 28, INK).next_to(VGroup(gcol, bcol), DOWN, buff=0.5)
        with self.voice(N["nm2"]):
            self.play(FadeIn(allowed))
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in gcol], lag_ratio=0.4), run_time=1.5)
            self.wait(0.8)
            self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.2) for r in bcol], lag_ratio=0.8), run_time=3)
        self.play(FadeOut(VGroup(gcol, bcol, allowed)))
        sh = IdleShell(width=11, rows=6, font_size=26, menu=True).next_to(head, DOWN, buff=0.4)
        with self.voice(N["nm3"]):
            self.play(FadeIn(sh))
            sh.ask(self, "2nd_item = 5", "SyntaxError: invalid decimal literal", kind="err")
            sh.ask(self, "total price = 5", "SyntaxError: invalid syntax", kind="err")
        self.play(FadeOut(VGroup(sh, sh.content)))
        pair = VGroup(code_chip("price", 40), caption("≠", 48, ACCENT), code_chip("Price", 40)).arrange(RIGHT, buff=0.5)
        pair.shift(UP * 0.8)
        with self.voice(N["nm4"]):
            self.play(FadeIn(pair))
            self.play(Circumscribe(pair[2][1][0], color=RED, buff=0.08), run_time=1.2)
        avoid = VGroup(cross(), code_chip("print = 5", 34), caption("allowed, but print stops working", 26, MUTED)
                       ).arrange(RIGHT, buff=0.3).next_to(pair, DOWN, buff=0.6)
        with self.voice(N["nm5"]):
            self.play(FadeIn(avoid))
        better = VGroup(
            VGroup(code_chip("p", 32), caption("→", 32, MUTED), code_chip("price", 32)).arrange(RIGHT, buff=0.3),
            VGroup(code_chip("x", 32), caption("→", 32, MUTED), code_chip("old_price", 32)).arrange(RIGHT, buff=0.3),
        ).arrange(RIGHT, buff=1.2).next_to(avoid, DOWN, buff=0.6)
        with self.voice(N["nm6"]):
            self.play(LaggedStart(*[FadeIn(b) for b in better], lag_ratio=0.6), run_time=1.5)
            self.play(Circumscribe(better[1][2], color=ACCENT, buff=0.06), run_time=1.2)
        self.wait(0.5)
        self.clear(head, pair, avoid, better)

    # ------------------------------------------------------------------ bug hunt
    def bug_hunt(self):
        ed, mem, sh, wt = self.layout(BUG1, "customer.py", rows=7, mem_h=1.6, wide=True)
        steps = trace(BUG1, path="C:/DISC112 Labs/customer.py")
        with self.voice(N["bug1"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            sh.restart(self, "customer.py")
            wt.step(steps[0], pause=0.3)
        with self.voice(N["bug2"]):
            wt.step(steps[1])
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["bug3"]):
            wrong = ed.span_of(2, "Customer", color=RED)
            self.play(Create(wrong))
            self.play(Circumscribe(mem.row("customer"), color=ACCENT, buff=0.06), run_time=1.5)
        with self.voice(N["bug4"]):
            self.play(FadeOut(wrong), run_time=0.4)
            self.play(Circumscribe(sh.content[-2], color=ACCENT, buff=0.05), run_time=1.5)   # the failing code line
        with self.voice(N["bug5"]):
            self.play(ed.clear_pointer())
            ed.replace_line(self, 2, "print(customer)")
            self.play(sh.reset(), mem.reset())
            sh.restart(self, "customer.py")
            for st in trace("customer = 'Sara'\nprint(customer)\n"):
                wt.step(st, pause=0.3)
            self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, sh.content, mem.contents())

        ed, mem, sh, wt = self.layout(BUG2, "price.py", rows=7, mem_h=1.6, wide=True)
        steps = trace(BUG2, path="C:/DISC112 Labs/price.py")
        with self.voice(N["bug6"]):
            self.play(FadeIn(ed), FadeIn(mem), FadeIn(sh))
            self.wait(2.5)
        with self.voice(N["bug7"]):
            sh.restart(self, "price.py")
            wt.step(steps[0])
            hint = sh.content[-1]
            self.play(Circumscribe(hint, color=ACCENT, buff=0.05), run_time=1.5)
        with self.voice(N["bug8"]):
            order = VGroup(caption("1st", 24, RED).next_to(ed.code[0], RIGHT, buff=0.4),
                           caption("2nd", 24, MUTED).next_to(ed.code[1], RIGHT, buff=0.4)).set_z_index(4)
            self.play(FadeIn(order))
            self.play(Circumscribe(mem.bg, color=RED, buff=0.05), run_time=1.5)
        with self.voice(N["bug9"]):
            self.play(ed.clear_pointer(), FadeOut(order))
            l1, l2 = ed.code[0], ed.code[1]
            d = ed.line_y(1) - ed.line_y(2)
            self.play(l1.animate.shift(DOWN * d), l2.animate.shift(UP * d), run_time=1.2)
            ed.code.submobjects = [l2, l1]
            ed.lines_src[:2] = ["price = 50", "print(price)"]
            self.play(sh.reset())
            sh.restart(self, "price.py")
            for st in trace("price = 50\nprint(price)\n"):
                wt.step(st, pause=0.3)
            self.play(ed.clear_pointer())
        self.clear(ed, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ the dry run
    def dry_run(self):
        head = caption("The dry run", 40, ACCENT).to_edge(UP, buff=0.5)
        what = caption("running the code yourself, without the computer", 32, INK).shift(UP * 0.3)
        with self.voice(N["dr1"]):
            self.play(FadeIn(head))
            self.wait(2.5)
            self.play(FadeIn(what, shift=UP * 0.2))
        self.play(FadeOut(what))
        steps = VGroup(*[caption(t, 30, INK) for t in (
            "1.  Start at line 1",
            "2.  Does it store a value?  →  update memory",
            "3.  Does it print?  →  write down exactly what appears",
            "4.  Next line. Repeat until the end")]).arrange(DOWN, buff=0.4, aligned_edge=LEFT)
        steps.next_to(head, DOWN, buff=0.6)
        for key, i in (("dr2", 0), ("dr3", 1), ("dr4", 2), ("dr5", 3)):
            with self.voice(N[key]):
                self.play(FadeIn(steps[i], shift=RIGHT * 0.3))
        self.play(steps.animate.scale(0.7).to_edge(LEFT, buff=0.6).shift(DOWN * 0.2))

        # memory on paper
        paper = RoundedRectangle(corner_radius=0.12, width=5.2, height=3.0, fill_color="#fbf6e6", fill_opacity=1,
                                 stroke_color="#c9bf9f", stroke_width=2).to_edge(RIGHT, buff=0.7).shift(DOWN * 0.2)
        ink = "#3a3020"
        h1 = Text("item", font=MONO, font_size=28, color=ink)
        h2 = Text("price", font=MONO, font_size=28, color=ink)
        h1.move_to(paper.get_top() + DOWN * 0.5 + LEFT * 1.25)
        h2.move_to(paper.get_top() + DOWN * 0.5 + RIGHT * 1.25)
        rule = Line(paper.get_left() + RIGHT * 0.3, paper.get_right() + LEFT * 0.3, color=ink, stroke_width=2)
        rule.move_to(paper.get_top() + DOWN * 0.85)
        mid = Line(paper.get_top() + DOWN * 0.25, paper.get_bottom() + UP * 0.25, color=ink, stroke_width=2)
        tea = Text("'Tea'", font=MONO, font_size=26, color=ink).next_to(rule, DOWN, buff=0.3).set_x(h1.get_x())
        p50 = Text("50", font=MONO, font_size=26, color=ink).next_to(rule, DOWN, buff=0.3).set_x(h2.get_x())
        cof = Text("'Coffee'", font=MONO, font_size=26, color=ink).next_to(tea, DOWN, buff=0.3)
        strike = Line(tea.get_left() + LEFT * 0.08, tea.get_right() + RIGHT * 0.08, color=RED, stroke_width=4)
        with self.voice(N["dr6"]):
            self.play(FadeIn(paper))
            self.play(FadeIn(VGroup(h1, h2)), Create(rule), Create(mid))
            self.play(Write(tea), Write(p50))
            self.wait(1)
            self.play(Create(strike))
            self.play(Write(cof))
        with self.voice(N["dr7"]):
            self.wait(1)
        self.clear(head, steps, paper, h1, h2, rule, mid, tea, p50, cof, strike)

    # ------------------------------------------------------------------ predict the output
    def predict(self):
        head = caption("Predict the output", 40, ACCENT).to_edge(UP, buff=0.5)
        ed = IdleEditor(PREDICT, "predict.py", width=6.6, font_size=28, menu=True).move_to(UP * 0.1)
        with self.voice(N["pr1"]):
            self.play(FadeIn(head))
            self.play(FadeIn(ed))
        bar = pause_bar().next_to(ed, DOWN, buff=0.4)
        with self.voice(N["pr2"]):
            self.play(FadeIn(bar))
        self.wait(3)
        self.play(FadeOut(bar), FadeOut(head))
        ed2, mem, sh, wt = self.layout(PREDICT, "predict.py")
        self.play(ReplacementTransform(ed, ed2), FadeIn(mem), FadeIn(sh))
        sh.restart(self, "predict.py")
        steps = trace(PREDICT)
        looks = {4: "item", 7: "price"}
        for st, key in zip(steps, ("pr3", "pr4", "pr5", "pr6", "pr7", "pr8", "pr9")):
            wt.step(st, say=N[key], lookup=looks.get(st.line), pause=0.4)
        with self.voice(N["pr10"]):
            self.play(ed2.clear_pointer())
            self.play(Circumscribe(VGroup(*sh.content[-3:]), color=ACCENT, buff=0.08))
        self.wait(0.6)
        self.clear(ed2, mem, sh, sh.content, mem.contents())

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        rows = [
            VGroup(code_chip("price = 50", 26), caption("store: right side first, then into the box on the left", 28)),
            VGroup(code_chip("print(price)", 26), caption("no quotes: look it up", 28),
                   code_chip("print('price')", 26), caption("quotes: just text", 28)),
            VGroup(caption("A new value replaces the old one", 28)),
            VGroup(caption("Types:", 28), code_chip("'Sara'", 26), caption("str", 28, TYPE_COL["str"]),
                   code_chip("50", 26), caption("int", 28, TYPE_COL["int"]),
                   code_chip("49.99", 26), caption("float", 28, TYPE_COL["float"]),
                   caption("(bool and list later)", 26, MUTED)),
            VGroup(caption("Names: letters, digits, _ · not starting with a digit · capitals matter", 28)),
            VGroup(caption("NameError: spelling mismatch, or used before it was stored", 28)),
            VGroup(caption("Dry run: line by line, tracking memory and output", 28)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.3)
        # one fixed pitch for every row, so rows with chips and plain-text rows are evenly spaced
        rows = VGroup(*rows)
        top = head.get_bottom()[1] - 0.45 - 0.25
        for i, r in enumerate(rows):
            r.move_to([0, top - i * 0.72, 0])
        left = min(r.get_left()[0] for r in rows)
        for r in rows:
            r.shift(RIGHT * (left - r.get_left()[0]))
        rows.set_x(0)
        self.play(FadeIn(head))
        for key, idx in (("rc1", [0]), ("rc2", [1]), ("rc3", [2]), ("rcT", [3]), ("rc4", [4, 5]), ("rc5", [6])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), run_time=0.7)
        nxt = caption("Next:  Arithmetic & order of operations", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc6"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
