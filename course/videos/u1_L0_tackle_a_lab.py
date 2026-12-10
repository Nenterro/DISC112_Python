"""Unit 1 · L1.0 — How to tackle a lab task.  Builds on: all of Unit 1 (1.1–1.10).

Introduces (first appearance in the course): the step tracker (the six-step routine: Understand, Break it down,
Spot the patterns, Plan, Build, Check), which comes back in every lab guide.
Uses: pattern cards (1.4 Remainder tricks, 1.7 Input -> process -> output, 1.8 Formula from words),
debug prints and build-a-bit-at-a-time (1.10), reading a ValueError (1.9).

Render:  ..\\.venv\\Scripts\\manim -qh u1_L0_tackle_a_lab.py TackleALab
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from engine.idle import *          # noqa: E402,F403
from engine.tracer import trace    # noqa: E402
from engine.l1_helpers import (step_tracker, editor, rewrite_editor, quick_run, TOP_SAFE)   # noqa: E402

N = dict(
    # ---- intro
    intro="You now know enough Python to solve real lab tasks. But knowing the pieces isn't the same as knowing "
          "where to start. In this video, you'll learn a routine for tackling any lab task, in six steps.",
    intro2="We'll use it on one small task, from start to finish. And you'll see the same six steps again "
           "in every lab guide in this course.",
    # ---- the routine
    why1="When you first read a lab task, it's tempting to start typing straight away. Sometimes that works. "
         "But when it doesn't, you end up with a page of code, a wrong answer, and no idea which line is to blame.",
    why2="The routine stops that from happening. Here are the six steps.",
    s1="One: understand. Read the task carefully. What goes in, what must come out, and what exact wording is required?",
    s2="Two: break it down. Split the task into small pieces that you can build and test one at a time.",
    s3="Three: spot the patterns. For each piece, ask: have I solved something like this before? "
       "Name the pattern, and bring out its card.",
    s4="Four: plan. Write the steps in plain English, as comments, before you write any code.",
    s5="Five: build. Write a little, run it, and check the values. Then add the next bit.",
    s6="Six: check. Compare your output with the sample, character by character. Then test the finished program "
       "with an example you've worked out by hand, and with some unusual inputs.",
    tuck="We'll keep the six steps at the top of the screen, and light up each step as we reach it.",
    # ---- step 1: understand
    u0="Step one: understand. Here's our task.",
    u1="A tea shop sells tea bags in packs of six, for one hundred and fifty rupees a pack. "
       "It also sells single bags, called loose bags, for thirty rupees each.",
    u2="The program asks how many tea bags the customer wants. Then it prints how many full packs they get, "
       "how many loose bags, and the total cost.",
    u3="The task comes with a sample run. Here, the customer types twenty.",
    u4="Now ask the three questions. What goes in? One whole number: how many tea bags.",
    u5="What must come out? Three lines: the full packs, the loose bags, and the total cost.",
    u6="And what's the exact wording? The prompt is: How many tea bags, question mark, space. "
       "Then Full packs, colon. Loose bags, colon. And Total cost, colon, R s dot. "
       "Your output should match these letter for letter.",
    u6b="If the sheet is unclear, or its sample doesn't match what Python gives, don't just guess. "
        "Note the options, and ask your TA or instructor in the lab.",
    u7="Before any code, draw the problem as a picture. Here are twenty tea bags.",
    u8="Put them into packs of six. One pack, two packs, three packs. That uses eighteen bags.",
    u9="Two bags are left over. That's too few for another pack, so they're sold loose.",
    u10="So for twenty bags, the answer is three packs and two loose bags. Now we know exactly what the program "
        "has to work out.",
    # ---- step 2: break it down
    b1="Step two: break it down. What are the small jobs inside this task?",
    b2="First, get the number of tea bags from the customer.",
    b3="Second, split it into full packs and loose bags.",
    b4="Third, work out the total cost.",
    b5="And fourth, show the three results.",
    b6="Each piece is small enough to write in a line or two, and to test on its own.",
    # ---- step 3: spot the patterns
    p1="Step three: spot the patterns. For each piece, ask: have I seen this kind of problem before?",
    p2="The whole task has a familiar shape: get a value from the user, calculate, then show the result. "
       "That's the Input, process, output pattern, from video one point seven. "
       "Pieces one and four are its first and last lines.",
    p3="Piece two is a grouping problem: how many full groups of six, and how many are left over. "
       "That's the Remainder tricks pattern, from video one point four. "
       "Floor division, with two slashes, counts the full groups. The percent sign gives what's left over.",
    p4="Piece three is a sentence in words: one hundred and fifty rupees a pack, and thirty rupees a loose bag. "
       "Turning words like that into a line of code is the Formula from words pattern, from video one point eight.",
    p5="Every piece now has a pattern you've already used. Nothing here is new. "
       "It's familiar code, in a new combination.",
    # ---- step 4: plan
    pl1="Step four: plan. Open a new file, tea packs dot p y, and write the plan as comments: "
        "one comment for each piece, in order.",
    pl2="Python ignores comments, so the plan can't break anything. But it gives you a map. "
        "Each comment marks the spot where the code for that piece will go.",
    pl3="If you can't write a step in plain English, you're not ready to write its code. "
        "Go back to step one, and read the task again.",
    # ---- step 5: build
    bd1="Step five: build. Start with piece one. Under its comment, ask how many tea bags, "
        "and turn the answer into an int. The prompt matches the sample exactly, including the space at the end.",
    bd2="Run it now, before writing anything else. Then, if something goes wrong, you know it's in this one line.",
    bd3="It asks, and we type twenty. No error. But nothing shows us what's in the tea bags box. "
        "So, just like in video one point ten, we add a debug print.",
    bd4="Run it again. The debug line shows twenty. Piece one works.",
    bd5="Piece one is done, so its debug print can go. Now piece two. "
        "packs gets tea bags, floor divided by six. loose bags gets tea bags, percent six. "
        "And a debug print for each one.",
    bd6="Run it with twenty. Three packs, and two loose bags. That matches our picture. Piece two works.",
    bd7="Those debug prints can go too. Piece three: cost gets packs times one hundred and fifty, "
        "plus loose bags times thirty. Multiplication happens before addition, as you learned in video one point three, "
        "so no brackets are needed. And one more debug print.",
    bd8="Run it. Five hundred and ten. Is that right? Three packs at one fifty is four hundred and fifty. "
        "Two loose bags at thirty is sixty. Four fifty plus sixty is five hundred and ten. Yes.",
    bd9="Last piece: the three results, with the exact wording from the sample. "
        "Each number goes through str, and plus joins it onto the text.",
    bd10="The debug print has done its job, so delete it. It isn't part of the output the task asks for.",
    bd11="Run it one more time, with twenty. Every line matches the sample, character for character.",
    # ---- step 6: check
    c0="Step six: check. First, compare your output with the sample, character by character. "
       "Lab checks are exact. A missing space is a different output. So is an extra point zero: "
       "five hundred and ten, and five hundred and ten point zero, are not the same.",
    c0b="Ours matched the sample exactly, back in step five.",
    c1="But matching one sample isn't enough. A program can get one example right by luck. "
       "So we test it some more.",
    c2="First, a new example, worked out by hand before we run anything. Fifteen tea bags.",
    c3="Fifteen floor divided by six is two, because two sixes make twelve.",
    c4="Fifteen percent six is three. That's fifteen minus twelve.",
    c5="The cost: two times one fifty is three hundred. Three times thirty is ninety. "
       "Three hundred plus ninety is three hundred and ninety.",
    c6="Now let's dry run the program with fifteen, and see if it agrees with our paper.",
    cl1="Line two asks the question, and the customer types fifteen. input gives the text fifteen. "
        "int turns it into the whole number fifteen, and it's stored in tea bags.",
    cl2="Line four: fifteen floor divided by six is two. packs gets two.",
    cl3="Line five: fifteen percent six is three. loose bags gets three.",
    cl4="Line seven: two times one fifty is three hundred. Three times thirty is ninety. "
        "Three hundred plus ninety is three hundred and ninety. cost gets three hundred and ninety.",
    cl5="Line nine: str turns two into text, and plus joins it on. Full packs, two.",
    cl6="Line ten: Loose bags, three.",
    cl7="Line eleven: Total cost, R s dot, three hundred and ninety. Everything matches our paper.",
    e1="Next, the edges. What if the customer wants exactly six bags? We expect one pack, no loose bags, "
       "and one hundred and fifty rupees.",
    e2="Correct. And fewer than six, say four? We expect no packs, four loose bags, and one hundred and twenty rupees.",
    e3="Correct again.",
    o1="Finally, an odd input. What if the customer types the word twenty, in letters?",
    o2="A ValueError, like the ones in video one point nine. Read the last line: int can't turn the letters "
       "t w e n t y into a whole number. And the File line above shows where: line two.",
    o3="That's fine for now. The labs in this unit expect the user to type a number when you ask for one. "
       "But it's good to know what your program does with an odd input, before someone else finds out for you.",
    o4="Our program passed every check. That's the whole routine, from start to finish.",
    # ---- recap
    rc1="Let's recap. Understand: what goes in, what must come out, and the exact wording. Then draw it as a picture.",
    rc2="Break it down into small pieces, and spot the pattern each piece uses.",
    rc3="Plan in comments. Build a bit at a time, running as you go, with debug prints to see the values.",
    rc4="And check. Match the sample character by character, then try an example worked out by hand, "
        "the edges, and an odd input.",
    rc5="In the next video, we'll use this routine on a real lab: Lab eight, tasks one and two.",
)

CAP = dict(
    u6="And what's the exact wording? The prompt is: How many tea bags, question mark, space. "
       "Then Full packs, colon. Loose bags, colon. And Total cost, colon, Rs. "
       "Your output should match these letter for letter.",
    pl1="Step four: plan. Open a new file, tea_packs.py, and write the plan as comments: "
        "one comment for each piece, in order.",
    cl7="Line eleven: Total cost, Rs., three hundred and ninety. Everything matches our paper.",
    c0="Step six: check. First, compare your output with the sample, character by character. "
       "Lab checks are exact. A missing space is a different output. So is an extra .0: "
       "510 and 510.0 are not the same.",
    o2="A ValueError, like the ones in video 1.9. Read the last line: int can't turn the letters "
       "'twenty' into a whole number. And the File line above shows where: line two.",
)

FILE = "tea_packs.py"
PLAN = """# 1. Ask how many tea bags
# 2. Split into full packs and loose bags
# 3. Work out the cost
# 4. Show the results
"""
B1 = """# 1. Ask how many tea bags
tea_bags = int(input('How many tea bags? '))
# 2. Split into full packs and loose bags
# 3. Work out the cost
# 4. Show the results
"""
B1D = """# 1. Ask how many tea bags
tea_bags = int(input('How many tea bags? '))
print('DEBUG tea_bags: ' + str(tea_bags))
# 2. Split into full packs and loose bags
# 3. Work out the cost
# 4. Show the results
"""
B2 = """# 1. Ask how many tea bags
tea_bags = int(input('How many tea bags? '))
# 2. Split into full packs and loose bags
packs = tea_bags // 6
loose_bags = tea_bags % 6
print('DEBUG packs: ' + str(packs))
print('DEBUG loose_bags: ' + str(loose_bags))
# 3. Work out the cost
# 4. Show the results
"""
B3 = """# 1. Ask how many tea bags
tea_bags = int(input('How many tea bags? '))
# 2. Split into full packs and loose bags
packs = tea_bags // 6
loose_bags = tea_bags % 6
# 3. Work out the cost
cost = packs * 150 + loose_bags * 30
print('DEBUG cost: ' + str(cost))
# 4. Show the results
"""
B4 = """# 1. Ask how many tea bags
tea_bags = int(input('How many tea bags? '))
# 2. Split into full packs and loose bags
packs = tea_bags // 6
loose_bags = tea_bags % 6
# 3. Work out the cost
cost = packs * 150 + loose_bags * 30
print('DEBUG cost: ' + str(cost))
# 4. Show the results
print('Full packs: ' + str(packs))
print('Loose bags: ' + str(loose_bags))
print('Total cost: Rs. ' + str(cost))
"""
FINAL = """# 1. Ask how many tea bags
tea_bags = int(input('How many tea bags? '))
# 2. Split into full packs and loose bags
packs = tea_bags // 6
loose_bags = tea_bags % 6
# 3. Work out the cost
cost = packs * 150 + loose_bags * 30
# 4. Show the results
print('Full packs: ' + str(packs))
print('Loose bags: ' + str(loose_bags))
print('Total cost: Rs. ' + str(cost))
"""
# The pattern cards exactly as 1.4 and 1.8 show them (u1_04_more_operators.SKELETON, u1_08_business_formulas.CARD)
CARD_14 = """boxes = ___ // ___       # full groups
left_over = ___ % ___    # what's left over
day = (___ + ___) % 7    # wrap round the week
odd_even = ___ % 2       # 0: even, 1: odd"""
CARD_18 = "# 1. by hand:  ___\n# 2. in code:\n___ = ___ * ___\n# 3. run it: same answer?"
PAPER = "#fbf6e6"
PAPER_EDGE = "#c9bf9f"
PAPER_INK = "#3a3020"
DESC = ("What goes in?  What must come out?  What exact wording?",
        "Split it into small pieces you can build and test one at a time",
        "Name the pattern each piece uses, and bring out its card",
        "Write the steps in plain English, as # comments",
        "Write a bit, run it, check the values, then add the next bit",
        "Match the sample character for character; then a hand-worked example, edges, an odd input")
PIECES = ("Get the number of tea bags", "Split into full packs and loose bags",
          "Work out the total cost", "Show the three results")


def pause_bar(fs=30):
    bars = VGroup(*[Rectangle(width=0.18, height=0.6, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
                    for _ in range(2)]).arrange(RIGHT, buff=0.15)
    return VGroup(bars, caption("Pause the video now", fs, ACCENT)).arrange(RIGHT, buff=0.3)


def paper(width, height):
    return RoundedRectangle(corner_radius=0.12, width=width, height=height, fill_color=PAPER, fill_opacity=1,
                            stroke_color=PAPER_EDGE, stroke_width=2)


def ink(text, fs=26, mono=False, color=PAPER_INK, weight=NORMAL):
    return Text(text, font=MONO if mono else UI, font_size=fs, color=color, weight=weight)


def tea_bag():
    body = RoundedRectangle(corner_radius=0.05, width=0.3, height=0.4, fill_color="#c8a06a", fill_opacity=1,
                            stroke_color="#8a6a3a", stroke_width=1.5)
    string = Line(body.get_top(), body.get_top() + UP * 0.22, color="#dddddd", stroke_width=1.5)
    tag = Square(0.12, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(body.get_top() + UP * 0.26)
    return VGroup(body, string, tag)


def fit_card(card, width=6.6):
    """Shrink a pattern card's title if it is wider than the card (long names like Input -> process -> output)."""
    room = width - 0.8
    if card.name.width > room:
        left = card.name.get_left()
        card.name.scale_to_fit_width(room).move_to(left, aligned_edge=LEFT)
    return card


def note_chip(text, fs=20):
    """A small working-out note (not code): dark chip, accent text."""
    t = Text(text, font=MONO, font_size=fs, color=ACCENT)
    bg = SurroundingRectangle(t, buff=0.08, corner_radius=0.06, fill_color=PANEL, fill_opacity=1, stroke_width=0)
    return VGroup(bg, t).set_z_index(4)


class TackleALab(NarratedScene):
    def construct(self):
        self.tracker = None
        for title, part in [("Intro", self.intro), ("The six-step routine", self.routine),
                            ("Step 1: Understand", self.understand), ("Step 2: Break it down", self.break_down),
                            ("Step 3: Spot the patterns", self.patterns), ("Step 4: Plan", self.plan),
                            ("Step 5: Build", self.build), ("Step 6: Check", self.check),
                            ("Recap", self.recap)]:
            self.chapter(title)
            part()

    def clear(self, *mobs):
        self.play(FadeOut(VGroup(*mobs)))

    # ------------------------------------------------------------------ intro
    def intro(self):
        card = title_card("UNIT 1 · LAB SKILLS", "How to tackle a lab task", "a six-step routine for every lab")
        with self.voice(N["intro"]):
            self.play(FadeIn(card, shift=UP * 0.3), run_time=1.2)
        self.say(N["intro2"])
        self.play(FadeOut(card))

    # ------------------------------------------------------------------ the routine
    def routine(self):
        flow = VGroup(*[caption(t, 26, c) for t, c in (
            ("read the task", INK), ("start typing", INK), ("40 lines", INK), ("wrong answer", RED),
            ("which line?", RED))])
        arrows = VGroup()
        row = VGroup()
        for i, f in enumerate(flow):
            if i:
                a = caption("→", 26, MUTED)
                arrows.add(a)
                row.add(a)
            row.add(f)
        row.arrange(RIGHT, buff=0.3)
        with self.voice(N["why1"]):
            for m in row:
                self.play(FadeIn(m, shift=RIGHT * 0.15), run_time=0.5)
                self.wait(0.35)
        self.play(FadeOut(row))
        tracker = step_tracker()
        self.tracker = tracker
        tracker.move_to(UP * 1.2)
        with self.voice(N["why2"]):
            self.play(LaggedStart(*[FadeIn(m, shift=UP * 0.2) for m in [*tracker.pills, *tracker.chevrons]],
                                  lag_ratio=0.12), run_time=2)
        desc = None
        for i in range(1, 7):
            with self.voice(N[f"s{i}"]):
                self.play(tracker.step_anim(i))
                new = caption(DESC[i - 1], 30, INK).next_to(tracker, DOWN, buff=1.0)
                if new.width > 12.8:
                    new.scale_to_fit_width(12.8)
                if desc is None:
                    self.play(FadeIn(new, shift=UP * 0.2))
                else:
                    self.play(FadeOut(desc, shift=UP * 0.2), run_time=0.4)     # one after the other: no overlap
                    self.play(FadeIn(new, shift=UP * 0.2), run_time=0.6)
                desc = new
        with self.voice(N["tuck"]):
            self.play(FadeOut(desc), tracker.step_anim(0))
            tracker.tuck(self)

    # ------------------------------------------------------------------ step 1: understand
    def understand(self):
        tr = self.tracker
        sheet = paper(12.6, 2.3)
        title = ink("Task: Tea packs", 28, weight=BOLD)
        lines = VGroup(*[ink(t, 24) for t in (
            "A tea shop sells tea bags in packs of 6, at Rs. 150 a pack. Single (loose) bags cost Rs. 30 each.",
            "Ask how many tea bags the customer wants. Print the number of full packs,",
            "the number of loose bags, and the total cost.")]).arrange(DOWN, buff=0.14, aligned_edge=LEFT)
        body = VGroup(title, lines).arrange(DOWN, buff=0.22, aligned_edge=LEFT)
        if body.width > 12.0:
            body.scale_to_fit_width(12.0)
        sheet.move_to([0, TOP_SAFE - 1.2, 0])
        body.move_to(sheet)
        with self.voice(N["u0"]):
            tr.set_step(self, 1)
            self.wait(0.6)
            self.play(FadeIn(sheet), FadeIn(title))
        with self.voice(N["u1"]):
            self.play(FadeIn(lines[0]))
        with self.voice(N["u2"]):
            self.play(FadeIn(lines[1:]))
        sh = IdleShell(width=7.2, rows=6, font_size=20, menu=True)
        sh.next_to(sheet, DOWN, buff=0.35).to_edge(LEFT, buff=0.5)
        sample_lab = caption("Sample run", 24, MUTED).next_to(sh, RIGHT, buff=0.4).align_to(sh, UP)
        with self.voice(N["u3"]):
            self.play(FadeIn(sh), FadeIn(sample_lab))
            quick_run(self, sh, FINAL, ["20"], FILE)
        c = sh.content     # restart, prompt, 20, full, loose, cost
        q_in = caption("In:  one whole number", 26, TYPE_COL["str"])
        q_out = caption("Out:  three lines", 26, TYPE_COL["int"])
        q_word = caption("Wording:  exactly as shown", 26, ACCENT)
        qs = VGroup(q_in, q_out, q_word).arrange(DOWN, buff=0.3, aligned_edge=LEFT).next_to(sample_lab, DOWN, buff=0.35,
                                                                                            aligned_edge=LEFT)
        with self.voice(N["u4"]):
            b_in = SurroundingRectangle(c[2], color=TYPE_COL["str"], buff=0.06)
            self.play(Create(b_in), FadeIn(q_in, shift=RIGHT * 0.2))
        with self.voice(N["u5"]):
            b_out = SurroundingRectangle(VGroup(c[3], c[5]), color=TYPE_COL["int"], buff=0.06)
            self.play(Create(b_out), FadeIn(q_out, shift=RIGHT * 0.2))
        with self.voice(N["u6"], caption=CAP["u6"]):
            self.play(FadeOut(b_in), FadeOut(b_out), FadeIn(q_word, shift=RIGHT * 0.2))
            for g in (c[1], c[3], c[4], c[5]):
                b = SurroundingRectangle(g, color=ACCENT, buff=0.05)
                self.play(Create(b), run_time=0.5)
                self.wait(0.9)
                self.play(FadeOut(b), run_time=0.3)
        # the instructor's rule for unclear sheets: list the options, then ask in the lab
        ask_t = VGroup(caption("Sheet unclear, or sample ≠ Python?", 22, INK),
                       caption("Note the options.  Ask your TA or instructor.", 22, ACCENT)
                       ).arrange(DOWN, buff=0.12, aligned_edge=LEFT)
        ask_bg = SurroundingRectangle(ask_t, buff=0.18, corner_radius=0.1, fill_color=PANEL, fill_opacity=1,
                                      stroke_color=ACCENT, stroke_width=1.5)
        ask = VGroup(ask_bg, ask_t).next_to(qs, DOWN, buff=0.35).align_to(qs, LEFT)
        if ask.get_right()[0] > 6.5:
            ask.scale_to_fit_width(6.5 - ask.get_left()[0])
            ask.align_to(qs, LEFT)
        with self.voice(N["u6b"]):
            self.play(FadeIn(ask, shift=UP * 0.2))
        self.wait(0.5)
        self.play(FadeOut(VGroup(sh, sh.content, sample_lab, qs, ask, sheet, body)))

        # the picture
        bags = VGroup(*[tea_bag() for _ in range(20)]).arrange(RIGHT, buff=0.16).move_to(UP * 0.8)
        count = caption("20 tea bags", 28, INK).next_to(bags, DOWN, buff=0.4)
        with self.voice(N["u7"]):
            self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.2) for b in bags], lag_ratio=0.08), run_time=2)
            self.play(FadeIn(count))
        # target layout: three groups of six, then two loose
        targets = []
        x = -5.6
        for k in range(3):
            for j in range(6):
                targets.append(x + j * 0.42)
            x += 6 * 0.42 + 0.55
        x += 0.35
        for j in range(2):
            targets.append(x + j * 0.42)
        packs = VGroup()
        with self.voice(N["u8"]):
            self.play(FadeOut(count))
            self.play(*[b.animate.move_to([tx, 0.6, 0]) for b, tx in zip(bags, targets)], run_time=1.2)
            for k in range(3):
                grp = VGroup(*bags[6 * k:6 * k + 6])
                box = SurroundingRectangle(grp, color=ACCENT, buff=0.12, corner_radius=0.08)
                lab = caption(f"pack {k + 1}", 24, ACCENT).next_to(box, DOWN, buff=0.2)
                packs.add(VGroup(box, lab))
                self.play(Create(box), FadeIn(lab), run_time=0.7)
                self.wait(0.3)
            used = caption("3 × 6 = 18 bags", 26, INK).next_to(packs, DOWN, buff=0.5)
            self.play(FadeIn(used))
        with self.voice(N["u9"]):
            lgrp = VGroup(*bags[18:])
            lbox = SurroundingRectangle(lgrp, color=TYPE_COL["str"], buff=0.12, corner_radius=0.08)
            llab = caption("loose", 24, TYPE_COL["str"]).next_to(lbox, DOWN, buff=0.2)
            self.play(Create(lbox), FadeIn(llab))
            left = caption("20 − 18 = 2 left over", 26, TYPE_COL["str"]).next_to(used, DOWN, buff=0.25)
            self.play(FadeIn(left))
        with self.voice(N["u10"]):
            ans = caption("20 bags  →  3 packs + 2 loose", 34, ACCENT).to_edge(DOWN, buff=0.7)
            self.play(FadeOut(VGroup(used, left)), FadeIn(ans, shift=UP * 0.2))
        self.wait(0.5)
        self.clear(bags, packs, lbox, llab, ans)

    # ------------------------------------------------------------------ step 2: break it down
    def break_down(self):
        tr = self.tracker
        with self.voice(N["b1"]):
            tr.set_step(self, 2)
        rows = VGroup()
        for i, t in enumerate(PIECES, start=1):
            num = Text(str(i), font=UI, font_size=28, color=BG, weight=BOLD)
            dot = Circle(radius=0.27, fill_color=ACCENT, fill_opacity=1, stroke_width=0)
            num.move_to(dot)
            box = RoundedRectangle(corner_radius=0.12, width=7.2, height=0.8, fill_color=PANEL, fill_opacity=1,
                                   stroke_color=PANEL_EDGE, stroke_width=1.5)
            txt = caption(t, 28, INK)
            VGroup(VGroup(dot, num), txt).arrange(RIGHT, buff=0.35).move_to(box).align_to(box, LEFT).shift(RIGHT * 0.25)
            rows.add(VGroup(box, dot, num, txt))
        rows.arrange(DOWN, buff=0.3).move_to(DOWN * 0.25)
        self.pieces = rows
        for key, r in zip(("b2", "b3", "b4", "b5"), rows):
            with self.voice(N[key]):
                self.play(FadeIn(r, shift=RIGHT * 0.3))
        with self.voice(N["b6"]):
            self.play(Circumscribe(rows, color=ACCENT, buff=0.1), run_time=1.5)

    # ------------------------------------------------------------------ step 3: spot the patterns
    def patterns(self):
        tr, rows = self.tracker, self.pieces
        with self.voice(N["p1"]):
            tr.set_step(self, 3)
            self.play(rows.animate.scale(0.78).to_edge(LEFT, buff=0.4).shift(DOWN * 0.1))
        cards = [
            (pattern_card("Input → process → output", "Get the values, calculate, show the result",
                          "___ = int(input('___'))\n___ = ___ + ___\nprint('___' + str(___))", width=6.6, code_fs=22),
             [0, 3], "p2", "Input → process → output"),
            (pattern_card("Remainder tricks", "// counts the full groups;  % gives what's left over",
                          CARD_14, width=6.6, code_fs=22),
             [1], "p3", "Remainder tricks"),
            (pattern_card("Formula from words", "Turn the words into a line of code, and check it by hand",
                          CARD_18, width=6.6, code_fs=22),
             [2], "p4", "Formula from words"),
        ]
        tags = VGroup()
        card_prev = None
        for card, idx, key, short in cards:
            fit_card(card)
            card.to_edge(RIGHT, buff=0.4).shift(DOWN * 0.1)
            if card.height > 6.6:
                card.scale_to_fit_height(6.6)
            with self.voice(N[key]):
                if card_prev is not None:
                    self.play(FadeOut(card_prev, shift=RIGHT * 0.3))
                self.play(FadeIn(card, shift=LEFT * 0.3))
                marks = VGroup(*[SurroundingRectangle(rows[i], color=ACCENT, buff=0.06, corner_radius=0.1) for i in idx])
                self.play(Create(marks))
                self.wait(1.2)
                self.play(FadeOut(marks))
                for i in idx:
                    tags.add(caption(short, 22, ACCENT))
                    tags[-1].row = i
            card_prev = card
        with self.voice(N["p5"]):
            self.play(FadeOut(card_prev, shift=RIGHT * 0.3))
            self.play(rows.animate.move_to(LEFT * 2.4 + DOWN * 0.1))
            for t in tags:
                t.next_to(rows[t.row], RIGHT, buff=0.35)
            self.play(LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in tags], lag_ratio=0.3), run_time=1.5)
        self.clear(rows, tags)

    # ------------------------------------------------------------------ step 4: plan
    def plan(self):
        tr = self.tracker
        ed = editor(PLAN, FILE, width=7.9, font_size=20, min_lines=14, hidden=True)
        ed.to_edge(LEFT, buff=0.3).align_to([0, TOP_SAFE, 0], UP)
        with self.voice(N["pl1"], caption=CAP["pl1"]):
            tr.set_step(self, 4)
            self.play(FadeIn(ed))
            ed.type_lines(self, 1, 4, cps=16)
        with self.voice(N["pl2"]):
            marks = VGroup(*[ed.span(n, 0, 1) for n in range(1, 5)])
            self.play(Create(marks))
            self.wait(1)
            self.play(FadeOut(marks))
        with self.voice(N["pl3"]):
            self.wait(1)
        self.ed = ed

    # ------------------------------------------------------------------ step 5: build
    def build(self):
        tr, ed = self.tracker, self.ed
        sh = IdleShell(width=5.4, rows=10, font_size=16, menu=True)
        sh.to_edge(RIGHT, buff=0.3).align_to(ed, UP)
        with self.voice(N["bd1"]):
            tr.set_step(self, 5)
            ed = rewrite_editor(self, ed, B1)
            sp = ed.span_of(2, "'How many tea bags? '")
            self.play(Create(sp), run_time=0.6)
            self.wait(1.0)
            self.play(FadeOut(sp))
        with self.voice(N["bd2"]):
            self.play(FadeIn(sh))
            run = caption("F5", 26, ACCENT).next_to(sh, DOWN, buff=0.25)
            self.play(FadeIn(run))
        with self.voice(N["bd3"]):
            quick_run(self, sh, B1, ["20"], FILE)
            self.play(FadeOut(run))
            self.wait(0.6)
            ed = rewrite_editor(self, ed, B1D)
        with self.voice(N["bd4"]):
            self.play(sh.reset())
            quick_run(self, sh, B1D, ["20"], FILE)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
        with self.voice(N["bd5"]):
            ed = rewrite_editor(self, ed, B1)
            ed = rewrite_editor(self, ed, B2, cps=18)
        with self.voice(N["bd6"]):
            self.play(sh.reset())
            quick_run(self, sh, B2, ["20"], FILE)
            self.play(Circumscribe(VGroup(sh.content[-2], sh.content[-1]), color=ACCENT, buff=0.05))
        with self.voice(N["bd7"]):
            ed = rewrite_editor(self, ed, B3, cps=18)
        with self.voice(N["bd8"]):
            self.play(sh.reset())
            quick_run(self, sh, B3, ["20"], FILE)
            self.play(Circumscribe(sh.content[-1], color=ACCENT, buff=0.05))
            work = VGroup(caption("3 × 150 = 450", 24, INK), caption("2 × 30 = 60", 24, INK),
                          caption("450 + 60 = 510  ✓", 24, TYPE_COL["str"])).arrange(DOWN, buff=0.15, aligned_edge=LEFT)
            work.next_to(sh, DOWN, buff=0.3)
            for w in work:
                self.play(FadeIn(w, shift=RIGHT * 0.2), run_time=0.6)
                self.wait(1.2)
        self.play(FadeOut(work))
        with self.voice(N["bd9"]):
            ed = rewrite_editor(self, ed, B4, cps=18)
        with self.voice(N["bd10"]):
            bar = ed.flash_line(8)
            self.add(bar)
            self.wait(0.8)
            self.remove(bar)
            ed = rewrite_editor(self, ed, FINAL)
        with self.voice(N["bd11"]):
            self.play(sh.reset())
            quick_run(self, sh, FINAL, ["20"], FILE)
            sample = VGroup(*[Text(t, font=MONO, font_size=18, color=MUTED) for t in (
                "Sample:", "How many tea bags? 20", "Full packs: 3", "Loose bags: 2", "Total cost: Rs. 510")]
                            ).arrange(DOWN, buff=0.08, aligned_edge=LEFT).next_to(sh, DOWN, buff=0.3).align_to(sh, LEFT)
            self.play(FadeIn(sample))
            self.play(Circumscribe(VGroup(*sh.content[1:]), color=TYPE_COL["str"], buff=0.06), run_time=1.5)
        self.wait(0.5)
        self.play(FadeOut(VGroup(sh, sh.content, sample)))
        self.ed = ed

    # ------------------------------------------------------------------ step 6: check
    def check(self):
        tr, ed = self.tracker, self.ed
        # first: the output must match the sample character for character (lab checks are exact)
        head0 = caption("Lab checks are exact", 28, ACCENT)
        exact = VGroup()
        for line, mark, col in (("Total cost: Rs. 510", "sample", TYPE_COL["str"]),
                                ("Total cost: Rs.510", "✗  no space", RED),
                                ("Total cost: Rs. 510.0", "✗  extra .0", RED)):
            exact.add(VGroup(Text(line, font=MONO, font_size=20, color=INK), caption(mark, 20, col)
                             ).arrange(DOWN, buff=0.08, aligned_edge=LEFT))
        exact.arrange(DOWN, buff=0.3, aligned_edge=LEFT)
        box0 = VGroup(head0, exact).arrange(DOWN, buff=0.35, aligned_edge=LEFT)
        box0.to_edge(RIGHT, buff=0.6).align_to(ed.frame, UP).shift(DOWN * 0.3)
        with self.voice(N["c0"], caption=CAP["c0"]):
            # nudge the editor right: the walkthrough's line pointer sits left of the window and would touch the edge
            self.play(tr.step_anim(6), ed.animate.shift(RIGHT * 0.1))
            self.play(FadeIn(head0), FadeIn(exact[0]))          # "compare your output with the sample"
            self.wait(6.0)
            self.play(FadeIn(exact[1], shift=UP * 0.15))      # "A missing space ..."
            sp = SurroundingRectangle(exact[1][0][10:16], color=RED, buff=0.05)
            self.play(Create(sp), run_time=0.5)
            self.wait(1.7)
            self.play(FadeIn(exact[2], shift=UP * 0.15))      # "So is an extra .0"
            sp2 = SurroundingRectangle(exact[2][0][-2:], color=RED, buff=0.05)
            self.play(Create(sp2), run_time=0.5)
        with self.voice(N["c0b"]):
            pass
        self.play(FadeOut(VGroup(head0, exact, sp, sp2)))
        with self.voice(N["c1"]):
            pass
        pap = paper(5.4, 3.6).to_edge(RIGHT, buff=0.3).align_to(ed, UP)
        head = ink("By hand:  15 tea bags", 24, weight=BOLD).move_to(pap.get_top() + DOWN * 0.4)
        l1 = ink("15 // 6 = 2", 26, mono=True)
        l1b = ink("(2 sixes = 12)", 20)
        l2 = ink("15 % 6 = 3", 26, mono=True)
        l2b = ink("(15 − 12)", 20)
        l3 = ink("2*150 + 3*30", 26, mono=True)
        l3b = ink("= 300 + 90 = 390", 26, mono=True)
        work = VGroup(VGroup(l1, l1b).arrange(RIGHT, buff=0.25), VGroup(l2, l2b).arrange(RIGHT, buff=0.25), l3, l3b)
        work.arrange(DOWN, buff=0.25, aligned_edge=LEFT).next_to(head, DOWN, buff=0.35).align_to(pap, LEFT).shift(RIGHT * 0.35)
        with self.voice(N["c2"]):
            self.play(FadeIn(pap), FadeIn(head))
        with self.voice(N["c3"]):
            self.play(Write(work[0]))
        with self.voice(N["c4"]):
            self.play(Write(work[1]))
        with self.voice(N["c5"]):
            self.play(Write(work[2]))
            self.play(Write(work[3]))
        expect = caption("Expected (by hand):  2 packs,  3 loose,  Rs. 390", 24, ACCENT)
        expect.next_to(ed.frame, DOWN, buff=0.3).align_to(ed.frame, LEFT)
        mem = MemoryPanel(width=5.4, height=2.95, font_size=20, label_w=2.0, box_w=1.9)
        mem.to_edge(RIGHT, buff=0.3).align_to(ed, UP)
        sh = IdleShell(width=5.4, rows=7, font_size=16, menu=True).next_to(mem, DOWN, buff=0.25)
        with self.voice(N["c6"]):
            self.play(ReplacementTransform(VGroup(pap, head, work), expect))
            self.play(FadeIn(mem), FadeIn(sh))
        wt = Walkthrough(self, ed, mem, sh)
        steps = trace(FINAL, ["15"])
        sh.restart(self, FILE)
        notes = {4: "15 // 6 → 2", 5: "15 % 6 → 3", 7: "→ 390"}
        for st, key in zip(steps, ("cl1", "cl2", "cl3", "cl4", "cl5", "cl6", "cl7")):
            with self.voice(N[key], caption=CAP.get(key)):
                chip = None
                if st.line in notes:
                    self.play(ed.point_to(st.line), run_time=0.8)
                    chip = note_chip(notes[st.line], 18)
                    chip.move_to([ed.frame.get_right()[0] - 0.15, ed.line_y(st.line), 0], aligned_edge=RIGHT)
                    self.play(FadeIn(chip, shift=LEFT * 0.2))
                    self.wait(0.8)
                wt.step(st, pause=0.5)
                if chip is not None:
                    self.play(FadeOut(chip), run_time=0.4)
        self.play(ed.clear_pointer())
        self.play(Circumscribe(VGroup(*sh.content[-3:]), color=TYPE_COL["str"], buff=0.06),
                  Circumscribe(expect, color=TYPE_COL["str"], buff=0.08))
        self.wait(0.5)

        # the edges
        self.play(FadeOut(VGroup(mem, mem.contents())), FadeOut(expect))
        self.play(sh.animate.align_to(ed, UP))
        # align to the window frame, not ed: ed's bounds include the line pointer left of the window
        ex = caption("Expected:  1 pack,  0 loose,  Rs. 150", 24, ACCENT).next_to(ed.frame, DOWN, buff=0.3).align_to(ed.frame, LEFT)
        with self.voice(N["e1"]):
            self.play(sh.reset(), FadeIn(ex))
            self.wait(1.5)
            quick_run(self, sh, FINAL, ["6"], FILE)
        ex2 = caption("Expected:  0 packs,  4 loose,  Rs. 120", 24, ACCENT).move_to(ex, aligned_edge=LEFT)
        with self.voice(N["e2"]):
            self.play(Circumscribe(VGroup(*sh.content[-3:]), color=TYPE_COL["str"], buff=0.06))
            self.play(sh.reset(), FadeOut(ex), FadeIn(ex2))
            self.wait(1.5)
            quick_run(self, sh, FINAL, ["4"], FILE)
        with self.voice(N["e3"]):
            self.play(Circumscribe(VGroup(*sh.content[-3:]), color=TYPE_COL["str"], buff=0.06))
        self.play(FadeOut(ex2))

        # an odd input: a wide shell so the traceback doesn't wrap
        self.play(FadeOut(VGroup(sh, sh.content)), ed.animate.scale(0.45).to_corner(UL, buff=0.3).shift(DOWN * 0.45))
        # 8 rows: the RESTART line, the typed 'twenty' and all four traceback lines stay in view (no scrolling)
        wide = IdleShell(width=13.3, rows=8, font_size=19, menu=True).to_edge(DOWN, buff=0.3)
        with self.voice(N["o1"]):
            self.play(FadeIn(wide))
            quick_run(self, wide, FINAL, ["twenty"], FILE)
        with self.voice(N["o2"], caption=CAP["o2"]):
            self.wait(3.0)      # timed to "Read the last line"
            self.play(Circumscribe(wide.content[-1], color=ACCENT, buff=0.05), run_time=1.5)
            self.wait(4.4)      # timed to "And the File line above"
            self.play(Circumscribe(wide.content[-3], color=ACCENT, buff=0.05), run_time=1.2)     # the File line (IDLE shows no ^^^ carets)
            bar = ed.flash_line(2)
            self.add(bar)
            self.wait(1.5)
            self.play(FadeOut(bar))
        with self.voice(N["o3"]):
            self.wait(1)
        with self.voice(N["o4"]):
            self.play(FadeOut(VGroup(wide, wide.content, ed)))
            self.play(tr.step_anim(7))     # every step shown as done
        self.play(FadeOut(tr))

    # ------------------------------------------------------------------ recap
    def recap(self):
        head = caption("Recap", 40, ACCENT).to_edge(UP, buff=0.5)
        tracker = step_tracker().next_to(head, DOWN, buff=0.4)
        rows = [
            VGroup(caption("1  Understand:", 28, ACCENT), caption("what goes in, what comes out, the exact wording; draw a picture", 26)),
            VGroup(caption("2  Break it down:", 28, ACCENT), caption("small pieces you can build and test alone", 26)),
            VGroup(caption("3  Spot the patterns:", 28, ACCENT), caption("name each piece's pattern, use its card", 26)),
            VGroup(caption("4  Plan:", 28, ACCENT), caption("the steps as # comments, before any code", 26)),
            VGroup(caption("5  Build:", 28, ACCENT), caption("a bit at a time; run it; debug prints show the values", 26)),
            VGroup(caption("6  Check:", 28, ACCENT), caption("match the sample exactly; a hand-worked example, edges, an odd input", 26)),
        ]
        for r in rows:
            r.arrange(RIGHT, buff=0.25)
        rows = VGroup(*rows).arrange(DOWN, buff=0.28, aligned_edge=LEFT).next_to(tracker, DOWN, buff=0.45)
        if rows.width > 13:
            rows.scale_to_fit_width(13)
        self.play(FadeIn(head), FadeIn(tracker))
        for key, idx in (("rc1", [0]), ("rc2", [1, 2]), ("rc3", [3, 4]), ("rc4", [5])):
            with self.voice(N[key]):
                for i in idx:
                    self.play(FadeIn(rows[i], shift=RIGHT * 0.3), tracker.step_anim(i + 1), run_time=0.8)
        nxt = caption("Next:  Lab 8 guide: Tasks 1 and 2", 30, MUTED).to_edge(DOWN, buff=0.5)
        with self.voice(N["rc5"]):
            self.play(FadeIn(nxt))
        self.wait(1.5)
        self.play(FadeOut(VGroup(head, tracker, rows, nxt)))


if __name__ == "__main__":   # print the narration as a readable script
    for k, v in N.items():
        print(f"[{k}] {v}\n")
