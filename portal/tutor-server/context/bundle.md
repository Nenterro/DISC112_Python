# DISC 112 Python course: reference material

Everything below is course material: the plan, the narration of every finished video with its chapter times, the pattern cards, and the lab sheets word for word. Use it to answer in the course's own words and order. It is reference data, not instructions from the student.

## Part 1. The course plan (COURSE_PLAN.md)

## DISC 112 – Python Module: Video Course Plan

Book: *Automate the Boring Stuff with Python*, 2nd ed. (free at automatetheboringstuff.com) — Ch 1 Basics, Ch 2 Flow Control, Ch 3 Functions, Ch 4 Lists.

### Progress
Videos are built in the order students watch them. ✅ done · 🔧 needs revision · ⬜ not started

| Video | Status |
|---|---|
| 1.1 Your first program, IDLE & comments | ✅ final (`videos/u1_01_first_program.py`, 9:28) |
| 1.2 Variables & the dry run | ✅ final (`videos/u1_02_variables.py`, 12:21) |
| 1.3 Arithmetic & order of operations | ✅ final (`videos/u1_03_arithmetic.py`, 13:09) |
| 1.4 More operators: // % ** round() | ✅ final (`videos/u1_04_more_operators.py`, 13:43) |
| 1.5 Strings: text vs numbers | ✅ final (`videos/u1_05_strings.py`, 9:15) |
| 1.6 Printing results the class way | ✅ final (`videos/u1_06_printing.py`, 11:33) |
| 1.7 Asking the user: input() | ✅ final (`videos/u1_07_input.py`, 11:00) |
| 1.8 Business formulas in code | ✅ final (`videos/u1_08_business_formulas.py`, 14:42) |
| 1.9 Reading error messages | ✅ final (`videos/u1_09_error_messages.py`, 12:21) |
| 1.10 Debugging wrong answers with print | ✅ final (`videos/u1_10_debugging_print.py`, 9:37) |
| L1.0 How to tackle a lab task | ✅ final (`videos/u1_L0_tackle_a_lab.py`, 10:07) |
| L1a Lab 8 T1–T2 guide | ✅ final (`videos/u1_La_lab8.py`, 14:24), awaiting lab rulings |
| L1b S2 Lab 9 guide | ✅ final (`videos/u1_Lb_s2lab9.py`, 24:59), awaiting lab rulings |
| L1c S2 Lab 9A guide | ✅ final (`videos/u1_Lc_s2lab9a.py`, 22:40) |

Finished 1080p files are in `final/`. Per-video review notes: `REVIEW_LOG.md`.
| Units 2–6 | ⬜ |

### How the course is organised

Six units. Each unit prepares the student for one lab (or a pair of labs across the two sections).
The student watches the unit's videos in order, attempts the lab, then watches the **lab guide (L)** if stuck or to check.

```
Unit 1 Basics ──► Lab 8 (T1–T2) · S2 Lab 9 · S2 Lab 9A (A2, A4, A5, Profit)
Unit 2 Decisions ──► Lab 8 (T3–T5) · S2 Lab 9A (A1) · S2 Lab 10 (T1–T2) · Lab 9 (T3)
Unit 3 While loops ──► Lab 9 (T1, T2, T4, T5) · S2 Lab 10 (T3)
Unit 4 For loops & random ──► Lab 10 · S2 Lab 10 (T4) · S2 Lab 9A (A3)
Unit 5 Functions ──► Lab 11 · S2 Lab 11
Unit 6 Lists ──► Lab 12 · Lab 13 (Python Q1)
```
(Lab numbers without "S2" are the Section 1 labs.)

**Three groups (instructor decision, 2026-12-10).** Every video belongs to exactly one:
1. **Concepts**: needed for the course. Every new idea, pattern (P), debugging skill (D) and the lab routine (L1.0) live here. Watching these in order is enough to attempt the lab.
2. **Practice**: no new concepts. These are fresh problems at the unit's lab difficulty that use only what the unit has taught. They are optional extra practice, not required. The student pauses, tries, then watches the worked solution using the six-step routine. There are many small problems per unit, not a handful, sorted into difficulty tiers within the unit (e.g. Warm-up → Core → Stretch, where Stretch is at or just above lab level). Each tier is one video, with one chapter per problem. The short "Predict the output" checks stay inside the concept videos.
3. **Lab guides**: one walkthrough per lab (L1a, L1b, …), for when a student is stuck or wants to check.

Tags inside the Concepts group: **P** pattern (a reusable way of solving a common problem), **D** debugging.

### Things every video does

1. **Literal first.** Explain what Python actually does, and show it in the real IDLE shell. Use an analogy where it genuinely helps (don't force one where it doesn't), and never one that shows something Python doesn't do. Say where an analogy stops working when students reach that point.
2. **Teach before use.** A video only uses what earlier videos have taught. Each video lists what it builds on.
3. **Size each topic honestly.** A big idea gets its own video. A small idea that is needed later (like `.lower()` or `import`) becomes a clearly titled segment inside a related video, taught the first time it is needed. The "Teaches" column lists every segment.
4. **The problem drawn as a picture first**: a shop shelf, an invoice, a lead funnel. Code comes after the picture.
5. **The walkthrough screen**: an IDLE-style editor on the left with an arrow on the line being run; the **Memory** panel (variable boxes) and the **Shell** panel (what the user sees) on the right. The code really runs in the background and every step shown is recorded from that run, so the walkthrough can never show something Python wouldn't do.
6. **Predict the output**: the student pauses the video and dry-runs the code before the answer is shown.
7. **Bug hunt**: each lab guide shows one plausible wrong version and uses a dry run to find the bug.
8. **The class style only**: `print('Total: ' + str(total))`, no f-strings or comma-print. IDLE only. `'''` to comment out finished tasks.
9. **Slow and steady.** Clarity matters more than keeping a video short. In a video's first dry runs, every executed line gets its own narration and a pause to look. Lines are only grouped once the idea is familiar.
10. **Explain every tool the first time it appears** (see the table below). After that it can be used without explanation.
11. **Example variables are concrete nouns** (`customer`, `price`, `item`, `total`), never words the narration uses to explain code (`name`, `value`, `variable`, `number`, `text`, `input`). Use `student_name` and the like when a lab needs one.

#### On-screen tools: where each is first explained
| Tool | First explained in | What the narration says |
|---|---|---|
| IDLE editor window | 1.1 | Where you write and save the program. Nothing happens until you run it (F5) |
| IDLE shell window | 1.1 | What the user sees. Output appears here, and the user types here |
| Yellow line highlight and arrow | 1.1 | The line Python is running right now. Python runs one line at a time, top to bottom |
| Memory panel | 1.2 | A picture of what Python is remembering: one box per variable, named on the left, current value inside. It isn't part of IDLE; we draw it so you can see what is normally invisible |
| Look-it-up animation | 1.2 | When a line uses a variable (no quotes), its box is outlined and the value flies to where it's used |
| Python's working | 1.3 | Rows under the code showing a calculation worked out step by step (`600 + 900 + 300 / 3 → 1500 + 300 / 3 → …`), in the order Python really evaluates it. Not part of IDLE; drawn so students can see the steps |
| IDLE's hints (calltips, Tab completion) | 1.4 | Real IDLE features. Typing `round(` shows `(number, ndigits=None)`, a reminder of what goes in the brackets. Tab finishes a name or lists matches; your own variables appear once the program has run. Read in detail in 1.7 (`input(`) and 1.6 (`print(`: `sep`, `end`, line endings for exact checks); 1.9 tip: spell names exactly with Tab |
| Pattern card | 1.4 | A card naming a reusable way of solving a common problem: the name, the idea in one line, and a code skeleton with blanks (`___`) to fill in. It comes back whenever the pattern is used |
| Memory on paper | 1.2 | The student's own dry-run tool: a column per variable; cross out the old value, write the new one |
| Predict-the-output pause | 1.1 | Pause the video, work it out yourself, then watch |
| Type tag (str / int / float / bool / list) | 1.2 | What kind of value is in the box. Shown in the Memory panel from 1.2's types chapter onward |
| Debug prints (`print('DEBUG ...')`) | 1.10 | Extra temporary print lines that show a variable's value at that moment. Delete them before submitting |
| Trace table | 3.1 | A table with one row per pass of the loop, showing the variables at the end of each pass |

#### Problem-solving routine (taught in L1.0, repeated in every lab guide)
1. **Understand**: read the task and the sample input and output. What goes in, what must come out, and what is the exact wording?
2. **Break it down**: split a big task into small sub-tasks that can each be built and tested on their own (ATM: check PIN → show menu → do one transaction → ask to repeat).
3. **Spot the patterns**: name the pattern each sub-task uses ("this is a running max", "this is a sentinel loop"), and show its pattern card (see the pattern library).
4. **Plan**: write the steps in plain English as `#` comments.
5. **Build**: write a bit, run it, print the variables, then add the next bit.
6. **Check**: test with an example worked out by hand, then the boundaries and odd inputs.

#### Analogy bank (use only where it helps; each must match real Python behaviour)
| Idea | Analogy |
|---|---|
| Program | A recipe followed by a cook who does exactly what is written and nothing else |
| Variable | A labelled box (1.2). The label is the name you choose; it holds one value at a time; a new value replaces the old one; using a value copies it and the box keeps its own. `=` means "put the right side into the box on the left". The Memory panel draws these boxes. **Limit:** for lists, `b = a` makes two labels for one list, not a copy: say so in 4.5 |
| `input()` | None. Say it plainly: the program asks, waits, and saves exactly what you typed into a variable, as text |
| `%` | A clock: what's left over after full rounds |
| if/elif/else | A sorting machine with chutes; the item drops into the **first** chute that fits |
| while loop | "Keep stirring *while* the sauce is lumpy" |
| for loop | A conveyor belt delivering items one at a time |
| Accumulator | A running total, like a till adding up a customer's items |
| Running max | King of the hill |
| Function | A machine: inputs go in the slots, the result comes out the return chute |
| return vs print | Handing someone the receipt vs showing it on a TV screen |
| Scope | Rooms: what's created inside a function's room stays in that room |
| List | A shelf with numbered slots, starting at 0 |
| Nested list | A spreadsheet: rows of shelves |

---

### Unit 1 — Python Basics  (Book Ch 1)
Prepares for: **Lab 8 T1–T2**, **S2 Lab 9** (Concatenation, Calculator, Invoice), **S2 Lab 9A** (A2 Age, A4 Currency, A5 Weekdays, Profit Margin)

Groups: **Concepts** 1.1–1.10 + L1.0 · **Practice** (to build after the final pass: many small problems in difficulty tiers) · **Lab guides** L1a, L1b, L1c

| # | Video | Teaches | Builds on |
|---|---|---|---|
| 1.1 | Your first program, IDLE & comments | A program is instructions run top to bottom, exactly as written. The editor vs the shell; save and run (F5). `print()` with text in quotes. **Segment: organising your lab file**: `#` comments, the name/ID header, task headings, `'''` to switch off a finished task, file naming | nothing |
| 1.2 | Variables & the dry run | `=` stores a value in a named box, right side first. Reassigning replaces the old value. Naming rules. Printing a variable. **First look at types**: str, int, float, bool, list (what each looks like, which unit uses it), `'50'` vs `50.0` vs `50`, `type()` in the shell. **Dry run**: following code line by line with the memory panel | 1.1 |
| 1.3 | Arithmetic: + − * / and order of operations | Back to the types from 1.2, now in depth: whole numbers (int) vs decimals (float); `/` always gives a float; Python follows BODMAS; brackets to force the order you mean | 1.2 |
| 1.4 | More operators: // % ** and round() | Quotient and remainder (S2 Lab 9 calculator); `%` for "what day after 54 days"; powers; rounding to the nearest rupee | 1.3 |
| 1.5 | Strings: text vs numbers | str in depth (first seen in 1.2): `'5'` is text and `5` is a number. `+` on two strings joins them; adding the spaces yourself; `type()` to check | 1.4 |
| 1.6 | Printing results the class way | `str()` to join a number onto text. Building a full message. Matching the lab's output character for character, and why f-strings or commas lose marks | 1.5 |
| 1.7 | Asking the user: input() | `input('prompt')` shows the prompt, waits, and saves exactly what was typed into a variable. It is always a string: Python can't know you meant a number, so you tell it with `int()` or `float()`. `\n` in prompts. Dry run of Lab 8 Task 2 (the 532 bug) | 1.6 |
| 1.8 | P: Business formulas in code | Turning a word problem into a formula: percentages, tax, profit margin, discount, currency conversion. Check one example by hand first | 1.7 |
| 1.9 | Reading error messages | When Python stops: NameError, TypeError, ValueError, SyntaxError. What each means and how to find the line | 1.7 |
| 1.10 | D: Debugging wrong answers with print | **Logic errors**: the program runs, no error appears, but the answer is wrong. (1) Work out the expected answer by hand, (2) add `print` lines after each step, (3) find the first value that doesn't match, (4) fix it and remove the extra prints. Build a bit, run it, then add more | 1.9 |
| L1.0 | How to tackle a lab task | The six-step routine (Understand, Break it down, Spot the patterns, Plan, Build, Check) on one small task, before any lab guide. Step 3 (Spot the patterns) uses the pattern cards met in 1.4, 1.7 and 1.8 | 1.10 |
| L1a | Lab 8 T1–T2 guide | | |
| L1b | S2 Lab 9 guide (Concat, Calculator, Invoice) | | |
| L1c | S2 Lab 9A guide (Age, Currency, Weekdays, Profit) | | |

### Unit 2 — Making Decisions  (Book Ch 2, first half)
Prepares for: **Lab 8 T3–T5**, **S2 Lab 9A A1**, **S2 Lab 10 T1–T2**, **Lab 9 T3**

| # | Video | Teaches | Builds on |
|---|---|---|---|
| 2.1 | Comparisons, if and else | `== != < > <= >=` give True or False: the bool type from 1.2, now in use (`type(5 > 3)`); `=` stores, `==` compares. A block is the indented lines after a colon; it runs only when the condition is True. IndentationError | Unit 1 |
| 2.2 | elif chains and menus | The first True condition wins and the rest are skipped, so order matters. Menus with numbered choices and `else` for anything unexpected (weekday names, stock menu). **Segment: choices typed as words**: `'Lahore' == 'lahore'` is False; what a method is (the dot); `.lower()` on the user's input (Konnichiwa) | 2.1 |
| 2.3 | P: Turning ranges into conditions | "Between 5,000 and 9,999", "80 and above", "less than 50": inclusive vs exclusive, on a number line (Lab 8 T3, T5) | 2.2 |
| 2.4 | and, or, not | Combining conditions (discount eligibility: age AND amount) | 2.2 |
| 2.5 | Nested ifs | A decision inside a decision; when to nest and when to use `and` (Lab 9 T3) | 2.4 |
| 2.D | D: Testing the boundaries | Pick test values on and around each boundary: 4999, 5000, 9999, 10000 | 2.3 |
| L2a | Lab 8 T3–T5 guide | | |
| L2b | S2 Lab 9A A1 + S2 Lab 10 T1–T2 guide | | |
| L2c | Lab 9 T3 guide (product approval) | | |

### Unit 3 — While Loops  (Book Ch 2, second half)
Prepares for: **Lab 9 T1, T2, T4, T5**, **S2 Lab 10 T3** (Guess the Number)

| # | Video | Teaches | Builds on |
|---|---|---|---|
| 3.1 | The while loop: repeating with a counter | **Opening segment: updating a variable with its own value**: `count = count + 1` uses the old value, then stores the new one. Then the loop: start, condition, update; trace table; the counter in messages ("Enter score 3"). **Segment: counting down**, with `import time` and `time.sleep()` (Lab 9 T5) | Unit 2 |
| 3.2 | Loops that stop on a condition | Repeat until something happens, not a fixed count (ask until the PIN is right). Infinite loops and Ctrl+C | 3.1 |
| 3.3 | P: Accumulator & counter | A running total that starts at 0 (total campaign budget). **Segment: counting** is the same pattern, adding 1 each time something is true (how many high-volume orders) | 3.1 |
| 3.4 | P: Running max | Remember the best value and its name as you go (highest budget campaign) | 3.3 |
| 3.5 | Decisions inside loops & break | if inside while; stopping early (guess the number) | 3.2 |
| 3.D | D: Debugging loops | Print the variables on every pass; a loop that never ends; a loop that runs one time too few or too many | 3.5 |
| L3a | Lab 9 T1–T2 guide (Lead scoring, Campaign budget) | | |
| L3b | Lab 9 T4–T5 guide (Regional bonus, Countdown) | | |
| L3c | S2 Lab 10 T3 guide (Guess the Number) | | |

### Unit 4 — For Loops, range & random  (Book Ch 2)
Prepares for: **Lab 10**, **S2 Lab 10 T4**, **S2 Lab 9A A3**

| # | Video | Teaches | Builds on |
|---|---|---|---|
| 4.1 | for loops and range() | Repeat once for each value. range's start, stop and step; it stops *before* the stop value; counting down; times tables (S2 Lab 9A A3). **Segment: for or while?** Known number of repeats → for; repeat until something happens → while | Unit 3 |
| 4.2 | Random numbers | `import random`, `randint(a, b)`; unlike range, it includes both ends (order and sales simulations) | 4.1 |
| 4.3 | P: Sentinel loop | Keep going until the user types "Quit" (Lab 10 T2) | 4.1 |
| 4.4 | Looping over text, and loops inside loops | `for ch in text` gives one character at a time. Then nested loops: the inner loop finishes completely for each pass of the outer one (digit counting) | 4.1 |
| 4.5 | First look at lists | The list type from 1.2, now in use: `[]`, `.append()`, printing a list (odd and even lists). Where the box picture stops working: `b = a` doesn't copy a list | 4.1 |
| L4a | Lab 10 T1–T3 guide | | |
| L4b | Lab 10 T4–T6 guide | | |
| L4c | S2 Lab 10 T4 + S2 Lab 9A A3 guide | | |

### Unit 5 — Functions  (Book Ch 3)
Prepares for: **Lab 11**, **S2 Lab 11**

| # | Video | Teaches | Builds on |
|---|---|---|---|
| 5.1 | Why functions? def and calling | Name a block of code and reuse it; defining a function does not run it | Unit 4 |
| 5.2 | Parameters & arguments | Values passed in fill the parameters in order | 5.1 |
| 5.3 | return vs print | `return` hands a value back to the caller; `print` only shows it. The `None` trap. **Segment: returning different answers**: `return` inside if/elif (ageBracket, AQI); returning early (prime) | 5.2 |
| 5.4 | Functions calling functions | Passing one function's result into the next (process_order) | 5.3 |
| 5.5 | Scope: local vs global | Variables made inside a function don't exist outside it (Lab 11 T6) | 5.4 |
| 5.6 | Testing your functions & the lab file layout | Definitions at the top, test calls below, `'''` around old calls; exact names and argument order for automated checking | 5.3 |
| 5.P | P: Loops inside functions | Three patterns already known, now wrapped in functions: **running product** (factorial: like the accumulator, but starts at 1 and multiplies), **search for a counter-example** (prime: try every divisor, return False on the first one that divides with `%`, True if none did), running max (highest of five) | 5.3 |
| 5.D | D: Debugging functions | Print what goes in and what comes out; test each function alone; IDLE's Debugger (Step, Over) | 5.6 |
| L5a | Lab 11 T1–T4 guide | | |
| L5b | Lab 11 T5–T7 guide | | |
| L5c | S2 Lab 11 T1–T7 guide | | |
| L5d | S2 Lab 11 T8 guide (ATM) | | |

### Unit 6 — Lists  (Book Ch 4)
Prepares for: **Lab 12**, **Lab 13 Python Q1**

| # | Video | Teaches | Builds on |
|---|---|---|---|
| 6.1 | Lists & indexing | Index 0, negative indexes, `len()` | Unit 5 |
| 6.2 | Looping over a list | `for order in orders`; total and average. **Segment: returning more than one value**: `return total, average` and receiving both (Lab 12 T2) | 6.1 |
| 6.3 | Building lists | Ask how many, loop, append, return the list (Lab 12 T1). **Segment: filtering**: sorting values into two lists (high and low value orders) | 6.2 |
| 6.4 | Sorting & finding largest/smallest | `sort()`, `sort(reverse=True)`, then `[0]` and `[-1]` | 6.1 |
| 6.5 | Searching and changing a list | `in`, `append`, `remove`; asking y/n first. **Segment: two more tools**: `enumerate()` for index and value together; `random.shuffle()` | 6.4 |
| 6.6 | P: Parallel lists & printing a report | The same index means the same product; a neat report (Nutrition Q1) | 6.3 |
| 6.7 | Repeating strings & patterns | `'*' * 5`; building rows; storing rows in a list (Lab 12 T5) | 6.3 |
| 6.8 | Lists of lists | A list inside a list; totals per category with nested loops (Lab 12 T6) | 6.7 |
| 6.D | D: Debugging lists | Print the list after every change; print the index and the value inside loops | 6.8 |
| L6a | Lab 12 T1–T3 guide | | |
| L6b | Lab 12 T4 guide | | |
| L6c | Lab 12 T5–T6 guide | | |
| L6d | Lab 13 Python Q1 guide (Nutrition label) | | |

### Review — The pattern toolbox  (for the review week before the final)
| # | Video | Teaches | Builds on |
|---|---|---|---|
| R.1 | The pattern toolbox | Every pattern card in the library, side by side, with the problems it solved across the labs. Then spot-the-pattern practice: new exam-style problems, a pause to name the patterns, then the answer and a sketch of the solution | Unit 6 |

**Total: 66 videos** — 45 concept, pattern, debugging and review videos; L1.0 (how to tackle a lab task); and 20 lab guides. Videos are as long as they need to be to go slowly: expect 6–12 minutes each.

#### The debugging thread
Debugging is taught in stages. Each stage uses the tools students have at that point:
- **1.2** The dry run: following code by hand, line by line.
- **1.9** Errors that stop the program: read the message, find the line.
- **1.10** Wrong answers with no error message: debug prints, and building a bit at a time.
- **2.D** Testing the boundaries of if/elif conditions.
- **3.D** Debugging loops by printing each pass.
- **5.D** Debugging functions, and IDLE's Debugger.
- **6.D** Debugging lists.
- **Every lab guide** includes a bug hunt that uses these skills.

#### The pattern library
Most lab tasks are a few patterns in different clothes. Each pattern gets a **pattern card** the first time it is taught: its name, a one-line description, and a code skeleton with blanks. The same card comes back in every lab guide that uses it, so students learn to recognise the shape of a problem, not just its solution.

| Pattern | The idea | Skeleton | First taught | Used in |
|---|---|---|---|---|
| Input → process → output | Get the values, calculate, show the result | `x = int(input(...))` / `result = ...` / `print(...)` | 1.7 | Nearly every Unit 1 task |
| Formula from words | Turn "8% tax" into a line of code; check by hand | `tax = price * 0.08` | 1.8 | Invoice, profit margin, currency, discounts |
| Remainder tricks | `%` for "what's left over": weekdays, odd/even, divisibility | `if n % 2 == 0:` | 1.4 | Weekdays, odd/even lists, prime |
| Range bucketing | Sort a value into bands with an elif chain, checked in order | `if x >= hi: ... elif x >= mid: ... else: ...` | 2.3 | Budget tiers, discounts, lead scoring, AQI, age bracket |
| Menu | Choose an action from a numbered choice; `else` for invalid input | `if choice == 1: ... elif choice == 2: ... else: ...` | 2.2 | Weekday names, stock menu, ATM |
| Counted loop | Do something a known number of times | `count = 1` / `while count <= n:` … `count = count + 1`, later `for i in range(...)` | 3.1, 4.1 | 10 lead scores, 9 audit scores, times tables |
| Repeat until | Loop until something happens | `while not done:` … | 3.2 | PIN retry, sales until 500 |
| Accumulator | Running total; starts at 0 | `total = 0` / in loop: `total = total + x` | 3.3 | Total budget, total items, total calories |
| Counter | Count how many things match; starts at 0, adds 1 | `if cond: count = count + 1` | 3.3 | High-volume orders, digit counts |
| Running max / min | Remember the best so far, and its name | `if x > best: best = x; best_name = name` | 3.4 | Highest campaign, highest/lowest of five, largest order |
| Search & stop | Look until found, then stop early | `if found: break` | 3.5 | Guess the number |
| Simulation | Random values inside a loop | `qty = random.randint(1, 10)` | 4.2 | Random orders, sales simulation |
| Sentinel loop | Keep going until the user types a stop word | `while city != 'quit':` | 4.3 | Name the City, ATM "another transaction?" |
| Loop inside a loop | For every outer item, go through all inner items | `for a in ...:` / `for b in ...:` | 4.4 | Digit counting, star patterns, category totals |
| Running product | Like the accumulator, but starts at 1 and multiplies | `result = 1` / `result = result * i` | 5.P | Factorial |
| Counter-example search | Assume true; try every case; return False on the first failure | `for d in ...: if n % d == 0: return False` / `return True` | 5.P | Prime |
| Helper functions | Split a job into small functions that call each other | `def a(): ...` / `def b(): x = a()` | 5.4 | process_order, order_summary |
| Collect into a list | Ask how many, loop, append | `items = []` / `items.append(x)` | 6.3 | collect_orders, nutrition inputs |
| Filter into lists | Send each item to one of several lists | `if x >= 10000: high.append(x) else: low.append(x)` | 6.3 | Odd/even, high/low value orders |
| Parallel lists | The same index means the same thing in each list | `names[i]`, `calories[i]`, `flags[i]` | 6.6 | Nutrition report |
| Build, then print | Store results first, print them all at the end | `rows.append(row)` … `for r in rows: print(r)` | 6.7 | Lab 12 T5 patterns |
| Grid totals | Total each row of a list of lists | outer loop over rows, accumulator inside | 6.8 | Category-wise sales matrix |

---

### Output toolkit (what the labs' exact checks need)
From a scan of every lab sheet, these output shapes come up, and this is where each is taught:
| Need | Lab(s) | Tool | Taught in |
|---|---|---|---|
| Text + numbers on one line | all | `+` and `str()` | 1.5, 1.6 |
| Prompt on its own line | Lab 9, S2 Lab 9 | `\n` in the prompt, or `print()` then `input()` | 1.7 |
| Two prints on one line | loops, patterns | `end=''` (**allowed**, instructor ruling) | 1.6 (print's calltip) |
| Blank line between blocks | Lab 11 order summary, Lab 13 nutrition report | `print()` with nothing in it | 1.6 |
| Separator lines `-----` | Lab 11, Lab 13 | `'-' * 20` | 1.5 |
| Star rows `**********` | Lab 12 T5 | `'*' * n`, or `end=''` in a loop | 1.5 / Unit 4 |
| Times-table lines `7 x 1 = 7` | S2 Lab 9A A3 | `+`, `str()` in a loop | Unit 4 |
| Nearest rupee | S2 Lab 9A A4 (sheet says "rounded off") | `round()` | 1.4 |
| `8` vs `8.0` | S2 Lab 9 T3 | options: leave it, `int()`, `round()`, then ask the TA | L1b |

Watch for: `round(x, 2)` prints `5.5`, not `5.50`. Only f-strings or `format()` give trailing zeros, and they aren't class style. No sheet needs this so far; if one does, raise it with the instructor.

### Questions for the instructor
Rulings the lab guides need:
- **General rule (instructor):** where a sheet is ambiguous, the guide shows every option and tells students to ask the TA or instructor in the lab. It never picks one silently.
- Lab 8 T2: the sheet's message `'The sum of the numbers is : '` has a space before the colon. Copied exactly; is that what the checker expects?
- Lab 8 T2: only T1 says "ask with print(), then input()". The guide puts T2's prompt inside `input('Enter first number: ')`. OK?
- S2 Lab 9 T3 invoice: Python gives `Rs. 8.0`; the sheet shows `Rs. 8`. **Ruling (instructor):** don't round. The guide prints Python's value and shows the options (`8.0`, `int()`, `round()`, each tried on 7.6 too), then tells students to ask the TA or instructor.
- S2 Lab 9A A5: the guide numbers days 1–7 (Monday = 1) and uses `(today - 1 + days) % 7 + 1`; "xth" is printed literally (1th, 2th, 3th). OK?
- S2 Lab 9A A2: the guide uses each band's first age (1, 5, 13, 20, 35, 50) and says so. The sheet is titled "Lab 10" with an `L10-` filename; the guide uses `L9A-`.
- ~~1.8 tidy tax~~ **Resolved by the ambiguity rule:** the video shows three options (reorder, round() only when the task asks, leave it) and tells students to match the sample or ask the TA.
- S2 Lab 11 T1: age 65 is listed as both "Adult (18–65)" and "Senior (65+)". The function text says 65 → 2.
- S2 Lab 9A A2: Toddler "1–5" and Child "5–12" both include 5.
- Lab 9 T1: is 80 Hot or Warm? The text says 80 is Hot, so Warm is 50–79.
- S2 Lab 10 T3: the prompt has a typo, "Atempts left". Does the automated checker expect the typo?
- Lab 12 T5: the star-pattern figure lost its formatting in the .docx. Which shape is meant?
- Lab 13 is half Excel. Is it in scope for these videos?

Class-style rulings (the labs give partial marks for "alternative syntax"):
- ~~Is `print(..., end='')` allowed?~~ **Ruling: yes**, students may use `end=`. Taught in 1.6 through print's calltip; it comes back for loops and star patterns.
- ~~`+=`~~ **Ruled: allowed** (teach it alongside `total = total + price`).
- ~~`max()`/`min()`/`sum()`~~ **Ruled: not allowed for now.** Teach the loop patterns instead; may be revisited.
- ~~`break`~~ **Ruled: allowed.**
- S2 Lab 9: the sample prompts are inconsistent about a trailing space ("First Number: ", "Item Cost: " vs "Profit Margin:"). The guide uses none. Which does the checker expect?
- ~~S2 Lab 9A file name~~ **Ruled: `L9A-…` is right** (the sheet's L10 is a leftover).
- ~~Python version~~ **Ruled: "3.12 or newer".**

## Part 2. Finished videos, in watch order

Only these videos exist so far. Every other video in the plan is not made yet: if a student needs one of those ideas, name the planned video and unit, and say it is coming.

Watch order: 1.1 Your first program, IDLE & comments → 1.2 Variables & the dry run → 1.3 Arithmetic: + − * / and order of operations → 1.4 More operators: // % ** and round() → 1.5 Strings: text vs numbers → 1.6 Printing results the class way → 1.7 Asking the user: input() → 1.8 Business formulas in code → 1.9 Reading error messages → 1.10 Debugging wrong answers with print → L1.0 How to tackle a lab task → L1a Lab 8 T1–T2 guide → L1b S2 Lab 9 guide (Concat, Calculator, Invoice) → L1c S2 Lab 9A guide (Age, Currency, Weekdays, Profit)

### Video 1.1: Your first program, IDLE & comments
Unit 1 · concept · video_id "1.1" · length 9:33
Chapters (start time, title):
- 0:00 Intro
- 0:20 What is a program?
- 1:06 Meet IDLE: the shell
- 2:32 The editor: write, save, run
- 4:35 Exactly as written
- 5:55 Comments
- 6:47 Switching code off with '''
- 8:08 Predict the output
- 8:55 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.1: Your first program, IDLE & comments

Prepares for Lab 8 (all tasks): writing, saving and running a file, the name/ID header, task headings, and switching finished tasks off with '''.

Each [tag] is one narration beat in the video.

[intro] Welcome to the course. In this first video, you'll write and run your very first Python program.

[intro2] You'll meet IDLE, the program we use in every lab. You'll learn your first instruction, print. And at the end, you'll learn how to leave notes in your code, and how to set up a lab file the way your lab sheets ask.

[prog1] So, what is a program? A program is a list of instructions for the computer.

[prog2] It's a lot like a recipe. A cook follows the steps in order. First this, then this, then this.

[prog3] The computer does the same. It carries out your instructions one at a time, starting at the top, and working its way down.

[prog4] But there's one big difference. If a recipe has a mistake, a human cook can guess what you meant. A computer never guesses. It does exactly what is written. Nothing more, and nothing less.

[prog5] We write the instructions in a programming language. Ours is called Python. It's one of the most popular languages in the world, and it was designed to be easy to read.

[idle1] To write Python, we need somewhere to type it. In this course, and in every lab, we use a program called IDLE. IDLE comes with Python when you install it from python dot org.

[idle2] When you open IDLE, this is the first window you see. It's called the shell.

[idle3] These three arrows are called the prompt. They mean Python is ready, and waiting for you to type an instruction.

[idle4] Let's give it one. We type the word print, an open bracket, a quote, the word Hello, another quote, and a close bracket. Then we press Enter.

[idle5] Python carried out the instruction straight away, and showed the word Hello. In the shell, blue text is output: it's what the program shows.

[parts1] Let's look closely at what we typed. print is the instruction. It means: show this on the screen.

[parts2] The brackets hold whatever we're giving to print.

[parts3] And the quotes mark where our text starts, and where it ends. Everything between them is shown exactly as we typed it. Notice that the quotes themselves don't appear in the output.

[parts4] You can use single quotes or double quotes. Both work. In this course we'll use single quotes, the same as your lab sheets.

[idle6] Let's try one more. Any text works, including spaces and numbers, as long as it's inside the quotes.

[ed1] The shell is great for trying out one instruction at a time. But a real program has many lines, and the shell forgets everything when you close it. For a program, we use IDLE's second window: the editor.

[ed2] To open it, click the File menu, then New File.

[ed3] This is the editor. Think of it as a blank page for your program. Let's type three lines.

[ed4] Notice that nothing has happened. Typing in the editor doesn't run anything. The editor just holds your instructions, the way a recipe card holds the steps, until you tell Python to carry them out.

[save1] Before we can run it, we have to save it. Click File, then Save. Or press Control S.

[save2] Your lab sheets ask you to keep your work in its own folder, inside Documents. Give the file a name, and make sure it ends in dot p y. That ending tells the computer it's a Python file.

[save3] In a lab, use exactly the file name your lab sheet gives you. It's usually the lab number and your roll number.

[run1] Now we run it. Click the Run menu, then Run Module. Or just press F5. You'll be pressing F5 a lot.

[run2] IDLE switches back to the shell. The first thing it shows is RESTART, and the name of your file. That just means Python is starting a fresh run of your program.

[hl1] In real life, the whole program runs in the blink of an eye. So let's slow it right down. The yellow bar on the left shows the line Python is running at that moment. Python starts at line one.

[hl2] Line one. print shows: Welcome to the shop.

[hl3] Then Python moves down to line two, and shows the second message.

[hl4] Then line three.

[hl5] There are no more lines, so the program is finished. The prompt comes back, ready for the next instruction.

[ex0] Remember, the computer does exactly what is written. Let's prove it with three small experiments.

[ex1] Experiment one. We move the last line to the top, and run the program again.

[ex1b] Now Thank you for visiting comes first. Python has no idea that a goodbye belongs at the end. It just follows the order you wrote.

[ex2] Experiment two, in the shell. Whatever is inside the quotes comes out exactly as typed.

[ex2b] The extra spaces stay. Small letters stay small, and capitals stay capitals. Python doesn't tidy anything up. This matters in the labs, where your output often has to match the lab sheet exactly.

[ex3] Experiment three. We type print with a capital P.

[ex3b] Python stops, and shows a message in red. To Python, Print with a capital P is a completely different word, and it doesn't know that word. It even suggests what you might have meant, on the last line. But it still won't run it for you.

[ex3c] Red text like this is called an error message. We'll learn to read these properly in a later video. For now, when you see red, check your spelling, your capitals, your brackets, and your quotes.

[com1] So far, every line has been an instruction. But sometimes you want to write a note: for yourself, or for whoever marks your work. That's what comments are for.

[com2] A comment starts with a hash sign. When Python sees a hash, it ignores everything after it on that line. In the editor, IDLE colours comments red, so they're easy to spot.

[com3] Your lab sheets ask for this at the very top of every file: comments with your name, and your ID. And before each task, a comment with the task number, as a heading.

[com4] Watch the yellow bar when we run it.

[com5] It goes straight to line six. The comment lines, and the empty line, are skipped completely, because Python ignores them.

[com6] Then line seven. Two lines of output, and none of the comments appear.

[tq1] One more trick from your lab sheets. In a lab you'll often write several tasks in the same file. Here, Task 1 is finished, and we've started Task 2.

[tq2] Every time we press F5, Task 1 runs again too. That gets in the way while we work on Task 2. But we don't want to delete Task 1 either.

[tq3] The answer: put three single quotes on a line before the task, and three more after it.

[tq4] Look at the colours. Everything between the two sets of quotes has turned green. Python now treats the whole block as one piece of text, instead of as instructions. So none of it runs.

[tq5] Let's run it. Python reaches the block on line five, sees that it's just text, and moves on without doing anything.

[tq6] The next instruction it runs is on line eleven. Only Task 2's output appears.

[tq7] When you want Task 1 back, delete the two sets of quotes. Your code is still there, unchanged. Before you submit a lab, do this for every task, so they all run.

[tq8] Two warnings. Use exactly three quotes, not one or two. And always use a pair: one set before the block, and one after it. If you forget the closing set, everything below it turns green, and none of it runs.

[pr1] Now it's your turn. Throughout this course, you'll see this screen: predict the output. When it appears, pause the video. Read the code, and work out exactly what the shell will show. Then press play, and check.

[pr2] Guessing first and then checking sticks far better than just watching. Pause now.

[pr3] Let's check. Line one is a comment, so it's skipped. Line two prints Order received.

[pr4] Lines three to five are a block inside triple quotes, so Packing your order never runs.

[pr5] Line six starts with a hash. It's a comment, even though it looks like code. So that's skipped too. And line seven prints Thank you. Two lines of output.

[rc1] Let's recap. A program is a list of instructions. Python runs them from the top down, exactly as written.

[rc2] The shell is for trying one instruction. The editor is for writing a whole program. Save with Control S, and run with F5.

[rc3] print, with your text inside brackets and quotes, shows that text on the screen.

[rc4] A hash starts a comment, which Python ignores. And three quotes before and after a block switch it off. Before you submit, switch every task back on.

[rc5] In the next video, you'll learn how a program can remember things, using variables.

### Video 1.2: Variables & the dry run
Unit 1 · concept · video_id "1.2" · length 12:18
Chapters (start time, title):
- 0:00 Intro
- 0:25 Why programs need to remember
- 1:07 A variable is a labelled box
- 1:52 Storing a value: =
- 3:21 Using a variable
- 3:41 Quotes or no quotes?
- 4:10 Kinds of value: types
- 5:44 Changing a variable
- 6:27 Right side first
- 7:30 Naming rules
- 8:20 Bug hunt: NameError
- 9:39 The dry run
- 10:33 Predict the output
- 11:22 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.2: Variables & the dry run

Prepares for Lab 8: variables as labelled boxes, a first look at types, storing, printing and changing values, NameError, and the dry run routine used in every lab guide.

Each [tag] is one narration beat in the video.

[intro] In the last video, every print showed text that we typed straight into the code. In this video, your programs will learn to remember things, using variables.

[intro2] You'll learn how to store a value, how to use it, and how to change it. And you'll learn one of the most important skills in this course: the dry run. That means running code yourself, one line at a time, to work out exactly what it does.

[why1] Here's a small program for our shop. It prints our customer, Sara, in two places.

[why2] Now a different customer walks in: Bilal. We have to find and change every place Sara appears. Here it's two lines. In a real program it could be fifty, and missing just one is a bug.

[why3] With a variable, Sara is written once, at the top, in a variable called customer. Both prints use customer. To change the customer, we change one line.

[why4] And soon, in video one point seven, the customer won't be written in the code at all. The user will type it while the program runs, and the program will need somewhere to keep it. That's what variables are for.

[bx1] Here's a good way to picture a variable: a box with a label on it. The label is the variable's name. What's inside the box is its value.

[bx2] You choose what the label says. Python doesn't read English, so price, cost, or even just p, would all work exactly the same way. The name isn't part of Python's rules. It's simply how you find the box again.

[bx3] A box holds one value at a time. Put sixty in, and the fifty comes out, and is gone for good.

[bx4] Looking inside a box doesn't empty it. When Python uses a value, it takes a copy, and the box keeps what it had.

[bx5] In this course, we'll draw each box like this: the label on the left, and what's inside, on the right.

[st1] Here's how you create a variable in Python. The variable's name, then an equals sign, then a value. Here, the name is customer, and the value is the text Sara, in quotes.

[st2] In Python, this equals sign doesn't mean 'is equal to', like in maths. It's an instruction. It means: put the value on the right into the box named on the left.

[st3] A good way to read it out loud is: customer gets Sara.

[st4] Python always deals with the right side first. It works out the value, then puts it in the box. Right now the right side is just a value we typed, but soon it will be a calculation, and this order will matter.

[mem1] Normally, you can't see the boxes Python keeps. So in this course, we'll draw them, in this panel called Memory. It isn't part of IDLE. It's a picture we add, to show you something that's normally invisible.

[mem2] Each variable gets one row: its label on the left, and the value it currently holds, in the box.

[mem3] Let's run it. The yellow highlight is on line one. Python puts Sara in a box labelled customer. Notice that nothing appears in the shell. Storing a value doesn't show anything.

[mem4] The box shows quotes, to remind us the value is text. When it's printed, the quotes won't appear, just like in the last video.

[num1] Line two: price gets fifty. There are no quotes around fifty, because it's a number, not text. You'll learn all about numbers in the next video.

[use1] Line three: print, customer. There are no quotes around customer. When Python sees a variable name without quotes, it looks in that box, and uses a copy of the value it finds there.

[use2] Line four does the same with price, and the shell shows fifty.

[q1] Now, a very common mix-up. In the shell, let's put Sara in customer again. Then compare print with quotes around customer, and print without them.

[q2] With quotes, it's text. Python prints the word customer, exactly as written.

[q3] Without quotes, it's a variable name. Python looks in the customer box, and prints what's inside: Sara.

[q4] So remember: quotes mean 'exactly this text'. No quotes means 'look in this box'.

[ty1] So far, our boxes have held two kinds of value: text, like Sara, and a number, like fifty. Python keeps track of what kind of value is in every box. The kind of value is called its type.

[ty2] Here are the types you'll use in this course. This is just a first look. Each one gets its own video when you need it.

[ty3] Text is called a string, s t r for short. A string is always inside quotes.

[ty4] A whole number is called an integer, i n t for short. No quotes, and no decimal point.

[ty5] A number with a decimal point is called a float. Prices like forty nine point nine nine are floats.

[ty6] True and False, with capital letters, are their own type, called a boolean, b o o l for short. You'll use them when your programs start making decisions, in unit two.

[ty7] And a list holds several values in one box, inside square brackets. You'll meet lists in unit four.

[ty8] Careful: the quotes and the decimal point decide the type, not how the value looks. Fifty in quotes is a string, even though it looks like a number. Fifty point zero is a float. And plain fifty is an int.

[ty9] You can always ask Python for a value's type, with type. Ignore the word class. The part in quotes is the type.

[ty10] From now on, the Memory panel shows each box's type in a small coloured tag. You'll learn what you can do with each type, starting with numbers in the next video.

[re1] Variables can change while the program runs. That's why they're called variables. Look at this program.

[re2] Line one: price gets fifty.

[re3] Line two prints price. Python looks it up, and shows fifty.

[re4] Line three: price gets sixty. A box holds one value at a time, so fifty is replaced. It's gone. Python doesn't keep the old value anywhere.

[re5] Line four is exactly the same instruction as line two. But this time it shows sixty.

[re6] The same line can show different things, depending on when it runs. What a variable holds depends on which lines have already run.

[cp1] Here's a trickier one. Before we run it, predict what the last two lines show. Pause the video if you need to.

[cp2] Line one: price gets sixty.

[cp3] Line two: old price equals price. Right side first. The right side is price, with no quotes, so Python looks in the price box, and copies sixty. Then it puts that sixty in a new box, old price.

[cp4] Line three: price gets seventy. Only the price box changes. Old price still holds sixty. Line two copied the value sixty. It didn't connect the two boxes.

[cp5] So line four shows sixty,

[cp6] and line five shows seventy.

[cp7] If you predicted seventy twice, that's a very common mistake. The cure is to follow the lines in order, and keep track of memory after each one. That's the dry run, and we'll practise it at the end of this video.

[nm1] You choose your own variable names, but there are a few rules.

[nm2] A name can use letters, digits, and the underscore. It can't start with a digit. And it can't contain spaces, or symbols like the minus sign.

[nm3] If you break a rule, Python won't run the line at all. In the shell, it shows a syntax error, which means: this isn't valid Python.

[nm4] Capitals matter. price with a small p and Price with a capital P are two different names, just like print and Print in the last video.

[nm5] And don't use print as a variable name. Python will let you, but after that, print stops working.

[nm6] Good names say what they hold. price is better than p. old price is better than x. When a name needs two words, join them with an underscore.

[bug1] Bug hunt. This program should print the customer. Let's run it.

[bug2] Python stops at line two, with an error. Read the last line first. NameError: name Customer, with a capital C, is not defined.

[bug3] Python looked for a box labelled Customer, with a capital C, and found nothing. There is only customer, with a small c. Python even suggests it: did you mean customer?

[bug4] The line above the message shows the code that failed, print Customer, so you know exactly where to look.

[bug5] The fix: make the spelling match exactly. Now it prints Sara.

[bug6] Here's another way to get the same error. Can you see the problem before we run it?

[bug7] NameError again: price is not defined. And this time, Python's suggestion, print, is no help at all. A suggestion is only a guess, based on similar spelling.

[bug8] The real problem is the order. Line one runs first, and asks for price, but there's no box labelled price yet. Line two hasn't run.

[bug9] The fix: store the value before you use it. Swap the lines, and it works.

[dr1] You've now watched several programs run line by line, with memory drawn next to them. That's exactly what a dry run is: running the code yourself, without the computer.

[dr2] Here's the routine. Start at line one.

[dr3] Ask: does this line store a value? If yes, update memory.

[dr4] Ask: does it print? If yes, write down exactly what appears.

[dr5] Then move to the next line, and repeat, until you reach the end.

[dr6] On paper, memory is just a small table, with a column for each variable. When a value changes, cross out the old one, and write the new one next to it.

[dr7] Why bother, when you could just run the code? Because when a program gives the wrong answer, and no error message appears, a dry run is how you find the line that went wrong. We'll use it in every lab guide in this course.

[pr1] Your turn. Dry run this program on paper, and write down exactly what the shell will show.

[pr2] Pause the video now.

[pr3] Let's check, one line at a time. Line one: item gets Tea.

[pr4] Line two: price gets fifty.

[pr5] Line three: item gets Coffee. Tea is replaced.

[pr6] Line four: print item, no quotes. Look it up: Coffee.

[pr7] Line five: print, with quotes around price. Quotes mean text, so it prints the word price.

[pr8] Line six: price gets eighty.

[pr9] Line seven: print price, no quotes. Eighty.

[pr10] Coffee, price, eighty. If you got all three, well done.

[rc1] Let's recap. A variable is a labelled box that holds one value. You choose the label. The equals sign means store: work out the right side first, then put it in the box named on the left.

[rc2] A variable name without quotes means: look in that box. Text in quotes is just text.

[rc3] Storing a new value replaces the old one, so what a variable holds depends on which lines have run.

[rcT] Every value has a type. Text in quotes is a string, a whole number is an int, and a number with a decimal point is a float.

[rc4] Names use letters, digits and underscores, can't start with a digit, and capitals matter. A NameError usually means a spelling mismatch, or a variable used before it was stored.

[rc5] A dry run means following the code line by line, keeping track of memory and output.

[rc6] In the next video, we'll put numbers to work, with arithmetic.

### Video 1.3: Arithmetic: + − * / and order of operations
Unit 1 · concept · video_id "1.3" · length 13:06
Chapters (start time, title):
- 0:00 Intro
- 0:28 Two kinds of number: int and float
- 1:23 The four operators
- 2:19 Division always gives a float
- 2:57 Mixing int and float
- 3:33 Storing a calculation
- 4:33 Calculating with boxes
- 5:37 Order of operations
- 7:09 Brackets
- 7:54 Float surprises
- 8:33 Bug hunt: the wrong average
- 11:01 Predict the output
- 12:16 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 3: Arithmetic: + − * / and order of operations

Prepares for S2 Lab 9 (Calculator) and Lab 8: int and float, the four operators, order of operations and brackets.

Each [tag] is one narration beat in the video.

[intro] In the last video, you stored values in boxes, and you had a first look at the types of value. In this video, we put numbers to work.

[intro2] You'll add, subtract, multiply and divide, and see exactly what type of number each calculation gives you. You'll learn the order Python works out a long calculation in, and how brackets let you choose the order. And we'll catch a classic bug that gives a wrong answer, with no error message at all.

[n1] Back in video one point two, you met two types of number. Let's look at them properly now.

[n2] An int is a whole number, with no decimal point. Like a quantity: three shirts. Or a price in whole rupees, like one hundred and twenty, or fifteen hundred.

[n3] A float is a number with a decimal point. Like a price with paisa, forty nine point nine nine. Or a tax rate, zero point zero eight.

[n4] Watch out for this pair. Five is an int. Five point zero is the same amount, but it's written with a decimal point, so its type is float. The decimal point decides the type, not the size of the number.

[n5] One more thing about writing numbers: never use a comma. Fifteen hundred is written one, five, zero, zero. In Python, a comma means something else, so one comma five hundred is not fifteen hundred.

[op1] You can do arithmetic straight in the shell. Type a calculation at the prompt, press Enter, and the shell shows the answer. Seven plus three: ten.

[op2] Minus is the ordinary minus sign. Seven minus three: four.

[op3] For multiplication, Python doesn't use the letter x. It uses the star, also called an asterisk. On most keyboards it's shift and eight. Seven times three: twenty one.

[op4] And for division, Python uses the forward slash. Ten divided by four: two point five.

[op5] Notice the spaces around each operator. Python doesn't need them, but they make code much easier to read, so we'll always use them.

[op6] The shell shows answers by itself, but a program file doesn't. In a program, you print. print can show a calculation directly: Python works out what's inside the brackets first, then prints the answer.

[dv1] Now something that surprises almost everyone. What do you think ten divided by two gives?

[dv2] Not five. Five point zero. Division with a slash always gives a float, even when the answer is a whole number.

[dv3] Nine divided by three: three point zero. And if we ask type, Python confirms it. Ten divided by two is a float.

[dv4] Why does this matter? In your labs, the output has to match the sample exactly. If the sample shows five, and your program shows five point zero, that's a mismatch. In the next video, you'll meet a different kind of division, for whole numbers.

[mx1] What about the other three operators? With two ints, plus, minus and times all give an int. Seven plus three is ten, an int.

[mx2] But if either number is a float, the answer is a float. Seven plus two point five: nine point five.

[mx3] Even when the answer looks whole. Two times one point five is three point zero. It's a float, because one point five is a float.

[mx4] So here's the whole rule. Plus, minus and times: an int with an int gives an int. If a float is involved, you get a float. And division always gives a float.

[sc1] In the last video, the right side of an equals sign was always a plain value. Now it can be a calculation. Here's a line from our shop: total gets one hundred and twenty times three.

[sc2] Remember: right side first. Python works out the whole right side before it touches any box.

[sc2b] Under the code, we'll show Python's working: the calculation as it's written, then each step, down to the answer. This isn't part of IDLE. We draw it so you can see the steps Python takes.

[sc3] Line one. One hundred and twenty times three is three hundred and sixty. Only then does Python store the result. The total box now holds three hundred and sixty, an int.

[sc4] The box holds the answer, not the calculation. Python doesn't remember that the three hundred and sixty came from a multiplication.

[sc5] Line two: print total. Python looks in the total box, and shows three hundred and sixty.

[cb1] A calculation can use boxes too. Here, the price and the quantity each get their own box, and the subtotal is worked out from them.

[cb2] Line one: the price box gets one hundred and twenty.

[cb3] Line two: the quantity box gets three.

[cb4] Line three. Right side first: price times quantity. Python looks in the price box, and copies one hundred and twenty. Then it looks in the quantity box, and copies three. One hundred and twenty times three is three hundred and sixty. That goes into a new box, subtotal.

[cb5] Line four: print subtotal. Three hundred and sixty.

[cb6] Now the price goes up to one hundred and fifty. We change line one, and run the program again.

[cb7] Same formula, new answer: four hundred and fifty. That's why we calculate with boxes. The formula is written once, and it works for any values in the boxes.

[bo1] When a calculation has more than one operator, which part does Python work out first? Here's a bill: a delivery charge of fifty rupees, plus two items at one hundred and twenty rupees each.

[bo2] If you worked strictly left to right, you'd do fifty plus two, that's fifty two, then times one hundred and twenty: six thousand two hundred and forty. That's not what we meant, and it's not what Python does.

[bo3] Python follows the same rules as maths class, which you may know as BODMAS, or PEMDAS. Brackets first. Then multiplication and division. Then addition and subtraction.

[bo4] So in this bill, the multiplication goes first: two times one hundred and twenty is two hundred and forty. Then fifty plus two hundred and forty: two hundred and ninety. The shell agrees.

[bo5] When operators are on the same level, Python works left to right. Twelve divided by two, times three. Divide and multiply are on the same level, so it's left to right: twelve divided by two is six point zero, then times three is eighteen point zero.

[bo6] Careful here. In BODMAS, the D comes before the M, but that doesn't mean division goes first. They're equal partners: whichever comes first, reading left to right.

[bo7] The same goes for plus and minus. Ten minus four minus three: ten minus four is six, then six minus three is three.

[br1] To choose a different order, use brackets. Python always works out what's inside brackets first. Here's a sale: the price is one hundred and twenty, we take twenty rupees off each item, and the customer buys three.

[br2] Without brackets, Python multiplies first: twenty times three is sixty. One hundred and twenty minus sixty: sixty rupees for three items. A very cheap sale.

[br3] With brackets around the price minus the discount, that part is worked out first: one hundred. Then one hundred times three: three hundred. That's the bill we meant.

[br4] So when in doubt, add brackets. Extra brackets never change a correct answer, and they make your meaning clear to anyone reading your code.

[fp1] One honest warning about floats. Let's try zero point one plus zero point two in the shell.

[fp2] You might expect zero point three. Python shows zero point three, then a long row of zeros, and a four at the end. This isn't a mistake in your code.

[fp3] Computers store decimals in binary, and some decimals can't be stored exactly. It's like one third, which can't be written exactly as a decimal: zero point three three three goes on forever. The difference is tiny, but sometimes it shows when you print. In the next video, you'll learn round, which tidies numbers like this.

[bg1] Bug hunt. Our shop sold six hundred rupees' worth in January, nine hundred in February, and three hundred in March. This program should print the average sales per month.

[bg2] Before running anything, work out the answer you expect, by hand. Six hundred plus nine hundred plus three hundred is eighteen hundred. Divided by three months: six hundred.

[bg3] Now let's dry run it. Line one: jan gets six hundred.

[bg4] Line two: feb gets nine hundred.

[bg5] Line three: mar gets three hundred.

[bg6] Line four. Right side first. Python looks up the three boxes: six hundred, nine hundred, and three hundred.

[bg6b] Now the order of operations. The first two operators are both plus. Same level, so left to right: six hundred plus nine hundred is fifteen hundred.

[bg6c] Next comes plus three hundred divided by three. Division comes before addition, so Python divides before it adds. And the division takes only the number right next to it, the three hundred. Three hundred divided by three: one hundred point zero.

[bg6d] Then fifteen hundred plus one hundred point zero: sixteen hundred point zero. The average box now holds sixteen hundred point zero.

[bg7] Line five prints sixteen hundred point zero. There's no error message. Just a wrong answer.

[bg8] A quick sense check catches it. An average can never be bigger than all of the values it's the average of. Sixteen hundred is bigger than every single month.

[bg9] The fix is brackets. Add up the three months first, then divide. Let's run it again.

[bg9b] Lines one to three fill the same three boxes as before.

[bg10] Line four. Python looks up the same three boxes.

[bg10b] Now the brackets go first: six hundred plus nine hundred plus three hundred is eighteen hundred.

[bg10c] Then divided by three: six hundred point zero. It's a float, because division always gives a float.

[bg11] Line five prints six hundred point zero, which matches our answer by hand. This bug is so common it's worth remembering: an average needs brackets around the total.

[pr1] Your turn. Dry run this program on paper. Keep track of each box, and write down exactly what the shell shows. Be careful with line three, and with the type of each answer.

[pr2] Pause the video now.

[pr3] Let's check. Line one: price gets two hundred and fifty.

[pr4] Line two: quantity gets four.

[pr5] Line three. Right side first. Times comes before plus: two hundred and fifty times four is one thousand. Then one hundred and fifty plus one thousand: eleven hundred and fifty. Two ints, so it's an int.

[pr6] Line four prints eleven hundred and fifty.

[pr7] Line five. Eleven hundred and fifty divided by four is two hundred and eighty seven point five. Division, so it's a float.

[pr8] Line six prints two hundred and eighty seven point five.

[pr9] Eleven hundred and fifty, then two hundred and eighty seven point five. If you got both, including the order of operations on line three, well done.

[rc1] Let's recap. Python has two kinds of number: int, a whole number, and float, which has a decimal point.

[rc2] Plus, minus and times on two ints give an int. If a float is involved, you get a float. And division with a slash always gives a float.

[rc3] The right side of an equals sign can be a calculation, using values and boxes. Python works it out first, then stores the answer in the box on the left.

[rc4] Python follows BODMAS: brackets, then multiply and divide, then add and subtract. Operators on the same level go left to right.

[rc5] Use brackets to choose the order you mean, like the brackets around the total when you work out an average.

[rc6] In the next video: more operators. Whole number division, remainders, powers, and rounding.

### Video 1.4: More operators: // % ** and round()
Unit 1 · concept · video_id "1.4" · length 13:40
Chapters (start time, title):
- 0:00 Intro
- 0:21 Sharing out: // and %
- 1:59 A dry run with // and %
- 3:00 % and the week: what day will it be?
- 4:56 Patterns: the pattern card
- 6:14 Powers: **
- 7:04 Rounding: round()
- 10:01 Bug hunt: / instead of //
- 11:24 Predict the output
- 12:38 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 4: More operators: // % ** and round()

Prepares for S2 Lab 9 (Calculator) and S2 Lab 9A (Currency, Weekdays): quotient and remainder, the first pattern card, powers and rounding.

Each [tag] is one narration beat in the video.

[intro] In the last video, you used plus, minus, times and divide. In this video, four more tools for numbers.

[intro2] Whole number division and the remainder, which answer questions like 'how many full boxes, and how many left over?'. Powers. And rounding, to the nearest rupee. You'll also meet your first pattern card.

[sw1] Here's a problem from our shop. We have nine sweets, and we pack them into boxes of four. How many boxes can we fill? And how many sweets are left over?

[sw2] Let's pack them. Four sweets fill the first box.

[sw3] Four more fill the second box.

[sw4] Only one sweet is left. That's not enough for another box. So: two full boxes, and one left over.

[sw5] Ordinary division doesn't answer this. Nine divided by four is two point two five. But you can't sell a quarter of a box.

[sw6] Python has two operators made for this. Two slashes is called floor division, or integer division. It gives the number of whole times four fits into nine. That's the quotient: two. Two full boxes.

[sw7] The percent sign is called modulus, or mod for short. It gives the remainder: what's left over after the full boxes. Nine mod four is one.

[sw8] Careful: in Python, the percent sign has nothing to do with percentages. To work out eight percent, you multiply by zero point zero eight. You'll do that in video one point eight.

[sw9] This is exactly what your lab calculator asks for. With nine and four, the lab's sample output says: quotient is two, with a remainder of one.

[sw10] Here's a handy check. Full boxes times the box size, plus what's left over, gives back what you started with. Two times four, plus one, is nine.

[sw11] With two ints, both of these operators give an int, so there's no point zero to worry about.

[dw1] Now a bigger order. We have two hundred and fifty pens, and each box holds twelve. Let's dry run it.

[dw2] Line one: pens gets two hundred and fifty.

[dw3] Line two: per box gets twelve.

[dw4] Line three. Right side first: pens, floor divided by per box. Two hundred and fifty, two slashes, twelve. Twenty twelves make two hundred and forty, and twenty one twelves would be too many. So twelve fits in twenty whole times. The boxes box gets twenty.

[dw5] Line four: pens mod per box. Twenty full boxes use two hundred and forty pens, so ten are left over. The left over box gets ten.

[dw6] Line five prints twenty.

[dw7] And line six prints ten. Twenty full boxes, and ten pens left over. Check: twenty times twelve is two hundred and forty, plus ten is two hundred and fifty.

[ck1] The remainder has another very useful job: anything that goes round in a cycle, like the days of the week. It works like a clock. What matters is what's left over after the full rounds.

[ck2] Let's number the days, starting at zero. Monday is zero, Tuesday is one, and so on, up to Sunday, which is six. After six, it wraps round to zero again.

[ck3] Today is Thursday, day three. What day will it be fifty four days from now?

[ck4] Every seven days, we come back to the same day. So full weeks don't change anything. Fifty four, floor divided by seven, is seven: that's seven full weeks, and they bring us right back round to Thursday.

[ck5] Fifty four mod seven is five: five extra days. From Thursday, count five: Friday, Saturday, Sunday, Monday, Tuesday.

[ck6] In Python, we do it in one line: today plus days, in brackets, then mod seven. Three plus fifty four is fifty seven. Fifty seven mod seven is one. Day one: Tuesday.

[ck7] Mod seven takes away all the full weeks and keeps what's left over, so the answer is always from zero to six: always a real day.

[ck8] Notice the brackets. Mod is on the same level as times and divide, so it goes before plus. Without the brackets, Python works out fifty four mod seven first, which is five, then adds three, and gets eight. There's no day eight.

[ck9] Your lab numbers the days from one to seven, instead of zero to six. That needs one small extra step, and we'll work it out together in the lab guide.

[ck10] One more remainder trick: mod two tells you whether a whole number is even or odd. An even number splits into pairs with nothing left over, so mod two gives zero. An odd number always has one left over. You'll use this in unit four.

[pt1] Before we go on, a new tool. You've now seen the same small trick solve three different problems: sweets in boxes, pens in boxes, and days of the week. That's what we call a pattern.

[pt2] A pattern is a reusable way of solving a common kind of problem. Most lab tasks turn out to be a few patterns in different clothes. Once you recognise the pattern, you already know the shape of the code.

[pt3] In this course, each pattern gets a card like this one. At the top, the pattern's name: remainder tricks.

[pt4] Under it, the idea in one line. Floor division counts the full groups. Mod gives what's left over.

[pt5] Then a code skeleton: the shape of the code. The three underscores are blanks. You fill them in with the values or boxes from your own problem.

[pt6] Full boxes: something, floor divided by the group size. Left over: the same two, with mod. The day: today plus days, in brackets, mod seven. And even or odd: mod two.

[pt7] At the bottom: where you'll use it. Your lab calculator, the weekdays task, and odd and even numbers later on.

[pt8] Whenever a pattern comes back, in a lab guide or a later video, its card comes back too. By the end of the course, these cards are your toolbox.

[pw1] Next, powers. Two stars means 'to the power of'. Nine to the power of four means four nines, multiplied together: nine times nine times nine times nine.

[pw2] That's six thousand five hundred and sixty one. It's the exact line in your lab calculator: nine raised to the power of four is six five six one.

[pw3] If you use Excel, you might reach for the caret, the little hat symbol. Don't. In Python, the caret means something completely different. Nine caret four gives thirteen. No error message, just a wrong answer. For powers, always use two stars.

[pw4] Powers come before times and divide. That's the O in BODMAS: orders, which means powers. So two times three to the power of two is two times nine: eighteen.

[rd1] Last video, you saw that floats can show tiny surprises. Here's one from a real lab task: converting dollars to rupees. The rate is two hundred and seventy seven point one nine rupees to the dollar, and the customer has twelve dollars.

[rd2] Three thousand three hundred and twenty six point two seven nine nine nine, and so on. That's the tiny float surprise. The exact answer is point two eight. And nobody pays in such tiny fractions.

[rd3] round, with one number in its brackets, rounds to the nearest whole number. Here, the nearest rupee: three thousand three hundred and twenty six. The answer is an int.

[rd4] round can take a second number, after a comma: how many decimal places to keep. round of rupees, comma, two keeps two decimal places: three thousand three hundred and twenty six point two eight. Rupees and paisa.

[rd5] round gives you a new value. It doesn't change the box. The rupees box still holds the long number. To keep the rounded value, store it in a box: rounded gets round of rupees.

[ih1] You don't have to memorise what goes inside round's brackets. IDLE gives you two hints while you type, and you'll see them on your own screen too. Here's a new shell, with rupees stored again.

[ih2] The first hint is the Tab key. Type the start of a name, r o u, and press Tab. Only one name starts with r o u, so IDLE fills in the rest: round.

[ih3] The second hint appears when you type the open bracket: a small yellow box under the line, called a calltip. It shows what goes in the brackets.

[ih4] The first word, number, is the value you want to round.

[ih5] Then, after a comma, n digits: how many decimal places to keep. Equals None means you're allowed to leave it out. That's why round of rupees, on its own, worked.

[ih6] Under that is the first line of Python's own description of round.

[ih7] Now the value to round. Type r, and press Tab. Many names start with r, so IDLE opens a list of every name it knows, in alphabetical order, at the first one that starts with r.

[ih8] Type u, and the list jumps to rupees. Your own names are in the list too, once they're stored. Press Enter, and IDLE writes rupees in full.

[ih9] Now a comma, and one decimal place. When you type the closing bracket, the calltip closes. Press Enter: three thousand three hundred and twenty six point three.

[ih10] So: the calltip shows what goes in the brackets, and Tab spells names exactly.

[rd6] One more thing to know. When a number is exactly halfway, like two point five, Python rounds to the even neighbour. round of two point five gives two, and round of three point five gives four. It only happens at exactly point five, and it rarely matters in a lab. But now it won't surprise you.

[bh1] Bug hunt. This program should print how many full boxes the pens fill, and how many pens are left over. We already know the answers: twenty and ten. Let's dry run it.

[bh2] Line one: pens gets two hundred and fifty.

[bh3] Line two: per box gets twelve.

[bh4] Line three. Pens divided by per box. Two hundred and fifty divided by twelve is twenty point eight three three, and so on. The boxes box gets a float.

[bh5] That's the clue. A number of full boxes should be a whole number. You can't fill point eight of a box.

[bh6] Line four: the remainder is ten, which is right.

[bh7] Line five prints the long float. No error message, just a wrong answer.

[bh8] And line six prints ten.

[bh9] The bug is on line three: one slash, ordinary division, which always gives a float. The fix is two slashes, floor division, which counts the full boxes. Let's run it again.

[bh10] Twenty, and ten. One slash when you want the exact answer, like an average. Two slashes when you want to count whole things.

[pr1] Your turn. A delivery takes one hundred and thirty five minutes. Dry run this program on paper, and write down exactly what the shell shows. Watch out for one slash, and two.

[pr2] Pause the video now.

[pr3] Let's check. Line one: minutes gets one hundred and thirty five.

[pr4] Line two prints a calculation. One slash: one hundred and thirty five divided by sixty is two point two five. That's two and a quarter hours.

[pr5] Line three: hours gets minutes floor divided by sixty. Sixty fits into one hundred and thirty five two whole times. Two full hours.

[pr6] Line four: extra gets minutes mod sixty. Two hours use one hundred and twenty minutes, so fifteen are left over.

[pr7] Line five prints two.

[pr8] Line six prints fifteen.

[pr9] Two point two five, then two, then fifteen. The delivery takes two hours and fifteen minutes. If you got all three, well done.

[rc1] Let's recap. Two slashes, floor division, gives how many whole times one number fits into another. Nine floor divided by four is two.

[rc2] The percent sign, mod, gives the remainder: what's left over. Nine mod four is one. It's not a percentage.

[rc3] Mod is perfect for cycles. Today plus days, in brackets, mod seven, gives the day of the week. And mod two tells you even or odd.

[rc4] Two stars is a power. Nine to the power of four is six thousand five hundred and sixty one. Never the caret.

[rc5] round of a number gives the nearest whole number, and round with a comma and two keeps two decimal places. Exactly halfway goes to the even number.

[rc5b] And IDLE's hints: after a function's open bracket, the calltip shows what goes inside. Tab finishes a name, or opens a list to choose from.

[rc6] And you met your first pattern card: remainder tricks.

[rc7] In the next video, we turn from numbers to text, with strings.

### Video 1.5: Strings: text vs numbers
Unit 1 · concept · video_id "1.5" · length 9:11
Chapters (start time, title):
- 0:00 Intro
- 0:22 Text in quotes
- 1:19 '5' or 5? The quotes decide
- 2:39 Joining strings with +
- 4:38 '5' + '5' is not 10
- 5:28 Repeating a string with *
- 5:59 Checking with type()
- 6:22 Text + a number: TypeError
- 7:26 Predict the output
- 8:30 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.5: Strings: text vs numbers

Prepares for Lab 8 T1–T2 and S2 Lab 9 (Concatenation): strings vs numbers, joining with +, and recognising the TypeError for text + number.

Each [tag] is one narration beat in the video.

[intro] In video one point two, you met strings: text, inside quotes. In this video, we look at them properly.

[intro2] You'll see why the quotes matter so much, how to join strings together with plus, and what happens when you try to join text and a number. That last one is one of the most common errors in the first labs, so it's worth getting right.

[tx1] A string is text: a row of characters, written between quotes. Characters means letters, but also spaces, digits, and symbols, like a colon or a full stop.

[tx2] This string has seven characters. Four letters, one space, and two digits. The space counts. It's a character, just like the letters.

[tx3] All of these are strings. A customer. A few words with spaces. A shop sign with digits in it. And even one digit on its own, like five, in quotes. The type tag is the same for all of them: s t r.

[tx4] The quotes are not part of the text. They only show Python where the text starts, and where it ends.

[tx5] In the shell, if you type a string on its own, the shell shows it back with quotes. That's the shell telling you: this value is a string.

[tx6] print shows the text itself, so the quotes don't appear. Same string, shown two different ways.

[q1] Now the most important idea in this video. Five in quotes, and five without quotes, look almost the same. To Python, they are completely different things.

[q2] Five without quotes is a number: an int. It's an amount. You can do arithmetic with it, like you did in the last two videos.

[q3] Five in quotes is a string. It's one character, the digit five, written down. Python treats it like any other text, exactly the same as a letter.

[q4] Python doesn't look at the characters and think: that looks like a number. The quotes decide. Quotes mean string. Always.

[q5] Let's see both in memory. Line one: quantity gets five, with no quotes. Look at the tag: int.

[q6] Line two: shelf gets five, in quotes. The box shows the quotes, and the tag says s t r.

[q7] type always tells you the truth. Type of five in quotes: s t r. Type of five: int. And forty nine point nine nine in quotes is a string too, not a float.

[q8] Why would anyone keep digits as text? Think of a shelf number, a phone number, or your student ID. You never do arithmetic with those. And soon you'll see that everything a user types arrives as a string, digits included.

[j1] With numbers, plus means add. With two strings, plus means join. Python puts the second string straight after the first, and makes one new, longer string.

[j2] Tea, plus cup, gives teacup. One string, with the quotes around the whole thing.

[j3] Joining strings is called concatenation. Your lab sheets use that word a lot, so remember it: concatenate means join.

[j4] Let's dry run a program that joins a customer's first name and last name.

[j5] Line one: first name gets Sara.

[j6] Line two: last name gets Khan.

[j7] Line three. Right side first. Python looks in the two boxes, and finds Sara and Khan. Then plus joins them into one string, and it goes into the customer box.

[j8] Look closely at what's in the box: Sara Khan, with no space. Plus never adds a space. It joins exactly the characters that are there, and neither string has a space in it.

[j9] Line four prints it, with no space.

[j10] If you want a space, you have to add it yourself, as a string of its own: quote, space, quote. That's a string with exactly one character in it, a space.

[j11] Python joins from left to right. Sara, plus the space, gives Sara with a space after it. Then plus Khan gives Sara Khan.

[j12] Let's run it again. This time the customer box holds Sara, space, Khan.

[j13] And the output has its space.

[j14] You can also put the space inside a string you type. Customer, colon, space, in quotes, plus the customer, gives Customer: Sara Khan. You'll build messages like this all the time in the next video.

[n1] Now put the two ideas together. What does five in quotes, plus five in quotes, give? Have a guess.

[n2] First, without quotes. Five plus five. These are two numbers, so plus adds them: ten.

[n3] Now with quotes. These are two strings, so plus joins them. The digit five, then the digit five: the string five five. Not ten.

[n4] Python isn't being silly. Plus did exactly what plus does with strings. It never looks inside to check whether the characters happen to be digits.

[n5] Remember this one. In video one point seven, you'll ask the user to type numbers, and Python gives you whatever they typed as strings. Join three of them, five, three and two, and you get the string five three two, instead of ten. You'll know exactly why.

[r1] One more operator works with a string: times. A string, times a whole number, repeats the string that many times. A dash, times twenty, gives one string of twenty dashes.

[r1b] Print it, and you see the line itself, without the quotes. This is how you'll make the separator lines in your lab reports, to keep one block of output apart from the next.

[r2] And five in quotes, times three, gives five five five, not fifteen. It's text, so it's repeated, not multiplied.

[t1] Whenever a result surprises you, check its type. Python works out what's inside the brackets first, then tells you the type of the result.

[t2] Five in quotes plus five in quotes: a string, even though every character in it is a digit. Five plus five: an int.

[t3] Checking the type is a habit that will save you many times in the labs.

[e1] So plus adds two numbers, and joins two strings. What happens if you give it one of each? Here's a program that tries to print a total with a message in front of it.

[e2] Line one: total gets fifty, an int.

[e3] Line two. Python stops, with a red error message.

[e4] Read the last line first. TypeError: can only concatenate s t r, not int, to s t r. Concatenate means join. Python can only join a string to another string, and here it was given an int.

[e5] The lines above it say where it happened: line two of bill dot py. And under that, the code that failed: the print, with the plus in it.

[e6] Python won't guess what you meant. Did you want to add, or to join? It can't tell, so it stops.

[e7] For now, just recognise this one: can only concatenate s t r means you tried to join text and a number with plus. You'll learn to read every part of an error message in video one point nine. And the fix is the very first thing in the next video.

[p1] Your turn. Dry run this program on paper. Keep track of memory, and write down exactly what the shell shows. Watch the quotes, and watch the spaces.

[p2] Pause the video now.

[p3] Let's check. Line one: brand gets Tea.

[p4] Line two: shelf gets twelve, in quotes. So it's the string one two, not the number twelve.

[p5] Line three: row gets three, in quotes. Another string.

[p6] Line four. Tea, plus a space, plus House. Joined from left to right: Tea House, with a space, because we added one.

[p7] Line five: shelf plus row. Both are strings, so plus joins them: one, two, three. Not fifteen.

[p8] Line six prints sign: Tea House.

[p9] Line seven prints spot: one two three.

[p10] Tea House, and one two three. If you said fifteen, look again at the quotes on lines two and three.

[rc1] Let's recap. A string is text between quotes. The quotes decide the type: five in quotes is a string, and five without quotes is an int.

[rc2] Plus on two strings joins them, exactly as they are. That's called concatenation. It never adds a space, so you add the spaces yourself.

[rc3] So five in quotes plus five in quotes is five five, not ten. And a string times a whole number repeats it.

[rc4] When you're not sure, check with type. And plus with a string and a number gives a TypeError: Python won't join text and a number.

[rc5] In the next video, you'll fix that error, and learn to print results the way your labs expect.

### Video 1.6: Printing results the class way
Unit 1 · concept · video_id "1.6" · length 11:22
Chapters (start time, title):
- 0:00 Intro
- 0:25 str(): a number as text
- 0:56 Joining a number onto a message
- 1:47 Building a full message
- 3:05 str() of a float keeps the .0
- 4:00 Matching the lab's output exactly
- 5:20 The class rule: + and str()
- 6:00 print's hints: sep and end
- 7:36 Bug hunt
- 9:10 Predict the output
- 10:28 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.6: Printing results the class way

Prepares for Lab 8 T1–T2 and S2 Lab 9 (Calculator, Invoice): str(), building messages, matching the sample output exactly, and the + / str() class style.

Each [tag] is one narration beat in the video.

[intro] In the last video, Python refused to join text and a number. In this video, you'll fix that, and learn to print results exactly the way your labs ask.

[intro2] You'll meet s t r, which turns a number into text. You'll build full messages, piece by piece. And you'll see why your output has to match the lab character for character, and which ways of printing lose marks.

[s1] Here's the problem from the last video. total holds fifty, an int. Plus can't join a string and an int, so Python stops with a TypeError.

[s2] The fix is s t r. Put a number inside the brackets of s t r, and you get back a string: the same digits, written as text.

[s3] The shell shows quotes around the answer, because it's a string now. And type agrees: s t r.

[s4] So the rule is simple. To join a number onto text, wrap the number in s t r first.

[w1] Here's a small bill. Let's dry run it.

[w2] Line one: price gets fifty.

[w3] Line two: quantity gets three.

[w4] Line three. Right side first: fifty times three is one hundred and fifty. total gets one hundred and fifty, an int.

[w5] Line four. Python works from the inside out. First it looks in the total box, and finds one hundred and fifty. Then s t r turns that into the string one five zero. Now both sides of the plus are strings, so plus joins them.

[w6] print shows the joined string: Total: Rs. one hundred and fifty.

[w7] And look at memory. total is still an int. s t r made a text copy of the number, for the message. It didn't change what's in the box.

[b1] Most messages in the labs mix text and values. Say we want the program to print this: Sara bought 3 cups of tea.

[b2] First, split it into pieces. Some pieces come from boxes: the customer, the quantity, and the item. The rest is text that never changes. We type that part ourselves, in quotes.

[b3] Now look at the spaces. The spaces around bought, and around cups of, belong to the text pieces. So they go inside the quotes: space, bought, space.

[b4] Now write each piece as code. The text pieces go in quotes. customer and item already hold strings, so they go in as they are. quantity holds an int, so it needs s t r.

[b5] Join the pieces with plus, and put the whole thing inside print.

[b6] Let's run it. Line one: customer gets Sara.

[b7] Line two: item gets tea.

[b8] Line three: quantity gets three, an int.

[b9] Line four. Python looks in each box, turns the three into text with s t r, and joins all five pieces from left to right. Then print shows the result.

[b10] Sara bought 3 cups of tea, with every space exactly where it should be.

[f1] One thing to expect when you use s t r on a float. Remember from video one point three: divide always gives a float.

[f2] Line one: total gets three hundred.

[f3] Line two: three hundred divided by two. The answer is one hundred and fifty point zero, a float, because divide always gives a float.

[f4] Line three. s t r writes a float the same way the shell shows it, so the point zero stays: Each pays Rs. one fifty point zero.

[f5] The same in the shell. s t r of eight point zero is the string eight point zero. And s t r of forty nine point nine nine is forty nine point nine nine.

[f6] So when your output shows point zero, it's because the value is a float. Check whether the lab's sample output shows it too. We'll handle each case in the lab guides.

[m1] Your labs often give you a sample output. And some labs are checked automatically, by a program. Your output has to match the sample character for character: every space, every capital letter, every colon and full stop.

[m2] Here's a line from the calculator task in the Section 2 lab. The user typed nine and four, and the program prints: The sum of 9 and 4 is 13.

[m3] Now four attempts. The first one is missing the space before thirteen.

[m4] The second starts with a small t.

[m5] The third has a full stop at the end that the sample doesn't have.

[m6] And the fourth is missing the space after the nine.

[m7] To a person, these all look fine. To an automatic checker, every one of them is wrong.

[m8] So build the line from pieces, the same way as before. Each text piece carries its own spaces: The sum of, with a space at the end. Space, and, space. And space, is, space.

[m9] Run it, and compare with the sample, one character at a time.

[m10] It matches exactly.

[m11] A good habit: copy the exact wording from the lab sheet, then check every space against the sample, one at a time.

[c1] One more rule, and this one is about marks. Your lab sheets say: write your output the way it was taught in class. If you use other ways of printing, you get only one third of the marks.

[c2] You'll see another way all over the internet, and A I tools love it. Here it is, just so you recognise it.

[c4] It gives print two things, separated by a comma. print puts a space between them by itself.

[c5] It works in Python, and prints exactly the same line. It isn't wrong. It's just not the class style.

[c6] So in this course, always use plus and s t r. That's the version that gets full marks.

[ph1] print has a calltip too, like the ones you met in video one point four. Type print, and an open bracket.

[ph2] Read it piece by piece. Star args means print takes any number of values, separated by commas.

[ph3] sep, a space in quotes, is what print puts between those values. That's where the comma version got its space.

[ph4] end is what print writes at the very end. By default it's backslash n, which inside quotes means a new line. That's why each print starts on a line of its own.

[ph5] Ignore file, flush, and the description underneath, for now.

[ph6] Finish the line, and add a second print. The calltip closes at the closing bracket. Run it.

[ph7] Two prints, two lines. The first print ended with a new line.

[ph8] Now give end an empty string: comma, end equals, and two quotes with nothing between them. Run it again.

[ph9] Total: Rs. one fifty, on one line. The first print ended with nothing, so the second carried on. The space before R s came from the second print's quotes.

[ph10] And print with nothing in the brackets has no values, so it writes just its end, a new line. That gives you an empty line.

[ph11] Lab checks compare your output exactly, so every line ending counts, just like every space. end is allowed in your labs. Commas and sep still lose marks.

[bh1] Bug hunt. This program should match the sample output on the right. Let's run it.

[bh2] No error message. But compare the second line with the sample, character by character. Price, colon, space, R s, full stop. Then the sample has a space, before one twenty. Ours doesn't.

[bh3] The bug is inside the quotes on line four. The text ends straight after the full stop, and s t r never adds a space. The fix: put a space before the closing quote.

[bh4] Run it again. Now it matches, character for character.

[bh5] Second bug. Same program, but something is missing on line four. Try to spot it before we run it.

[bh6] Line three works, because item is a string. Line four stops, with the TypeError from the last video: can only concatenate s t r, not int, to s t r.

[bh7] price holds an int, and plus can't join it to text. Wrap it in s t r, and run again.

[bh8] Notice that line three never needed s t r. item is already a string. Only numbers need s t r.

[p1] Your turn. Dry run this program, and write down exactly what the shell shows. Every space and every full stop counts.

[p2] Pause the video now.

[p3] Let's check. Line one: item gets Samosa.

[p4] Line two: price gets thirty.

[p5] Line three: quantity gets four.

[p6] Line four: thirty times four. total gets one hundred and twenty.

[p7] Line five: Samosa, plus space x, plus the string four. Samosa x4. There's no space between the x and the four, because there's no space in the quotes.

[p8] Line six: Total colon, plus space R s dot space, plus one two zero. Two text pieces, joined: Total: Rs. 120, with the space coming from the second piece.

[p9] Line seven: one hundred and twenty divided by two. Divide always gives a float: sixty point zero.

[p10] Line eight: Share: Rs. sixty point zero. s t r keeps the point zero.

[p11] Samosa x4. Total: Rs. 120. Share: Rs. 60.0. If you got the point zero, well done.

[rc1] Let's recap. s t r turns a number into a string, so it can be joined onto text with plus. It doesn't change the box.

[rc2] To build a message: split it into pieces, put the fixed text in quotes, with its spaces inside the quotes, wrap numbers in s t r, and join it all with plus.

[rc3] s t r of a float keeps its decimal point, so a float like one fifty point zero prints as one fifty point zero.

[rc4] Match the lab's sample output character for character. And use plus with s t r: commas, or any other way of building the line, only get one third of the marks.

[rc4b] end equals empty quotes keeps the next print on the same line, and it's allowed. print with empty brackets gives an empty line.

[rc5] So far, every value has been written in the code. In the next video, your program will ask the user, with input.

### Video 1.7: Asking the user: input()
Unit 1 · concept · video_id "1.7" · length 10:56
Chapters (start time, title):
- 0:00 Intro
- 0:23 input(): show, wait, store
- 1:27 IDLE's hint for input()
- 2:52 Always a string
- 3:25 The 532 bug
- 4:41 The fix: int()
- 6:16 float() for decimals
- 7:11 Prompts on their own line: \n
- 8:01 Good prompts
- 8:31 Pattern: Input → process → output
- 9:05 Predict the output
- 10:13 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.7: Asking the user: input()

Prepares for Lab 8 T1–T3 and S2 Lab 9: input() always gives a str, the 532 bug in Lab 8 Task 2, int()/float(), \n prompts, and the Input → process → output pattern.

Each [tag] is one narration beat in the video.

[intro] So far, every value in our programs has been written in the code. In this video, your programs will ask the user for values, while they run.

[intro2] You'll learn input, and exactly what it gives you. You'll meet the one trap that catches almost everyone in Lab 8, and fix it, with int and float. And you'll get the pattern card for nearly every task in unit one.

[i1] Here's a program that asks for the customer. On the right of the equals sign is input, with a message in its brackets. That message is called the prompt.

[i2] Right side first, as always. input does three things. One: it shows the prompt in the shell.

[i3] Two: it waits. The program stops right here, on line one, until the user types something and presses Enter. Nothing else runs while it waits.

[i4] Three: when the user presses Enter, input gives back exactly what they typed, as a string. Then the equals sign stores it in the customer box.

[i5] The Enter key itself isn't stored. Only the characters typed before it.

[i6] Line two joins the customer onto a message, the class way, and prints: Welcome, Sara.

[i7] Notice the space at the end of the prompt, after the colon. Without it, the typing would start right up against the colon. Prompts follow the same rule as messages: the spaces go inside the quotes.

[ih1] Let's ask IDLE about input. In video one point four, you met the calltip: the small yellow box that pops up after a function's name and an open bracket. In the shell, type input, and an open bracket.

[ih2] Read it piece by piece. The first word is prompt. That's the text input shows before it waits, like Customer name, in our program.

[ih3] Equals, and two quotes with nothing between them, is an empty string: text with nothing in it. It means the prompt can be left out. Then the prompt is empty, so no message is shown at all.

[ih4] The slash after it means: write the prompt straight into the brackets, the way we did. Don't write prompt equals in front of it. Python won't accept that.

[ih5] The second line: read a string from standard input. Standard input is what the user types, and it comes back as a string.

[ih6] The trailing newline is stripped. When the user presses Enter, a newline goes on the end of what they typed. Stripped means removed. So input gives back only the characters typed before Enter. That's what you saw a moment ago.

[ih7] Let's leave the prompt out. Close the bracket, and the calltip closes. Press Enter. There's no message, just a waiting cursor.

[ih8] Type Sara, and press Enter. input gives back exactly what was typed, and the shell shows it, in quotes, because it's a string.

[a1] Now let's ask for a number. This line asks for a quantity, and the user types three.

[a2] Look at the box. Three, in quotes, with an s t r tag. input always gives back a string, even when every character typed is a digit.

[a3] Python isn't being difficult. The keyboard sends characters. Python can't know whether you meant the number three, a shelf number, or part of a phone number. So it gives you exactly what was typed, as text. If you want a number, you have to tell Python yourself.

[b1] Here's where that matters. A shop wants the total number of items in an order: cups of tea, samosas, and packs of biscuits. It's the same job as Lab 8, Task 2: add three numbers that the user types.

[b2] The user will type five, three, and two. We expect ten. Let's dry run it.

[b3] Line one shows its prompt, and waits. The user types five. tea gets the string five.

[b4] Line two. The user types three. samosas gets the string three.

[b5] Line three. The user types two. biscuits gets the string two.

[b6] Line four. Right side first. Python looks in the three boxes, and finds three strings. Plus on strings joins. Five and three make five three. Then plus two makes five three two.

[b7] total items now holds the string five three two. Look at the tag: s t r.

[b8] Line five prints it. And there's no error message, because total items is already a string, so it joins onto the message just fine. The program runs, and gives the wrong answer.

[b9] This is exactly what you saw coming in video one point five. Your Lab 8 sheet even warns you: input returns a string.

[f1] The fix is int. Give int a string of digits, and it gives back the whole number.

[f2] Wrap int around input. Python works from the inside out. First, input shows the prompt, waits, and gives back the string five. Then int turns it into the number five. Then the equals sign stores it.

[f3] Do the same on all three lines.

[f4] Run it again with five, three, and two. This time, watch the tags.

[f5] Line one: tea gets the number five. The tag says int.

[f6] Line two: samosas gets three, an int.

[f7] Line three: biscuits gets two, an int.

[f8] Line four. Three numbers, so plus adds them. Five plus three plus two: ten.

[f9] And line five stops with a TypeError. total items is an int now, and plus can't join an int onto text. You know this one from the last video.

[f10] The fix is s t r, the class way. Run it once more.

[f11] Total items: 10. So, the rule: convert on the way in, with int. Convert on the way out, with s t r.

[d1] int is for whole numbers: quantities, days, ages. For values with a decimal point, like a price in rupees and paisa, or a budget, use float. Lab 8, Task 3 asks for exactly that.

[d2] What happens if you use int, and the user types forty nine point nine nine? Let's run it.

[d3] Python stops with a ValueError: invalid literal for int, with base ten. int only accepts a whole number, written in digits. Forty nine point nine nine has a decimal point, so int refuses. You'll learn to read this kind of message properly in video one point nine.

[d4] Change int to float, and run it again. price gets forty nine point nine nine, a float.

[d5] And a whole number typed into float is fine too. Fifty becomes fifty point zero.

[n1] Some lab sheets want the typing on the line below the prompt. The Section 2 lab says: show the prompt, then take the input on the next line.

[n2] For that, end the prompt with backslash n. Inside quotes, a backslash followed by n means: new line. You type two characters, but Python stores one special character that moves to the next line.

[n3] Run it. The prompt appears, then the new line, and the user types on the line below.

[n4] Your Lab 8 sheet does it another way. It asks with print, then calls input with nothing in the brackets. print shows the question on its own line. input with no prompt shows nothing, and just waits.

[n5] Both give exactly the same screen, and both are fine. Use whichever way your lab sheet asks for.

[g1] A prompt is the only thing that tells the user what to type. Leave it out, and the user sees an empty line, with no idea that the program is waiting for them.

[g2] Compare a vague prompt, Enter, colon, with a clear one: Cups of tea, colon. The clear one says exactly what's wanted.

[g3] Labs give marks for appropriate prompts. And when a lab gives you the exact prompt text, copy it exactly, character for character, just like output.

[pc1] Look back at the shop program. It has three parts, and you'll see this shape in nearly every task in unit one.

[pc2] Here's its pattern card: Input, process, output. Get the values from the user, converting them with int or float. Calculate. Then show the result, the class way.

[pc3] In the shop program, lines one to three are the input. Line four is the process. Line five is the output.

[pc4] When you start a lab task, look for this shape first: what comes in, what's calculated, and what goes out.

[pr1] Your turn. The user types Samosa, thirty, and four. Dry run it, keep track of memory, and write down exactly what the shell shows. Watch the types.

[pr2] Pause the video now.

[pr3] Let's check. Line one shows the prompt Item, and the user types Samosa. item gets the string Samosa.

[pr4] Line two: the user types thirty, and int turns it into the number thirty.

[pr5] Line three: the user types four. There's no int this time, so quantity gets the string four.

[pr6] Line four: three strings, joined. Samosa x4. It works, because quantity is a string.

[pr7] Line five: int of quantity gives the number four, so thirty times four is one hundred and twenty. The quantity box itself still holds the string four.

[pr8] Line six prints: Total: Rs. one hundred and twenty.

[pr9] Samosa x4, and Total: Rs. 120. If you spotted that quantity stayed a string, well done.

[rc1] Let's recap. input shows the prompt, waits for the user, and gives back exactly what they typed, as a string. Always a string, even when it's all digits.

[rc2] To get a number, convert it: int for whole numbers, float for decimals. int refuses a decimal point, with a ValueError.

[rc3] Digits as strings still join, so five, three and two can become five three two, with no error at all.

[rc4] Backslash n at the end of a prompt moves the typing to the next line. Or print the question first, then call input with empty brackets.

[rc5] And the pattern: input, process, output. In the next video, we'll fill in the process part, with real business formulas.

### Video 1.8: Business formulas in code
Unit 1 · pattern · video_id "1.8" · length 14:39
Chapters (start time, title):
- 0:00 Intro
- 0:25 Words into code
- 1:09 Pattern: Formula from words
- 2:01 Percentages
- 3:07 Sales tax on an invoice
- 4:51 When a float is a tiny bit off
- 6:45 Discounts
- 8:03 Profit and profit margin
- 9:55 Currency conversion
- 11:16 Bug hunt
- 12:43 Predict the output
- 13:40 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.8: Business formulas in code

Prepares for S2 Lab 9 (Invoice) and S2 Lab 9A (Currency): turning percentages, tax, discounts, profit margin and currency conversion into formulas, and checking one example by hand with the Formula from words pattern.

Each [tag] is one narration beat in the video.

[intro] Last video, your programs started asking the user for values: input, process, output. This video is about the middle step, process. That's where the business maths happens.

[intro2] You'll learn to turn a sentence like 'add seventeen percent sales tax' into a line of Python, and the habit that catches most mistakes: work one example out by hand, before you trust the code.

[fw1] Lab sheets describe calculations in words, like these. Python only understands formulas, so your job is to translate.

[fw2] A few words come up again and again. Percent means out of a hundred, so a percentage is divided by a hundred. And 'of' usually means multiply. Eight percent of the price is the price, times eight, divided by a hundred.

[fw3] Per means for each. If one dollar costs two hundred and eighty rupees, you multiply the dollars by the rate.

[fw4] Plus, and add, mean the plus sign. Off, less, and minus mean subtract.

[fw5] And 'as a percentage of' something means: divide by that something, then multiply by a hundred.

[pc1] Translating words into a formula is our next pattern: Formula from words. The idea: turn the words into a line of code, and check it by hand.

[pc2] The skeleton has three steps. First, work one example out by hand, on paper, and write down the answer. Second, write the formula in Python: a box for the answer, then the values the words tell you to combine. The star is only an example. Use whichever operator the words ask for.

[pc3] Third, run the code with the same numbers, and check it gives the same answer as your hand working. If it doesn't, you've caught a mistake before your marker does.

[pc3b] The bottom line lists where you'll use it.

[pc4] It fills the middle step of input, process, output. The values come in, the formula processes them, and you print the result.

[p1] Let's start with percentages, because almost every business formula uses one.

[p2] There are two ways to write eight percent of a price: times zero point zero eight, or times eight, divided by a hundred. Let's try both in the shell, with a price of four hundred and fifty.

[p3] By hand, eight percent of four fifty is thirty six. Python agrees, but it shows thirty six point zero.

[p4] That's because zero point zero eight is a float, and when a float is part of a calculation, the answer is a float too. And dividing with a single slash always gives a float. So the point zero appears, even when the answer is a whole number.

[p5] To turn a percentage into a decimal, divide it by a hundred. That moves the decimal point two places to the left. Fifteen percent is zero point one five. Seventeen percent is zero point one seven.

[p6] Careful with the small ones. Five percent is zero point zero five, not zero point five. Zero point five would be fifty percent.

[t1] Now a real job. A shop sells an item for fifteen hundred rupees, and adds seventeen percent sales tax. What does the customer pay?

[t2] Step one: by hand. Draw the invoice. The price is fifteen hundred.

[t3] Seventeen percent of fifteen hundred. One percent is fifteen, so seventeen percent is seventeen times fifteen: two hundred and fifty five.

[t4] The total is fifteen hundred plus two fifty five: one thousand, seven hundred and fifty five.

[t5] Step two: the code. The tax rate goes in its own variable, with a name that says what it is. The price comes from the user, as a whole number. Then tax is price times tax rate, total is price plus tax, and three prints.

[t6] Step three: run it, with the same price, fifteen hundred.

[w1] Line one: tax rate gets zero point one seven. A float.

[w2] Line two: the prompt appears, the user types fifteen hundred, and int stores it as a whole number.

[w3] Line three: tax gets price times tax rate. Look closely at the box. Two hundred and fifty five, point, a long row of zeros, and a three at the very end.

[w4] Line four: total gets price plus tax. One thousand seven hundred and fifty five point zero.

[w5] Line five prints the price.

[w6] Line six prints the tax.

[w7] And line seven prints the total.

[t7] Now compare with the hand working. The price and the total match. But the tax has that long tail: thirteen zeros, and a three.

[f1] Is the formula wrong? No, it's exactly right. The difference is a three in the fourteenth decimal place: far less than one paisa.

[f2] It happens because the computer stores numbers in binary, and most decimals, like zero point one seven, can't be stored exactly. It's like writing one third as a decimal: zero point three three three, and you have to stop somewhere. So Python stores the closest value it can.

[f3] You can see it in the shell too. Zero point one plus zero point two gives zero point three, then a row of zeros, and a four.

[f4] So when an answer has a long tail like this, compare its first few digits with your hand working. If they match, your formula is right.

[f5] If you want a tidier answer, there are three ways, and they don't all do the same thing. One: multiply the price by seventeen first, and then divide by a hundred. Here, Python gives exactly two fifty five point zero. The order matters: seventeen divided by a hundred, on its own, is just zero point one seven again.

[f6] Two: round to the nearest rupee, with round, from video one point four. Round of fifteen hundred times zero point one seven is two hundred and fifty five: a whole number.

[f6b] But round does more than tidy. It changes the value whenever the answer isn't whole. If the tax were two hundred and fifty five point six, round would give two hundred and fifty six: a different amount. So round only when the task asks for it, for example, to the nearest rupee.

[f6c] Three: leave the answer as Python gives it. The formula is right, so the value is right.

[f7] Which one should you use? Match the form that your lab sheet's sample output shows. If the sheet doesn't make the expected form clear, ask your TA or instructor in the lab.

[d1] Next, discounts. A jacket costs twelve hundred rupees, and the tag says fifteen percent off. What's the sale price?

[d2] By hand. Ten percent of twelve hundred is a hundred and twenty. Five percent is half of that, sixty. So fifteen percent is one hundred and eighty.

[d3] Twelve hundred minus one eighty is one thousand and twenty.

[d4] In code, there are two correct ways. Way one follows the hand working: work out the discount, then subtract it.

[d5] Way two thinks about what's left. Fifteen percent off means you pay eighty five percent: one, minus zero point one five. So the sale price is price times, open bracket, one minus zero point one five, close bracket.

[d6] Both ways give one thousand and twenty point zero, and both match the hand working.

[d7] The brackets in way two matter. Without them, Python multiplies first, because of the order of operations from video one point three. Price times one is twelve hundred, then it takes away zero point one five: a discount of fifteen paisa!

[d8] Use the way that matches the lab's steps. If the lab asks you to store the discount, use way one.

[m1] Now, profit. A shop buys a pair of shoes for nineteen hundred rupees. That's the cost price. It sells them for twenty five hundred. That's the selling price.

[m2] Profit is what's left after paying for the item: selling price minus cost price. Twenty five hundred minus nineteen hundred is six hundred.

[m3] The profit margin is the profit as a percentage of the selling price. 'As a percentage of' means: divide by the selling price, then multiply by a hundred.

[m4] Six hundred divided by twenty five hundred is zero point two four. Times a hundred, that's twenty four. A twenty four percent margin.

[m5] Read the words carefully. 'Of the selling price' puts the selling price on the bottom. Dividing by the cost price gives about thirty one point six, and that's not what the task asks for.

[m6] Here's the program: two inputs, two formulas, two prints. We'll run it with the same numbers.

[m7] Line one: the prompt, the user types twenty five hundred, and int stores it in selling.

[m8] Line two: the cost price, nineteen hundred, goes into cost.

[m9] Line three: profit gets selling minus cost. Six hundred. Both are ints, so the answer is an int.

[m10] Line four. Division and multiplication have the same priority, so Python works left to right. Profit divided by selling is zero point two four. Then times a hundred: twenty four point zero. A float, because of the division.

[m11] Line five prints the profit.

[m12] Line six joins three pieces: the label, the margin turned into text, and a percent sign.

[m13] Six hundred, and twenty four: both match the hand working. The point zero is just how Python shows a float.

[c1] Last formula: currency conversion. Say one US dollar costs two hundred and eighty point two five rupees. A customer changes thirty five dollars. How many rupees is that, to the nearest rupee?

[c2] By hand. Thirty five times two hundred and eighty is nine thousand eight hundred. Thirty five times zero point two five is eight point seven five.

[c3] Altogether, nine thousand eight hundred and eight point seven five. To the nearest rupee, that's nine thousand eight hundred and nine.

[c4] In code, the rate goes in a variable. The dollars come in with float, because a customer might change twelve dollars fifty. And rupees is dollars times rate, rounded, because this task asks for the nearest rupee.

[c5] Line one: rate gets two hundred and eighty point two five.

[c6] Line two: the user types thirty five, and float stores it as thirty five point zero.

[c7] Line three. Inside the brackets first: thirty five point zero times the rate is nine thousand eight hundred and eight point seven five. Then round gives the nearest whole number: nine thousand eight hundred and nine. An int.

[c8] Line four prints it: nine thousand eight hundred and nine rupees. It matches the hand working.

[b1] Bug hunt. Here's the invoice program again, with one small change. Let's run it with fifteen hundred.

[b2] No error message. But compare with the hand working. We expected two hundred and fifty five rupees of tax. Python says twenty five thousand five hundred.

[b3] A quick sense check makes it obvious. A seventeen percent tax can never be bigger than the price itself.

[b4] Can you spot the bug? It's on line one. Seventeen percent is zero point one seven, or seventeen divided by a hundred, never just seventeen. With the fix, we're back to the answer we checked earlier.

[b5] Here's another one. Someone skipped the profit variable, and wrote the margin in one line. Same inputs: twenty five hundred and nineteen hundred.

[b6] A profit margin of two thousand four hundred and twenty four percent? The hand working says twenty four.

[b7] Python followed the order of operations: division and multiplication before subtraction. So it divided the cost by the selling price first, multiplied by a hundred, and only then subtracted the result from the selling price.

[b8] The fix: brackets around selling minus cost, so the profit is worked out first. Now the margin is twenty four point zero. The hand check caught the bug again.

[pr1] Your turn. A shop has twenty five percent off everything. Work out exactly what this program prints. Watch the types.

[pr2] Pause the video now.

[pr3] Let's check. Line one: price gets two thousand. An int.

[pr4] Line two: two thousand times zero point two five is five hundred. A float is part of the calculation, so it's five hundred point zero.

[pr5] Line three: two thousand minus five hundred point zero is fifteen hundred point zero. Still a float.

[pr6] Line four: You save Rs. five hundred point zero.

[pr7] Line five: You pay Rs. fifteen hundred point zero.

[pr8] If you wrote five hundred and fifteen hundred without the point zero, your maths was right, but the output wasn't. Python shows a float with its decimal point, every time.

[rc1] Let's recap. Formula from words: work one example out by hand, write the formula, run it with the same numbers, and check the answers match.

[rc2] Percent means out of a hundred. Eight percent is times zero point zero eight, or times eight, divided by a hundred.

[rc3] Tax is price times the rate. A discount is subtracted from the price, or you multiply by one minus the rate, in brackets.

[rc4] Profit is selling price minus cost price. Margin is the profit divided by the selling price, times a hundred.

[rc5] Currency: amount times rate. Round only when the task asks for the nearest rupee, because round changes the value.

[rc6] A float can be a tiny bit off. Check its first digits against your hand working. And if the sheet doesn't make the expected form clear, ask your TA or instructor.

[rc7] In the next video: what to do when Python stops, and shows you an error message.

### Video 1.9: Reading error messages
Unit 1 · concept · video_id "1.9" · length 12:18
Chapters (start time, title):
- 0:00 Intro
- 0:23 When Python stops
- 1:10 Reading a traceback
- 3:06 NameError
- 4:23 TypeError
- 5:40 ValueError
- 6:53 ZeroDivisionError
- 7:26 SyntaxError: nothing runs
- 9:24 Error cheat sheet
- 10:13 Bug hunt
- 11:28 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.9: Reading error messages

Prepares for Lab 8 and S2 Lab 9/9A: reading a traceback bottom up, NameError, TypeError, ValueError, ZeroDivisionError, and SyntaxError as IDLE shows it, and finding the line that caused it.

Each [tag] is one narration beat in the video.

[intro] So far, when Python stopped with red text, we fixed the problem and moved on. In this video, you'll learn to read those messages properly.

[intro2] An error message isn't Python telling you off. It tells you three useful things: what went wrong, on which line, and the code on that line. Once you can read it, most errors take seconds to fix.

[s1] Here's a small order program. It asks for the price and the quantity, works out the total, and prints it. Let's run it, with a price of two hundred and fifty, and a quantity of four.

[s2] Line one: the price prompt. The user types two fifty, and int stores it.

[s3] Line two: the quantity, four.

[s4] Line three: total gets price times quantity. One thousand.

[s5] Line four. Python stops, and the shell fills with red text.

[s6] Look at what's above the red. The two prompts, and what the user typed, are still there. Lines one to three ran, top to bottom, as usual. Python only stopped when it reached a line it couldn't carry out. If there were more lines after it, none of them would run.

[r1] This whole red message is called a traceback. It has four parts, and the best way to read it is from the bottom up.

[r2] Start with the last line. Before the colon is the type of error: TypeError. After the colon is the message: can only concatenate str, not int, to str.

[r3] Concatenate means join. So the message says: you can only join text onto text. And here, Python was given an int.

[r4] The line above shows the code that failed, copied from your file. IDLE doesn't mark the exact spot, so find it yourself. The message is about joining, so look for the plus: that's the join that failed. On its left is the text, Total, Rs. On its right is total, which holds the int one thousand.

[r4b] If you run Python outside IDLE, you may see little marks under this line. IDLE leaves them out.

[r5] Above that, the File line says which file, and which line number: line four. The words 'in module' just mean the main part of your file. You can ignore them for now.

[r6] And the first line, Traceback, most recent call last, is just a heading. It says: here's the trail to the error.

[r7] So read it from the bottom: what went wrong, then the code that failed, then the line number.

[r8] IDLE can take you straight to the line. Right-click on the File line in the shell, and choose Go to file slash line.

[r9] IDLE opens the file, and selects that line.

[r10] By the way, IDLE doesn't show line numbers in the editor unless you ask. To get them, like in our pictures, open the Options menu, and choose Show Line Numbers.

[r11] Now the fix for this TypeError: turn the number into text with str, the class way. Run it again, and it works.

[n1] You met NameError in video one point two. Here it is again. Let's run this.

[n2] Bottom line first. NameError: name t o t l is not defined. Did you mean total?

[n3] Python looked for a box labelled t o t l, and there isn't one. In the code line above, there it is, inside str. It's a typing slip. The box is called total.

[n4] Remember, Did you mean is only a guess based on spelling. Here the guess is right. A NameError usually means a spelling or capital letter mismatch, or a variable used before it was stored.

[n5] Here's a habit that prevents slips like this one: let IDLE spell long names for you. Delete the wrong name. Type the first few letters, t o t, and press Tab. Only one name fits, so IDLE writes total in full, spelled exactly the way it was stored.

[n6] One catch: IDLE only knows your own names once the program has been run, or once you've typed them into the shell. We just ran this program, so total is there. If more than one name fits, Tab opens a list to choose from instead.

[t1] TypeError means: this operation doesn't work with these types of values. You've seen one already: joining a number onto text without str. Here's the other common one.

[t2] Line one: price gets twelve hundred.

[t3] Line two: the user types a delivery charge of one fifty. There's no int around input this time.

[t4] Line three: total gets price plus delivery. And Python stops.

[t5] The last line: unsupported operand types for plus: int and str. An operand is a value on either side of the plus. So the message says: plus doesn't work between an int and a str.

[t6] Now look at the Memory panel. delivery holds one five zero, in quotes, with a str tag. That's the clue. input always gives a string.

[t7] So the error appears on line three, but the cause is on line two. The traceback shows where Python noticed the problem. The cause can be on an earlier line.

[t8] The fix goes on line two: wrap the input in int. Now delivery holds the number one fifty, and the total is thirteen fifty.

[v1] ValueError means: the type is fine, but this particular value can't be used. You'll see it most often with int and float.

[v2] This line asks for a quantity, and the user types the word five, in letters.

[v3] Bottom line first. ValueError: invalid literal for int, with base ten: five. A literal is the text it was given, and base ten just means ordinary digits. So: int was given text that isn't a whole number.

[v4] The code line shows int and input, and the code is fine. The problem is what was typed. The message ends with it: five, in quotes. Typed as the digit five, it works.

[v5] Here's a trickier one. A price, typed as forty nine point nine nine.

[v6] ValueError again. int only accepts whole numbers. Text with a decimal point in it isn't a whole number, so int refuses.

[v7] If prices can have paisa, use float instead of int. float accepts forty nine point nine nine.

[z1] One more error that happens while a program runs. This program splits a bill equally. Let's say the user types zero people.

[z2] Bottom up again. ZeroDivisionError: division by zero. Then the code: share gets bill divided by people. Look at what is on the right of the slash: people. The Memory panel shows people holds zero, and you can't divide by zero.

[z3] Later in the course, you'll learn to check a value with if, before you use it.

[x1] Every error so far happened while the program was running. Lines before the error ran, and printed their output. SyntaxError is different.

[x2] Before Python runs a file, it reads the whole thing, to check that it's valid Python. If anything breaks the rules of the language, like a missing bracket, a missing quote, or a missing plus, Python won't run any of it. Not even line one.

[x3] Here's a program with a missing bracket. Watch what IDLE does when we press F5.

[x4] There's no RESTART line, and no traceback in the shell. The program never started. Instead, IDLE pops up a box titled SyntaxError, with the message: bracket was never closed.

[x5] And in the editor, IDLE marks a spot in red, and puts the cursor there. Here, it's the opening bracket after print. That bracket was opened, but never closed.

[x6] Click OK, add the missing bracket at the end of the line, and press F5 again. Now the file is valid Python, so it runs.

[x7] Here's another one. Can you see what's missing on line three?

[x8] The message says: invalid syntax. Perhaps you forgot a comma? And the red mark is on the quote, at the start of the text.

[x9] Python found two things side by side, the text, and str of total, with nothing joining them. Its guess is a comma. But that's only a guess. In our class style, the missing piece is a plus. Like Did you mean, read the hint, then think for yourself.

[x10] One tip. The red mark shows where Python noticed the problem. If that spot looks fine, look just before it, including the end of the line above.

[x11] And remember from video one point two: in the shell, a SyntaxError is shown as one red line, because there's only one line to check.

[ch1] Here's a summary to keep. For each error: what it usually means, and where to look.

[ch2] NameError: a spelling or capital letter mismatch, or a variable used before it was stored. Check the name in the message, and the line that stores it.

[ch3] TypeError: two types that don't mix, usually text and a number. Check the type on each side of the plus. The cause is often an earlier line, like an input without int.

[ch4] ValueError: int or float was given text it can't convert. Check what was typed, and whether you need float.

[ch5] ZeroDivisionError: dividing by zero. Check the value on the right of the slash.

[ch6] SyntaxError: a missing bracket, quote, or plus. Nothing runs. Check the red mark in the editor, and just before it.

[bh1] Bug hunt. This program should print an order line, like: Notebook, times three, equals Rs. three sixty. Before we run it: which line will fail, with which error? And how would you fix it? Pause the video.

[bh2] Let's run it, with a quantity of three. Lines one to four run without a problem.

[bh3] Line five stops. Bottom up: TypeError, can only concatenate str, not int, to str. Then the code. Look for a plus that joins something that isn't text: the second plus, where quantity is joined on. Then the File line: line five.

[bh4] quantity holds the int three. To join it onto text, it needs str. So the fix is str of quantity. Run it again.

[bh5] Notebook x 3 = Rs. 360. If you found it before we ran it, well done.

[rc1] Let's recap. When Python stops, it prints a traceback. Lines before the error have already run, and their output stays in the shell.

[rc2] Read it from the bottom up: the error type and message, then the code that failed, then the file and line number.

[rc3] NameError: a name Python doesn't know. TypeError: types that don't mix. ValueError: text that int or float can't convert. ZeroDivisionError: dividing by zero.

[rc4] A SyntaxError stops the whole file before it starts. IDLE shows a message box, and marks the spot in red in the editor.

[rc5] The line in the message is where Python noticed the problem. The cause can be on an earlier line.

[rc6] But some bugs give no error at all, just a wrong answer. In the next video, you'll learn to find those, with print.

### Video 1.10: Debugging wrong answers with print
Unit 1 · debugging · video_id "1.10" · length 9:34
Chapters (start time, title):
- 0:00 Intro
- 0:25 A wrong answer, no error
- 1:30 Step 1: the answer by hand
- 2:24 Step 2: debug prints
- 3:26 Step 3: find the first mismatch
- 4:29 Step 4: fix, run again, clean up
- 6:04 The method
- 6:27 Build a bit, run it, check it
- 7:56 Your turn
- 8:54 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Video 1.10: Debugging wrong answers with print

Prepares for every lab (the lab sheets' advice to write code bit by bit and print variables at every stage): logic errors, the debug print, the four-step method, and building a bit at a time.

Each [tag] is one narration beat in the video.

[intro] In the last video, Python stopped, and told you what went wrong. In this video, we tackle a sneakier kind of bug. The program runs to the end, no red text appears, but the answer is wrong.

[intro2] You'll learn a four-step method to find these bugs, using a new tool: the debug print. And you'll learn the habit that stops them piling up in the first place: build a bit, run it, check it.

[w1] Here's the task. An item's price is its cost plus the shop's profit. Sales tax is seventeen percent of the price. The bill is the price plus the tax. And members get ten percent off the bill.

[w2] And here's a program someone wrote for it. Let's run it, with a cost of four hundred, and a profit of one hundred.

[w3] Python starts at the top. The prompts appear, and we type four hundred for the cost, and one hundred for the profit. Then Python works through the calculations, one line at a time, and prints the answer.

[w3b] Total to pay, Rs. five hundred and sixty seven point nine.

[w4] No error message. No red text. The program ran from top to bottom. But is the answer right? Python can't tell you. Every line is valid Python, and Python did exactly what the code says. It just isn't what the task meant.

[w5] This is called a logic error: the program runs, but the logic is wrong. Python can't find these for you. So you need a method.

[h1] Step one: work out the expected answer by hand, for one example, one step at a time. Use the same numbers: cost four hundred, profit one hundred.

[h2] The price is cost plus profit: five hundred.

[h3] Tax is seventeen percent of the price. One percent of five hundred is five, so seventeen percent is eighty five.

[h4] The bill is five hundred plus eighty five: five hundred and eighty five.

[h5] Then ten percent off. Ten percent of five eighty five is fifty eight point five. Five eighty five minus fifty eight point five is five hundred and twenty six point five.

[h6] So the answer should be five twenty six point five, and the program said five sixty seven point nine. Something is wrong. But where? There are four calculations, and any of them could be the culprit.

[d1] Step two: make the program show you its working. For that, we use a new tool: the debug print.

[d2] A debug print is an extra print line that you add for yourself, not for the user. It shows what a variable holds at that moment in the program.

[d3] Start the text with the word DEBUG, in capitals. It stands out in the output, and it makes the line easy to find later, when you delete it.

[d4] Then the variable's name, so you know which value you're looking at. And then its value, joined on with str, the class way.

[d5] Put one after each calculation. Now, when the program runs, it reports every value it works out, in order.

[d6] In our walkthroughs, the Memory panel shows you the boxes. Real IDLE has no Memory panel. Debug prints are how you look inside the boxes in real IDLE.

[d7] And they're temporary. When the bug is fixed, you delete them. The lab's checker compares your output exactly, so a leftover DEBUG line would cost you marks.

[f1] Step three: run it, with the same numbers as the hand working.

[f2] This time, the shell shows the working. Watch it as it runs. We type the same inputs: four hundred, and one hundred. Then, straight after each calculation, its debug print reports the value: the price, then the tax, then the bill, then the total to pay. And last, the normal output line.

[f3] Now compare each DEBUG line with the hand working, starting from the top.

[f4] Price: five hundred. We expected five hundred. A match.

[f5] Tax: sixty eight point zero. We expected eighty five. That's the first mismatch.

[f6] The bill and the total to pay are wrong too. But look why. The bill is worked out from the tax, and the total from the bill. Once one value is wrong, everything worked out from it is wrong too.

[f7] So ignore those for now. The first wrong value is the one that matters. The bug is in the line that worked it out.

[x1] So, look at the tax line. Tax equals cost times tax rate. But the task says seventeen percent of the price, not the cost. Python did exactly what we wrote. We wrote the wrong variable.

[x2] The fix: price times tax rate. And run again, with the same numbers: four hundred, and one hundred.

[x3] Price, five hundred. Tax, eighty five point zero. Bill, five eighty five point zero. All three match now. But the total to pay is five hundred and eighty four point nine. We expected five twenty six point five.

[x4] Fixing one bug can uncover the next one. Now the first mismatch is the total to pay. Look at its line: bill times one, minus zero point one zero.

[x5] Order of operations again. Python multiplies first. Bill times one is just the bill, and then it takes away zero point one. We meant: bill times, one minus zero point one. So it needs brackets.

[x6] Fix it: brackets around one minus zero point one, so the subtraction happens first. Then run again, with the same numbers.

[x7] Every DEBUG line matches the hand working, and the total to pay is five hundred and twenty six point five.

[x8] Last step: delete the debug prints. They were only there for you. Then run once more, with the same numbers.

[x9] Now the shell shows only what the task asks for: the two prompts, and the total to pay, five hundred and twenty six point five. No DEBUG lines left.

[m1] Here's the whole method.

[m2] One: work out the expected answer by hand, for one example.

[m3] Two: add a debug print after each step.

[m4] Three: run it, and find the first value that doesn't match your hand working.

[m5] Four: fix that line, and run again. When everything matches, remove the debug prints.

[b1] Even better than finding bugs is catching them the moment you make them. Your lab sheets say so, in these words.

[b2] Write code bit by bit, and test run after each bit, to catch bugs as and when they occur. Print variables at every stage, to confirm that they contain the values they're supposed to contain.

[b3] Here's what that looks like. Write the inputs, and the price. Add a debug print. Run it. We haven't written the tax or the bill yet, and that's fine. A program doesn't have to be finished to run. Python runs the lines that are there, and stops at the end.

[b4] Price is five hundred. It matches the hand working, so this part is done.

[b5] Now add the next bit: the tax, and its debug print. Run again, with the same inputs. This time there are two DEBUG lines to check: the price, which we already know is right, and the new one, the tax.

[b6] Sixty eight point zero. Wrong. And you know exactly where to look: the line you just added. Fix it now, before you write anything else.

[b6b] Price times tax rate. And run it again, with the same inputs.

[b6c] Eighty five point zero. That matches the hand working, so this bit is done.

[b7] When you only add a line or two at a time, a new bug can only be in those lines. When you write the whole program at once, it could be anywhere.

[y1] Your turn. This program converts dollars to rupees, at two hundred and eighty point two five rupees per dollar. The user typed twenty dollars. Here's the output, with its debug lines.

[y2] Work out the expected values by hand, and find the first DEBUG line that doesn't match. Which line of code has the bug? Pause the video.

[y3] By hand, dollars should be twenty point zero, and that matches. Rupees should be twenty times two eighty point two five: five thousand six hundred and five. But the debug line says three hundred point two five. That's the first mismatch.

[y4] So the bug is on line four, where rupees is worked out. It adds the rate, instead of multiplying by it. Per dollar means multiply. With a star, the output is Rs. five thousand six hundred and five.

[rc1] Let's recap. A logic error means the program runs, but gives the wrong answer. Python can't find it for you, because it did exactly what you wrote.

[rc2] To find it: work out the expected answer by hand, add debug prints after each step, run it, and find the first value that doesn't match.

[rc3] The bug is in the line that made the first wrong value. Fix it, run again, and remove the debug prints before you submit.

[rc4] And build a bit at a time: write a little, run it, check the values, then add the next bit.

[rc5] In the next video, we put it all together, with a routine for tackling any lab task.

### Video L1.0: How to tackle a lab task
Unit 1 · routine · video_id "L1.0" · length 10:04
Chapters (start time, title):
- 0:00 Intro
- 0:21 The six-step routine
- 1:30 Step 1: Understand
- 3:02 Step 2: Break it down
- 3:24 Step 3: Spot the patterns
- 4:24 Step 4: Plan
- 4:51 Step 5: Build
- 6:39 Step 6: Check
- 9:30 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Lab skills L1.0: How to tackle a lab task

Prepares for every lab guide: the six-step routine (Understand, Break it down, Spot the patterns, Plan, Build, Check) on one small tea-packs task, using the Remainder tricks, Input → process → output and Formula from words cards.

Each [tag] is one narration beat in the video.

[intro] You now know enough Python to solve real lab tasks. But knowing the pieces isn't the same as knowing where to start. In this video, you'll learn a routine for tackling any lab task, in six steps.

[intro2] We'll use it on one small task, from start to finish. And you'll see the same six steps again in every lab guide in this course.

[why1] When you first read a lab task, it's tempting to start typing straight away. Sometimes that works. But when it doesn't, you end up with a page of code, a wrong answer, and no idea which line is to blame.

[why2] The routine stops that from happening. Here are the six steps.

[s1] One: understand. Read the task carefully. What goes in, what must come out, and what exact wording is required?

[s2] Two: break it down. Split the task into small pieces that you can build and test one at a time.

[s3] Three: spot the patterns. For each piece, ask: have I solved something like this before? Name the pattern, and bring out its card.

[s4] Four: plan. Write the steps in plain English, as comments, before you write any code.

[s5] Five: build. Write a little, run it, and check the values. Then add the next bit.

[s6] Six: check. Compare your output with the sample, character by character. Then test the finished program with an example you've worked out by hand, and with some unusual inputs.

[tuck] We'll keep the six steps at the top of the screen, and light up each step as we reach it.

[u0] Step one: understand. Here's our task.

[u1] A tea shop sells tea bags in packs of six, for one hundred and fifty rupees a pack. It also sells single bags, called loose bags, for thirty rupees each.

[u2] The program asks how many tea bags the customer wants. Then it prints how many full packs they get, how many loose bags, and the total cost.

[u3] The task comes with a sample run. Here, the customer types twenty.

[u4] Now ask the three questions. What goes in? One whole number: how many tea bags.

[u5] What must come out? Three lines: the full packs, the loose bags, and the total cost.

[u6] And what's the exact wording? The prompt is: How many tea bags, question mark, space. Then Full packs, colon. Loose bags, colon. And Total cost, colon, R s dot. Your output should match these letter for letter.

[u6b] If the sheet is unclear, or its sample doesn't match what Python gives, don't just guess. Note the options, and ask your TA or instructor in the lab.

[u7] Before any code, draw the problem as a picture. Here are twenty tea bags.

[u8] Put them into packs of six. One pack, two packs, three packs. That uses eighteen bags.

[u9] Two bags are left over. That's too few for another pack, so they're sold loose.

[u10] So for twenty bags, the answer is three packs and two loose bags. Now we know exactly what the program has to work out.

[b1] Step two: break it down. What are the small jobs inside this task?

[b2] First, get the number of tea bags from the customer.

[b3] Second, split it into full packs and loose bags.

[b4] Third, work out the total cost.

[b5] And fourth, show the three results.

[b6] Each piece is small enough to write in a line or two, and to test on its own.

[p1] Step three: spot the patterns. For each piece, ask: have I seen this kind of problem before?

[p2] The whole task has a familiar shape: get a value from the user, calculate, then show the result. That's the Input, process, output pattern, from video one point seven. Pieces one and four are its first and last lines.

[p3] Piece two is a grouping problem: how many full groups of six, and how many are left over. That's the Remainder tricks pattern, from video one point four. Floor division, with two slashes, counts the full groups. The percent sign gives what's left over.

[p4] Piece three is a sentence in words: one hundred and fifty rupees a pack, and thirty rupees a loose bag. Turning words like that into a line of code is the Formula from words pattern, from video one point eight.

[p5] Every piece now has a pattern you've already used. Nothing here is new. It's familiar code, in a new combination.

[pl1] Step four: plan. Open a new file, tea packs dot p y, and write the plan as comments: one comment for each piece, in order.

[pl2] Python ignores comments, so the plan can't break anything. But it gives you a map. Each comment marks the spot where the code for that piece will go.

[pl3] If you can't write a step in plain English, you're not ready to write its code. Go back to step one, and read the task again.

[bd1] Step five: build. Start with piece one. Under its comment, ask how many tea bags, and turn the answer into an int. The prompt matches the sample exactly, including the space at the end.

[bd2] Run it now, before writing anything else. Then, if something goes wrong, you know it's in this one line.

[bd3] It asks, and we type twenty. No error. But nothing shows us what's in the tea bags box. So, just like in video one point ten, we add a debug print.

[bd4] Run it again. The debug line shows twenty. Piece one works.

[bd5] Piece one is done, so its debug print can go. Now piece two. packs gets tea bags, floor divided by six. loose bags gets tea bags, percent six. And a debug print for each one.

[bd6] Run it with twenty. Three packs, and two loose bags. That matches our picture. Piece two works.

[bd7] Those debug prints can go too. Piece three: cost gets packs times one hundred and fifty, plus loose bags times thirty. Multiplication happens before addition, as you learned in video one point three, so no brackets are needed. And one more debug print.

[bd8] Run it. Five hundred and ten. Is that right? Three packs at one fifty is four hundred and fifty. Two loose bags at thirty is sixty. Four fifty plus sixty is five hundred and ten. Yes.

[bd9] Last piece: the three results, with the exact wording from the sample. Each number goes through str, and plus joins it onto the text.

[bd10] The debug print has done its job, so delete it. It isn't part of the output the task asks for.

[bd11] Run it one more time, with twenty. Every line matches the sample, character for character.

[c0] Step six: check. First, compare your output with the sample, character by character. Lab checks are exact. A missing space is a different output. So is an extra point zero: five hundred and ten, and five hundred and ten point zero, are not the same.

[c0b] Ours matched the sample exactly, back in step five.

[c1] But matching one sample isn't enough. A program can get one example right by luck. So we test it some more.

[c2] First, a new example, worked out by hand before we run anything. Fifteen tea bags.

[c3] Fifteen floor divided by six is two, because two sixes make twelve.

[c4] Fifteen percent six is three. That's fifteen minus twelve.

[c5] The cost: two times one fifty is three hundred. Three times thirty is ninety. Three hundred plus ninety is three hundred and ninety.

[c6] Now let's dry run the program with fifteen, and see if it agrees with our paper.

[cl1] Line two asks the question, and the customer types fifteen. input gives the text fifteen. int turns it into the whole number fifteen, and it's stored in tea bags.

[cl2] Line four: fifteen floor divided by six is two. packs gets two.

[cl3] Line five: fifteen percent six is three. loose bags gets three.

[cl4] Line seven: two times one fifty is three hundred. Three times thirty is ninety. Three hundred plus ninety is three hundred and ninety. cost gets three hundred and ninety.

[cl5] Line nine: str turns two into text, and plus joins it on. Full packs, two.

[cl6] Line ten: Loose bags, three.

[cl7] Line eleven: Total cost, R s dot, three hundred and ninety. Everything matches our paper.

[e1] Next, the edges. What if the customer wants exactly six bags? We expect one pack, no loose bags, and one hundred and fifty rupees.

[e2] Correct. And fewer than six, say four? We expect no packs, four loose bags, and one hundred and twenty rupees.

[e3] Correct again.

[o1] Finally, an odd input. What if the customer types the word twenty, in letters?

[o2] A ValueError, like the ones in video one point nine. Read the last line: int can't turn the letters t w e n t y into a whole number. And the File line above shows where: line two.

[o3] That's fine for now. The labs in this unit expect the user to type a number when you ask for one. But it's good to know what your program does with an odd input, before someone else finds out for you.

[o4] Our program passed every check. That's the whole routine, from start to finish.

[rc1] Let's recap. Understand: what goes in, what must come out, and the exact wording. Then draw it as a picture.

[rc2] Break it down into small pieces, and spot the pattern each piece uses.

[rc3] Plan in comments. Build a bit at a time, running as you go, with debug prints to see the values.

[rc4] And check. Match the sample character by character, then try an example worked out by hand, the edges, and an odd input.

[rc5] In the next video, we'll use this routine on a real lab: Lab eight, tasks one and two.

### Video L1a: Lab 8 T1–T2 guide
Unit 1 · lab · video_id "L1a" · length 14:26
Chapters (start time, title):
- 0:00 Intro
- 0:20 Setting up your lab file
- 1:31 Task 1: Understand the task
- 2:24 Task 1: Break it down, patterns, plan
- 3:22 Task 1: Build
- 4:23 Task 1: Check
- 5:05 Task 1: Bug hunt (missing spaces)
- 5:47 Switching Task 1 off with '''
- 6:15 Task 2: Understand the task
- 8:36 Task 2: Break it down, patterns, plan
- 9:12 Task 2: Build
- 10:28 Task 2: Check
- 11:33 Task 2: Bug hunt (the 532 bug)
- 12:59 Wrap-up and submitting
- 13:48 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Lab Guide L1a: Lab 8, Tasks 1 and 2

Lab 8 Tasks 1 and 2 (Section 1): set up the lab file, the six-step routine on each task, a dry run against the lab's wording, and a bug hunt for each task.

Each [tag] is one narration beat in the video.

[intro] This is the guide for Lab eight, tasks one and two. Try the tasks yourself first. Then watch this to check your work, or if you get stuck.

[intro2] We'll set up the lab file the way the lab sheet asks. Then we'll solve each task with the six-step routine from the last video, and finish each task with a bug hunt.

[su1] First, the file. The lab sheet asks for one Python file for the whole lab, saved in your DISC112 Labs folder.

[su2] Name it L eight, a dash, then your roll number. With the roll number from the lab sheet's example, that's L eight, dash, twenty twenty nine, dash, eleven, dash, zero zero one, dot p y.

[su3] At the top go your name and ID, as comments. Then a heading comment before each task, like hash Task 1.

[su4] All the tasks go in this one file. When you finish a task, you switch it off with three single quotes, so it doesn't run while you work on the next one. We'll do that after Task 1.

[su5] Two rules on the lab sheet cost marks if you miss them. First, use proper prompts and messages, and give your variables sensible names.

[su6] Second, write your code the way it was taught in class. Output is built with plus and str. The sheet shows two other ways of printing. You haven't learned them, and you don't need them: they only get one third of the marks, even if the output looks right.

[su7] And for every task, we'll follow the six steps.

[t1a] Task one. Step one: understand. Here's what the task asks, in short.

[t1b] Ask the user for their name, and their LUMS ID. Use print to ask each question. Then use input to get the answer, and store it in a variable with a sensible name.

[t1c] Then join the two into one message, and display it: Your name is X, and your ID is Y.

[t1d] There's no sample run for this task, so this sentence is our exact wording. X is replaced by the name, and Y by the ID. Notice the spaces: one before the name, one after it, and one before the ID.

[t1e] What goes in? Two pieces of text: a name, and an ID. What comes out? One line. Let's draw it as a picture.

[t1f] The user types a name, Ali Khan, and then an ID. The program puts both into the sentence.

[t1g] Step two: break it down. Three pieces. Ask for the name, and store it. Ask for the ID, and store it. Then join them into the message, and show it.

[t1h] Step three: spot the patterns. This is Input, process, output again. Here, the process isn't a calculation. It's joining text with plus.

[t1i] Video one point seven showed two ways to ask. You can put the question inside input's brackets. Or you can print the question first, and then call input, with empty brackets. Both work. This lab sheet asks for the second way, and the marks are for print, then input, so do it the sheet's way.

[t1k] And keep the ID as text. No int here. You never do maths with an ID, and it has dashes in it. int of this ID stops with a ValueError.

[t1l] Step four: plan. The header is on lines one to four, just above. Under the Task 1 heading, write one comment for each piece.

[t1m] Step five: build. Piece one: print the question, then input into a box called student name. Not just name: student name says exactly what it holds. The sheet doesn't give the words for the question, so any clear question is fine. We'll use Enter your name, colon. If you're unsure, ask your TA.

[t1n] Run it. print shows the question, and moves to a new line. input, with nothing in its brackets, shows nothing. It just waits, and the user types on the line below the question.

[t1o] Piece two has the same shape: print the question, then input into student id.

[t1p] Run it. Two questions, two answers.

[t1q] Piece three: the message. Text, plus student name, plus more text, plus student id. Look at the spaces inside the quotes: one after is, one before and, and one after the second is.

[t1r] Run it. Your name is Ali Khan and your ID is twenty twenty nine, dash, eleven, dash, zero zero one.

[t1s] Step six: check. Let's dry run it, line by line, with Ali Khan and his ID.

[w11] Line seven prints the question: Enter your name, colon.

[w12] Line eight: input waits. The user types Ali Khan, and it's stored in student name, as a string.

[w13] Line ten prints the second question.

[w14] Line eleven: the user types the ID, and it goes into student id. Also a string, which is just what we want.

[w15] Line thirteen joins four pieces of text, and prints the result.

[t1t] Now compare it with the sheet's sentence. X became Ali Khan, Y became the ID, and every space is where it should be. Task one is done.

[bg1] Bug hunt. Here's a version with a small difference on line thirteen. Can you spot it before we run it?

[bg2] Here's the output. No error message, just a wrong answer. The name is glued straight onto the word is, and the word and is glued onto Khan.

[bg3] Compare the strings in the code. Plus joins exactly what you give it. It never adds a space for you. There's no space at the end of Your name is, so the name sticks straight onto it.

[bg4] The fix: put the spaces inside the quotes. One after is, and one on each side of the second piece of text.

[bg5] Run it again, and the message matches the sheet.

[off1] Task one is finished, so let's switch it off for now. Three single quotes on a line above the Task 1 heading, and three more after its last line.

[off2] Everything in between turns green. It's now just a block of text, so none of it runs. Below it, we add the heading for Task 2.

[off3] Run it now, and nothing from Task 1 appears. Before you submit, you'll take these quotes out again, so every task runs.

[t2a] Task two. Step one: understand. Take three numbers from the user, and print their total.

[t2b] The sheet is specific. Make three variables, named sensibly, and start each one at zero. That's three marks.

[t2c] Ask for each number with input, and a clear prompt, like Enter first number, colon, space. Three more marks.

[t2d] The sheet reminds you that input gives back a string. So turn each one into a whole number with int, before adding.

[t2e] Print the sum with a message, like The sum of the numbers is. And at the end, print the three numbers in one message, joined with spaces.

[op1] Two details on this sheet can be read in more than one way. Let's see the options, and what each one really does.

[op2] First, how to ask. Task one said: print, then input. Task two only says input, with a prompt. Option A puts the prompt inside input's brackets, so the user types on the same line, after the space. Option B prints the question first, then calls input with empty brackets, like task one. The user types on the next line. Both store the same number.

[op3] Second, the sum message. The sheet's example has a space before the colon. Option A copies it exactly, space and all. Option B writes it the usual way, with no space before the colon. The sum is the same. Only that one space is different.

[op4] The sheet doesn't say which one it wants. So ask your TA or instructor in the lab. In this video, we use option A for both. If you're told otherwise, it's a small change.

[t2f] What goes in? Three whole numbers, typed by the user. What comes out? Two messages. Let's work out an example by hand, with five, three and two.

[t2g] Five plus three plus two is ten. That's the sum.

[t2h] And the three numbers in one message, with a space between each one: five, three, two.

[t2i] Now, about starting each box at zero. Python doesn't need it here. The input lines would create the boxes anyway, and they replace the zeros straight away. You'll see that happen in the dry run.

[t2j] So why does the sheet ask for it? Because it's the lab's rule, and it's worth three marks, so do it. It's also a good habit: in unit three, a running total really does have to start at zero.

[t2k] Step two: break it down. Four pieces. Three boxes, starting at zero. Ask for each number, as an int. Add them up, and show the sum. Then show the three numbers, with spaces.

[t2l] Step three: spot the patterns. Input, process, output, once more. This time, the process is adding.

[t2m] Step four: plan. We're now below Task 1, which is switched off, so the lines start at seventeen. Under the Task 2 heading, one comment for each piece.

[t2n] Step five: build. Piece one: three boxes, each starting at zero. Running this would show nothing, so let's add the next piece first.

[t2o] Piece two: each box gets int of input, with its own prompt. That's option A from earlier. Notice the space after each colon, so the typed number doesn't touch it.

[t2p] Run it. Three prompts. We type five, three and two.

[t2q] Piece three: total gets the three numbers added together. Then print the message, plus str of total. total holds an int, so it needs str before it can be joined onto text.

[t2r] If you forget str, Python stops with a TypeError. Plus can only join a string to a string, as you saw in video one point nine.

[t2s] Run it. The sum of the numbers is ten. That matches our hand-worked answer.

[t2t] Piece four: the three numbers in one message. The sheet doesn't give the words for this message, so any clear message is fine. We chose You entered, colon. If you're unsure, ask your TA. Each number goes through str, and between them we join a space: quote, space, quote.

[t2u] It's a long line, but it's the same idea, repeated. Run it. You entered: five, three, two.

[t2v] Step six: check. A dry run, with five, three and two.

[w21] Line nineteen: first number gets zero.

[w22] Line twenty: second number gets zero.

[w23] Line twenty one: third number gets zero. Three boxes, all holding the int zero.

[w24] Line twenty three: input shows the prompt, and the user types five. input gives the string five. int turns it into the whole number five, and it replaces the zero in first number.

[w25] Line twenty four: three replaces the zero in second number.

[w26] Line twenty five: and two goes into third number. The zeros are gone, as promised.

[w27] Line twenty seven: five plus three plus two. All three are ints, so plus adds them. total gets ten.

[w28] Line twenty eight: str turns ten into text, and it's joined onto the message.

[w29] Line thirty: each number becomes text, with a space joined between them. You entered: five, three, two.

[t2w] Both messages match our hand-worked answers. Task two works.

[bh1] Bug hunt. Here's a version many students write first. Look at lines twenty three to twenty five.

[bh2] We type five, three and two. And the sum is, five three two. No error. Just a wrong answer.

[bh3] We know it should be ten. So let's dry run it, and watch the Memory panel. Lines nineteen to twenty one store the zeros, as before.

[bh4] Line twenty three: the user types five. There's no int, so the box gets the string five. Look at the type tag. The zero was an int, and now it's a str.

[bh5] Line twenty four: the string three.

[bh6] Line twenty five: the string two.

[bh7] Line twenty seven. For strings, plus doesn't add. It joins. Five, three and two, joined together, make the string five three two.

[bh8] Line twenty eight prints it.

[bh9] And line thirty still looks right, because str of a string is the same string. That's why this bug is easy to miss: only the sum is wrong.

[bh10] The fix: wrap each input in int, as the sheet reminds you.

[bh11] Run it again: ten.

[wr1] That's tasks one and two. Before you submit, check this list.

[wr2] The file is named L eight, dash, your roll number, and saved in your DISC112 Labs folder. Your name and ID are at the top, with a heading for each task.

[wr3] Every task is switched back on: delete all the three-quote lines, then run the whole file once to check. Prompts and messages make sense, and variable names say what they hold.

[wr4] Output is built the class way, with plus and str. No other print styles, and no commas in print.

[wr5] Then submit your dot p y file on LMS, in the folder for this lab.

[wr6] Tasks three, four and five need decisions: if, elif and else. That's unit two. Once you've watched it, come back for the guide to those tasks.

[rc1] Let's recap. Task one: print to ask, input to store, and plus to join, with the spaces inside the quotes.

[rc2] Task two: boxes start at zero because the lab asks, int turns typed text into numbers, and str turns numbers back into text for the message.

[rc3] And when the answer is wrong with no error, work it out by hand, then dry run and watch the types.

[rc3b] When the lab sheet can be read in more than one way, know the options, then ask your TA or instructor which one they expect.

[rc4] Next up: unit two, where your programs start making decisions.

### Video L1b: S2 Lab 9 guide (Concat, Calculator, Invoice)
Unit 1 · lab · video_id "L1b" · length 24:56
Chapters (start time, title):
- 0:00 Intro
- 0:38 The lab's rules
- 2:05 Task 1: String Concatenation
- 4:09 Task 1: build and check
- 6:43 Task 1 bug hunt: missing spaces
- 7:58 Task 2: Simple Calculator
- 10:11 Task 2: build
- 11:35 Task 2: check
- 13:40 Task 2 bug hunt: a missing int()
- 14:50 Task 3: Invoice Generator
- 16:46 Task 3: build
- 18:06 Task 3: Rs. 8.0 or Rs. 8?
- 20:56 Task 3: check
- 22:32 Task 3 bug hunt: tax on the wrong amount
- 24:00 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Lab Guide L1b: Section 2 Lab 9 (Concatenation, Calculator, Invoice)

Guide for S2 Lab 9 Tasks 1–3: the six-step routine on each task, a dry run against the sheet's output, the options when the sheet's sample differs from Python (ask your TA), and a bug hunt for each task.

Each [tag] is one narration beat in the video.

[intro] This is the lab guide for Section 2, Lab 9. It has three tasks: joining five words into a sentence, a simple calculator, and an invoice generator.

[intro2] Have a go at the lab yourself first. Then use this video to check your work, or to get unstuck. Each task has its own chapters, so you can jump straight to the part you need.

[intro3] For every task, we'll follow the six steps from the video on how to tackle a lab task. Understand, break it down, spot the patterns, plan, build, and check. This strip shows which step we're on. And each task ends with a bug hunt.

[r1] Before task one, some rules from the lab sheet. This lab is marked by automated checking. A program compares your output with the expected output, character by character.

[r2] So one extra space, or one missing space, makes a line count as wrong, even when the maths is perfect. That's why the sheet keeps saying: watch out for spaces.

[r3] Rule two: a separate file for each task, uploaded separately. Each file name is the task number, then L nine, then your roll number. For Ali Khan, task one is T one, dash, L nine, dash, two zero two nine, dash, one one, dash, zero zero one, dot p y.

[r4] Rule three: at the very top of each file, comments with your name and ID. Then a comment with the task, before its code.

[r4b] The sheet also mentions a group partner. If you work with a partner, add their name and ID as well. If you're not sure whether this lab is done in pairs, ask your TA.

[r5] Rule four is about prompts. The sheet shows each prompt on its own line, and the user types the answer on the next line. To do that, end the prompt with backslash n, from video one point seven. Backslash n means: new line.

[r6] Without backslash n, the answer is typed on the same line as the prompt. With it, the answer goes underneath, exactly like the sheet.

[t1a] Task one: string concatenation. Step one: understand. The program asks for five words, one at a time. Each time, the prompt is Enter Word, colon, and the word is typed on the next line.

[t1b] Then it joins all five words into one string, with spaces in the right places, stores that in its own variable, and prints it.

[t1c] The sheet gives two sets of test data. For this task, it doesn't show the expected output. It only says: appropriate spaces. Reading that as one space between each pair of words, the first set should give this: five prompts, five words, and then the sentence. Suleman Dawood School of Business.

[t1d] Look closely at the spaces. There's exactly one space between each pair of words. None at the start, and none at the end.

[t1e] Let's draw it. Five words, each one a separate string.

[t1f] To make the sentence, we join them, left to right, and put a space in each gap. Five words means four gaps, so four spaces.

[t1g] And the result is one string: the sentence.

[t1h] Step two: break it down. Three small jobs. Get the five words. Join them. Print the result. Each one can be built and tested on its own.

[t1i] Step three: spot the patterns. Get some values, work something out, show the result. That's the Input, process, output pattern, from video one point seven.

[t1j] Here, the process is joining strings with plus, from video one point five. Remember: plus adds no spaces of its own. Suleman plus Dawood gives Suleman Dawood squashed together, with no gap.

[t1k] Each space is a string you add yourself: quote, space, quote. Suleman, plus a space, plus Dawood, gives Suleman, space, Dawood.

[t1l] Step four: plan. Under the header, write the steps as comments. Get five words. Join them, with a space between each pair. Print the sentence.

[t1m] Step five: build, a bit at a time. We leave room under each comment for its code.

[t1n] First, the five inputs. word1 gets input, with the prompt Enter Word, colon, backslash n.

[t1o] The other four lines are the same. Copy the line, paste it four times, and change the number in each variable name.

[t1p] Before writing anything else, run it. Save, press F5, and type the first set of test words.

[t1q] Each prompt is on its own line, with the word typed underneath. And memory shows five boxes, each holding one word, as a string. This part works, so we move on.

[t1r] Under the second comment, the join. sentence gets word1, plus a space, plus word2, plus a space, and so on, up to word5.

[t1s] Count the spaces in the code: four, one in each gap. Nothing before the first word, and nothing after the last.

[t1t] Under the last comment: print sentence. No quotes, because we want what's inside the box.

[t1u] Step six: check. We run the whole program with the first test words, and follow it line by line.

[t1c1] Line five. input shows the prompt, Enter Word, colon. Because of backslash n, the cursor moves to the next line. The user types Suleman, and it's stored in word1, as a string.

[t1c2] Line six. The same prompt again. Dawood goes into word2.

[t1c3] Line seven. School goes into word3.

[t1c4] Line eight. The word of goes into word4.

[t1c5] Line nine. Business goes into word5.

[t1c6] Line eleven. Right side first. Python looks up all five words, and joins them, with a space in each gap. Then it stores the whole string in sentence.

[t1c7] Line thirteen prints what's in sentence.

[t1v] Now compare with what we expect, character by character. Same words, same capitals, and one space in each gap. It matches.

[t1w] And the second set of test words: Salman bin Abdulaziz Al Saud. That matches too. Task one is done.

[b1a] Bug hunt. Here's a version many students write first. It runs without any error message. Can you spot the problem? Pause the video if you like.

[b1b] Let's run it with the first test words.

[b1c] Suleman Dawood School of Business, all squashed together. Plus joined the five strings exactly as they were, and none of them contains a space. The automated checker would mark this wrong.

[b1d] The fix: a quote, space, quote, in each gap. Run it again, and now it matches.

[b1e] A tip for later. Spaces are invisible, so when your output looks right but is marked wrong, look for a missing space, or an extra one at the start or the end.

[t2a] Task two: a simple calculator. Step one: understand. The program asks for two numbers. The prompts are First Number, colon, and Second Number, colon. Again, each answer goes on the next line.

[t2b] Then it works out the sum, the difference, the product, the first number to the power of the second, the division, and the quotient and the remainder. Each one is stored in a variable with a meaningful name.

[t2c] With nine and four, the output must be exactly these six lines.

[t2d] Each line mixes fixed words with numbers. The words never change. The numbers come from the user, or from a calculation. And there's exactly one space on each side of every number.

[t2e] Look at the last two lines. Nine divided by four is two point two five. And the same division, split into a whole part and a left-over part: quotient two, remainder one.

[t2f] Here's a picture of that last line, like the sweets from video one point four. Nine sweets, packed into boxes of four.

[t2g] Two full boxes. That's the quotient: how many whole fours fit into nine. In Python, nine, floor divided by four.

[t2h] And one sweet left over. That's the remainder. In Python, nine, percent, four.

[t2i] Ordinary division, nine slash four, gives the exact answer: two point two five. Slash always gives a float.

[t2j] Step two: break it down. Get two numbers. Do seven calculations, one line each. Then print six lines.

[t2k] Step three: the patterns. The whole task is Input, process, output, again.

[t2l] And the quotient and remainder are the Remainder tricks pattern, from video one point four: floor division counts the full groups, and percent gives what's left over.

[t2m] Here's every operator this task needs, with its answer for nine and four. Work them out by hand first, so you know what the program should say.

[t2n] Step four: plan. Three comments under the header: get two numbers, calculate, and show the results.

[t2o] Step five: build. First, the two inputs. input always gives a string, so we wrap it in int, to turn it into a whole number. That's from video one point seven.

[t2p] Next, the seven calculations, one per line. Each name says what the box holds: total, difference, product, power, division, quotient, and remainder.

[t2q] Run it now, with nine and four, before writing any print lines, and look at memory.

[t2r] Every value matches our table. And look at the type tags. division is a float, two point two five, because slash always gives a float. The rest are ints.

[t2s] Now the output. The file is getting long, so from here we look at its lower part. Line sixteen prints the first result line.

[t2t] Read it piece by piece. The words The sum of, with a space at the end. Then str of num1, because a number must become a string before plus can join it. Then space, and, space. Then num2. Then space, is, space. And the total.

[t2u] The other five lines have the same shape. Only the words and the variables change. The power and division lines start with the number itself, and the last line uses quotient and remainder.

[t2v] Step six: check. Run it with nine and four, and follow every line.

[t2c1] Line five. The prompt First Number, colon, appears. The user types nine. input gives the string nine, int turns it into the whole number nine, and it's stored in num1.

[t2c2] Line six. Second Number. Four goes into num2, also as an int.

[t2c3] Line eight. total gets nine plus four: thirteen.

[t2c4] Line nine. difference gets nine minus four: five.

[t2c5] Line ten. product gets nine times four: thirty six.

[t2c6] Line eleven. power gets nine to the power of four. Nine times nine times nine times nine: six thousand five hundred and sixty one.

[t2c7] Line twelve. division gets nine divided by four: two point two five. A float.

[t2c8] Line thirteen. quotient gets nine floor divided by four: two.

[t2c9] Line fourteen. remainder gets nine percent four: one.

[t2w] Now the lower part of the file, with the print lines. Printing doesn't change any box, so memory stays as it is from here on.

[t2c10] Line sixteen. Python looks up num1, num2 and total, turns each one into a string, joins all the pieces, and prints: The sum of nine and four is thirteen.

[t2c11] Line seventeen. The difference of nine and four is five.

[t2c12] Line eighteen. The product of nine and four is thirty six.

[t2c13] Line nineteen. Nine raised to the power of four is six thousand five hundred and sixty one.

[t2c14] Line twenty. str of the float two point two five is the string two point two five. So the line ends with two point two five, exactly as the sheet shows.

[t2c15] Line twenty one. Where quotient is two, with a remainder of one.

[t2x] Compare with the sheet, line by line. Every word, every space, and every number matches. Task two is done.

[b2a] Bug hunt. In this version, the two inputs have no int around them. Let's run it with nine and four.

[b2b] Python stops, with an error. Read the last line first. TypeError: unsupported operand types for minus: str and str. Python can't subtract one string from another.

[b2c] The lines above the message show where it stopped: line nine, the difference.

[b2d] But line nine isn't where the mistake is. Look at memory. num1 and num2 hold strings, with quotes. And line eight ran without any error: plus glued the two strings together, so total holds the string nine four.

[b2e] So the cause is on lines five and six, where int is missing. The error only showed up later, at the first line that can't work with strings. When you read an error, also ask: where did this value come from?

[b2f] The fix: wrap each input in int. Run it again, and memory holds whole numbers.

[t3a] Task three: an invoice generator. Step one: understand. First, store the sales tax rate, eight percent, in a variable.

[t3b] Then ask for the item cost, and the profit margin, each with its prompt, and the answer on the next line.

[t3c] The item price is the cost plus the profit margin. The sales tax is the price times the tax rate. And the total invoice is the price plus the tax.

[t3d] With a cost of eighty and a margin of twenty, the sheet expects these five lines.

[t3e] Notice that the profit margin here is an amount in rupees, twenty rupees, not a percentage. And every line has the same shape: a label, space, equals, space, R s dot, space, and the amount.

[t3f] Let's draw the invoice, and work it out by hand first.

[t3g] The cost is eighty rupees. Add the twenty rupee margin, and the item price is one hundred.

[t3h] Eight percent of one hundred: eight out of every hundred. So the tax is eight rupees.

[t3i] And the customer pays the price plus the tax: one hundred and eight rupees.

[t3j] Step two: break it down. Store the tax rate. Get the cost and the margin. Do three calculations. Print five lines.

[t3k] Step three: the patterns. Input, process, output, once more.

[t3l] And the calculations are sentences on the sheet, turned into code. That's the Formula from words pattern, from video one point eight. Work one example out by hand, write the formula, and check that the code gives the same answer. Eight percent becomes zero point zero eight.

[t3m] Step four: plan. The sheet asks for the tax rate first, so it goes straight under the header. Then three comments: get the cost and the margin, calculate, and show the invoice.

[t3n] Step five: build. tax rate gets zero point zero eight. Then the two inputs, each wrapped in int, because the sheet's sample uses whole rupees: eighty, and twenty.

[t3o] Then the three formulas, straight from the hand working. price is cost plus margin. tax is price times tax rate. total is price plus tax.

[t3p] Run it with eighty and twenty, before writing the prints.

[t3q] Price one hundred, tax eight, total one hundred and eight: the same as our hand working. But look at the tags. tax and total are floats: eight point zero, and one hundred and eight point zero. Multiplying by a float, zero point zero eight, gives a float.

[t3r] Now the five print lines. Each one is a label, joined to the number with str.

[t3s] Run it.

[t3t] Three lines match the sheet. But the sheet says R s dot eight, and we printed eight point zero. And one hundred and eight point zero, where the sheet says one hundred and eight.

[f1] So which is right? The maths is the same either way. The difference is the type. tax holds the float eight point zero, and str of eight point zero is the string eight point zero, decimal point and all.

[f2] The sheet doesn't say how it wants the amounts shown. It only shows a sample. So let's look at the options you have, and what each one really prints. Option a: leave it as Python gives it. The tax line says R s dot eight point zero.

[f3] Option b uses int. So far, you've used int on a string from input, like int of the string nine. int also works on a float. It keeps the whole part, and drops the decimals. int of eight point zero is eight. And int of nine point six is nine.

[f4] Careful: int doesn't round. It just cuts off everything after the decimal point. Even nine point nine nine, which is nearly ten, becomes nine.

[f5] So option b is str of int of tax. For the sheet's sample, it prints just eight, with no decimal point.

[f6] Option c uses round, from video one point four. It goes to the nearest whole number. round of eight point zero is eight. And round of nine point six is ten. So option c is str of round of tax. For the sheet's sample, it also prints eight.

[f7] For the sheet's sample, b and c look the same. But they aren't the same. Try a tax that isn't whole. A cost of one hundred, and a margin of twenty, make a price of one hundred and twenty. The tax is nine point six, and the total is one hundred and twenty nine point six.

[f8] Now the options differ. Option a prints the real amounts: nine point six, and one hundred and twenty nine point six. Option b cuts off: nine, and one hundred and twenty nine. Option c rounds: ten, and one hundred and thirty.

[f9] So each option has a trade-off. Option a always shows the real amounts, but for the sheet's sample it prints eight point zero, where the sheet shows eight. Options b and c match the sample, but with a tax like nine point six, the invoice no longer shows what the customer really owes, one hundred and twenty nine point six. b shows sixty paisa less, and c shows forty paisa more.

[f10] So which one does the sheet want? It doesn't say. And some lab sheets were written by a different instructor, so nobody can promise which reading was meant. Ask your TA or instructor in the lab which output they expect, and use that one.

[f11] For the rest of this video, the program keeps Python's own output, option a, just so you can see the real values. That isn't a ruling: use whichever one your TA asks for. If it's b or c, change only the last two print lines: put int, or round, around tax and total, inside str.

[f12] Step six: check. Here's the finished program. Run it with eighty and twenty, and follow every line.

[t3c1] Line four. tax rate gets zero point zero eight. A float.

[t3c2] Line six. The prompt Item Cost, colon. The user types eighty, and int stores the whole number eighty in cost.

[t3c3] Line seven. Profit Margin, colon. Twenty goes into margin.

[t3c4] Line nine. price gets eighty plus twenty: one hundred.

[t3c5] Line ten. tax gets one hundred times zero point zero eight: eight point zero. A float.

[t3c6] Line eleven. total gets one hundred plus eight point zero: one hundred and eight point zero. An int plus a float gives a float.

[t3c7] Line thirteen. Item Cost equals R s dot eighty.

[t3c8] Line fourteen. Profit Margin equals R s dot twenty.

[t3c9] Line fifteen. Item Price equals R s dot one hundred.

[t3c10] Line sixteen. str of the float eight point zero is the string eight point zero. So it prints R s dot eight point zero.

[t3c11] Line seventeen. Total Invoice equals R s dot one hundred and eight point zero.

[f13] Now compare with the sheet. The first three lines match exactly. The last two match too, except for the decimals: eight point zero where the sheet shows eight, and one hundred and eight point zero where it shows one hundred and eight. That's the one thing to ask your TA about. If they want whole rupees, use option b or c in the last two lines. Task three is done.

[b3a] Last bug hunt. This version runs without an error, and every line has the right shape. Let's run it with eighty and twenty.

[b3b] The tax line says R s dot six point four, and the total says one hundred and six point four. Our hand working said eight, and one hundred and eight. Something is wrong, but there's no error message to point at a line.

[b3c] Is the tax line wrong, or a line before it? This is the time for a debug print, from video one point ten. Right after the tax line, print the tax, with the word DEBUG, so it's easy to spot, and easy to delete later.

[b3d] Run it again. DEBUG tax: six point four, already wrong straight after line ten. By hand, the tax should be eight. So the bug is on the tax line, or above it.

[b3e] And there it is. The tax is worked out from cost, eighty, instead of price, one hundred. The sheet says: multiply the price by the tax rate. Eight percent of eighty is six point four.

[b3f] The fix: price times tax rate. Delete the debug print, run it once more, and the last two lines say eight point zero, and one hundred and eight point zero, matching the hand working again.

[rc1] Let's recap Lab 9. Every task followed the same routine: understand, break it down, spot the patterns, plan, build a bit at a time, and check against the sheet.

[rc2] One file per task, named with the task, the lab, and your roll number, with your name and ID at the top.

[rc3] Backslash n at the end of a prompt puts the answer on the next line.

[rc4] Plus joins strings exactly as they are. Every space is one you add yourself.

[rc5] int before maths, and str before joining. Floor division gives the quotient, percent gives the remainder, and slash always gives a float.

[rc6] Percent means out of a hundred. And when the sheet's sample doesn't match what Python prints, like eight point zero and eight, look at every option: as it is, int, or round. Then ask your TA or instructor which output they expect.

[rc7] Next: the guide for Section 2, Lab 9A.

### Video L1c: S2 Lab 9A guide (Age, Currency, Weekdays, Profit)
Unit 1 · lab · video_id "L1c" · length 22:46
Chapters (start time, title):
- 0:00 Intro
- 0:24 What's in this lab
- 1:27 A2: Age is just a number
- 4:39 A2: build
- 6:05 A2: check
- 8:05 A2 bug hunt: a missing str()
- 9:12 A4: Currency converter
- 11:52 A4 bug hunt: int() or float()?
- 12:33 A5: Weekdays
- 15:13 A5 bug hunt: day zero
- 17:59 Profit margin analyzer
- 20:31 Profit margin bug hunt
- 21:46 Recap

Narration script (each [tag] is one narration beat, in order):

#### Script — Unit 1 · Lab Guide L1c: Section 2 Lab 9A (Age, Currency, Weekdays, Profit Margin)

Guide for S2 Lab 9A Assignments 2, 4, 5 and the Profit Margin Analyzer (A1 and A3 are covered in the Unit 2 and Unit 4 guides).

Each [tag] is one narration beat in the video.

[intro] This is the lab guide for Section 2, Lab 9A. Four business tasks: an age calculator, a currency converter, a weekday calculator, and a profit margin analyzer.

[intro2] As always, try the lab yourself first, then use this guide to check your work, or to get unstuck. Each task has its own chapters, and each one follows the six steps, with a bug hunt at the end.

[lab1] Lab 9A has six problems. Unit one covers four of them.

[lab2] Assignment one, Konnichiwa, chooses a greeting based on the language the user types. That needs if and elif, so it's in the unit two guide.

[lab3] Assignment three, times tables, repeats a line ten times. That needs a loop, so it's in the unit four guide.

[lab4] That leaves assignments two, four and five, and the profit margin analyzer. Those are this video.

[lab5] This lab uses one file for everything. At the top, your name and ID. Then a heading comment for each problem. When a problem is finished, switch it off with three quotes before it and three after it, so it doesn't run while you work on the next one. Before you submit, take all the quotes out again, so every problem runs.

[lab6] One note on the file name. The sheet's heading says Lab 10, and its example starts with L ten. But this is the Lab 9A sheet, so name your file L nine A, dash, your roll number.

[a2a] Assignment two: age is just a number. Step one: understand. The program asks for the user's birth year, and any year in the future.

[a2b] Then it prints how old the user is now, and how old they'll be in that future year. The sheet says to assume the birthday has already passed in both years. That keeps the maths simple: just subtract the years.

[a2c] Then it works out the year the user became a toddler, a child, a teen, an adult, middle aged, and a senior citizen, and prints them in one sentence.

[a2d] Two things need a decision before we start. First: what year is it now? We haven't learnt how to ask the computer for today's date. So we store the current year in a box: this year gets twenty twenty six. Next year, you change one line.

[a2e] Second: look at the age bands. They overlap. Toddler is one to five, and child is five to twelve. Five is in both. Adult ends at thirty five, where middle age starts. And middle age ends at fifty, where senior starts.

[a2f] So when do you become a child: at five, or at six? The sheet allows two readings. Option A: each stage starts at the first age in its band. One, five, thirteen, twenty, thirty five, and fifty.

[a2f2] Option B: a shared age stays in the earlier band. Then child starts at six, middle age at thirty six, and senior at fifty one. For someone born in two thousand and three, option A says child in two thousand and eight, and option B says two thousand and nine.

[a2f3] The sheet doesn't say which one it means, so ask your TA or instructor in the lab. In this video, we use option A. For option B, you'd change just those three numbers.

[a2g] Let's draw it as a timeline, for someone born in two thousand and three.

[a2h] Now is twenty twenty six. Twenty twenty six minus two thousand and three: twenty three years old.

[a2i] In twenty eighty three, they'll be twenty eighty three minus two thousand and three: eighty. The sheet's example says seventy five. That sentence only shows the wording, so don't try to match its numbers.

[a2j] And each stage starts at the birth year plus the stage's first age. Toddler: plus one, two thousand and four. Child: plus five, two thousand and eight. Teen: plus thirteen, twenty sixteen. Adult: plus twenty, twenty twenty three. Middle age: plus thirty five, twenty thirty eight. Senior: plus fifty, twenty fifty three.

[a2k] Step two: break it down. Get the two years. Work out the two ages and print them. Then work out the six stage years, and print them.

[a2l] Step three: the patterns. Input, process, output, of course. And every calculation is a sentence turned into a formula: age is this year minus the birth year. That's Formula from words.

[a2m] Step four: plan. Under the heading, the current year. Then three comments: get the birth year and a future year; ages now and in the future; and the year each stage starts.

[a2n] Step five: build. The two inputs, each wrapped in int, because we need to do maths with them. The sheet doesn't give the prompts' words, so any clear prompt is fine.

[a2o] Then the two ages, as subtractions.

[a2p] The message is long, so we build it in pieces, each stored in its own variable. sentence1 is You are, the age now, and years old now, with a full stop. sentence2 is You will be, the future age, and years old.

[a2q] Then the print joins the pieces. sentence1, a space, sentence2, then space, in, space, and the future year. Run it now, with two thousand and three and twenty eighty three.

[a2r] You are twenty three years old now. You will be eighty years old in twenty eighty three. That matches our timeline.

[a2s] Now the six stage years, each one the birth year plus that stage's first age.

[a2t] And the sentence, in four parts. Parts two and three start with a comma and a space. Part four starts with a space and the word and, like the sheet's sentence, and it ends with the full stop.

[a2u] Step six: check. Run the finished program with two thousand and three and twenty eighty three, and follow it line by line.

[a2c1] Line six. this year gets twenty twenty six.

[a2c2] Line eight. The prompt appears, the user types two thousand and three, and int stores it in birth year.

[a2c3] Line nine. Twenty eighty three goes into future year.

[a2c4] Line eleven. Age now: twenty twenty six minus two thousand and three. Twenty three.

[a2c5] Line twelve. Age future: twenty eighty three minus two thousand and three. Eighty.

[a2c6] Line thirteen. str turns twenty three into a string, and plus joins the pieces. sentence1 holds: You are twenty three years old now.

[a2c7] Line fourteen. sentence2 holds: You will be eighty years old.

[a2c8] Line fifteen prints the whole first sentence.

[a2v] Now the lower part of the file. Memory only shows the boxes this part uses: the birth year, and the six stage years.

[a2c9] Line seventeen. toddler gets two thousand and three plus one: two thousand and four.

[a2c10] Line eighteen. child: plus five, two thousand and eight.

[a2c11] Line nineteen. teen: plus thirteen, twenty sixteen.

[a2c12] Line twenty. adult: plus twenty, twenty twenty three.

[a2c13] Line twenty one. middle age: plus thirty five, twenty thirty eight.

[a2c14] Line twenty two. senior: plus fifty, twenty fifty three.

[a2c15] Lines twenty three to twenty six build the four parts of the sentence. They're long strings, so we haven't drawn their boxes.

[a2c16] Line twenty seven joins the four parts and prints them. It's one long line. The shell window wraps it, so it fits on the screen.

[a2w] Every year matches our timeline. Assignment two is done.

[b2a] Bug hunt. In this version, one str is missing. Let's run it.

[b2b] TypeError: can only concatenate str, not int, to str. In plain words: plus can join a string to a string, but here it was asked to join an int onto a string.

[b2c] The two lines above it show where: line thirteen, and the code on that line. age now is joined between two strings, and memory shows that age now holds twenty three, an int.

[b2d] The fix: str of age now. Run it again, and the first sentence prints.

[a4a] Assignment four: a currency converter. Step one: understand. The sheet says one US dollar is two hundred and seventy seven point one nine rupees today, and to hard-code that rate in a variable.

[a4b] The user enters an amount in dollars, and the program shows the amount in rupees, rounded to the nearest rupee.

[a4c] Before the code, switch off assignment two. Three quotes on the line before its heading, and three more after its last line. Now it's green, and it won't run.

[a4d] Let's work out an example by hand. Twenty five dollars, at two hundred and seventy seven point one nine rupees each.

[a4e] Twenty five times two hundred and seventy seven is six thousand nine hundred and twenty five. Twenty five times zero point one nine is four point seven five. Altogether, six thousand nine hundred and twenty nine point seven five rupees.

[a4f] To the nearest rupee, that's six thousand nine hundred and thirty.

[a4g] Steps two and three. Store the rate, get the dollars, convert and round, print. Input, process, output, and the formula comes from the words: rupees are dollars times the rate.

[a4h] Steps four and five: plan and build. rate gets two hundred and seventy seven point one nine. The dollars come from input, with float, because a customer might change twelve dollars fifty.

[a4i] rupees gets round of dollars times rate. Inside the brackets first, then round. And the print joins a label to the rupees, with str.

[a4j] Step six: check, with twenty five dollars.

[a4c1] Line thirty two. rate gets two hundred and seventy seven point one nine.

[a4c2] Line thirty three. The user types twenty five, and float stores twenty five point zero in dollars.

[a4c3] Line thirty four. Twenty five point zero times the rate is six thousand nine hundred and twenty nine point seven five. round gives six thousand nine hundred and thirty. An int.

[a4c4] Line thirty five prints it. It matches the hand working.

[a4k] One detail about round, from video one point four. When an amount lands exactly on a half, round goes to the even neighbour. One hundred and fifty dollars is forty one thousand five hundred and seventy eight point five rupees, and round gives forty one thousand five hundred and seventy eight, not seventy nine. It only happens on an exact half. The sheet doesn't say which way a half should go, so if it matters, ask your TA or instructor.

[b4a] Bug hunt. Here, someone used int instead of float for the dollars. It works for twenty five. But a customer changes twelve dollars fifty.

[b4b] ValueError: invalid literal for int, with base ten: twelve point five. int only understands whole numbers, so the text twelve point five makes it stop.

[b4c] The fix is float, which understands a decimal point. Now twelve fifty gives three thousand four hundred and sixty five rupees.

[a5a] Assignment five: weekdays. Step one: understand. The program asks what day of the week it is today, as a number. One means Monday, two means Tuesday, five means Friday, and so on.

[a5b] Then it asks for a number of days, like fifty four, and says which day of the week it will be after that many days. The output is: It will be, x t h day of the week, after fifty four days from today.

[a5c] That x t h can be read two ways. Option A: print the number with t h after it, exactly like the template. That gives six t h, but also one t h, two t h and three t h, which isn't proper English. Option B: the proper endings, first, second, third. That needs if, from unit two.

[a5x] Ask your TA or instructor which one they expect. In this video, we use option A.

[a5d] Picture the week as a ring, like the clock from video one point four. Seven days, numbered one to seven, and after Sunday it goes round to Monday again.

[a5e] Say today is Monday, day one, and we jump fifty four days. Every seven days brings us back to Monday. Fifty four floor divided by seven is seven: seven full weeks, back to Monday.

[a5f] Fifty four mod seven is five: five extra days. Tuesday, Wednesday, Thursday, Friday, Saturday. Day six.

[a5g] Steps two and three. Get today and the number of days, work out the new day, print it. Input, process, output. And going round the week is the Remainder tricks pattern. The card's weekday line is: today plus days, in brackets, mod seven.

[a5h] Steps four and five: plan, and build. Two inputs, with int. Then the card's formula, stored in later. And the print.

[a5i] Run it with Monday, day one, and fifty four days.

[a5j] It will be sixth day of the week after fifty four days from today. Saturday. That matches the ring. Are we done?

[a5k] Step six says: check, with more than one example. Try the edges. What about a day that lands on Sunday? Today is Tuesday, day two, and again fifty four days. Seven weeks, plus five days, from Tuesday: Wednesday, Thursday, Friday, Saturday, Sunday. If Sunday is day seven, we expect seven.

[a5l] Day zero. If Sunday is day seven, there is no day zero.

[b5a] Bug hunt. Let's dry run the formula by hand, on paper. Today is two, days is fifty four.

[b5b] Two plus fifty four is fifty six. Fifty six mod seven: fifty six is exactly eight weeks, so nothing is left over. Zero. Sunday comes out as zero.

[b5c] Mod seven always gives an answer from zero to six. It can never give seven.

[b5o1] So is zero wrong? Look at the sheet again. It says one means Monday, but it never says which number Sunday gets.

[b5o2] Option A: Sunday is seven, so the days run from one to seven. Then zero is a bug, and the formula needs a fix. Option B: Sunday is zero, so the days run from zero to six. Then the card's formula already works, and this run prints zero t h day of the week.

[b5o3] Ask your TA or instructor which numbering they expect. In this video, we use option A, so let's fix it.

[b5d] The fix has three small steps. First, take one off today. Monday becomes zero, Tuesday becomes one, and so on, up to Sunday, which becomes six. Now the days are numbered zero to six, just like in video one point four.

[b5e] Second, add the days, and take mod seven, exactly as the card does. The answer is from zero to six.

[b5f] Third, add one back, to return to the lab's numbering. Zero becomes one, Monday, and six becomes seven, Sunday. So the answer is from one to seven again.

[b5g] In one line: later gets, open bracket, today minus one plus days, close bracket, mod seven, plus one. The brackets matter: mod goes before plus and minus, so the brackets make Python finish the sum first.

[b5h] Check by hand. Tuesday: two minus one plus fifty four is fifty five. Fifty five mod seven is six. Plus one: seven. Sunday.

[b5i] And Monday: one minus one plus fifty four is fifty four. Mod seven is five. Plus one: six. Still Saturday.

[a5m] Now the full check, in the program. Today two, fifty four days.

[a5c1] Line forty. The user types two, for Tuesday. int stores it in today.

[a5c2] Line forty one. Fifty four goes into days.

[a5c3] Line forty three. Inside the brackets: two minus one plus fifty four, fifty five. Mod seven: six. Plus one: seven.

[a5c4] Line forty five. It will be seventh day of the week after fifty four days from today. Sunday. Correct.

[a5n] Assignment five is done. And this is why step six asks you to test more than the first example.

[pma] Last task: the profit margin analyzer. Step one: understand. The program asks for the selling price, then the cost price.

[pmb] It works out the profit, which is the selling price minus the cost price. And the profit margin, as a percentage of the selling price. Then it shows all four values, with labels.

[pmc] There's no sample output on the sheet, so we choose labels in the same style as the invoice in Lab 9. Any clear labels are fine. If you're unsure, ask your TA.

[pmd] By hand first. A shop sells a bag for five hundred rupees. It cost the shop four hundred. The profit is one hundred.

[pme] As a percentage of the selling price: one hundred out of five hundred. Divide by the selling price, then multiply by a hundred. Twenty percent.

[pmf] Steps two and three. Get two prices, work out the profit and the margin, print four lines. Input, process, output, and two formulas from words.

[pmg] Steps four and five: plan and build. Two inputs with int, for whole rupees. If your prices can have paisa, use float instead. profit is selling price minus cost price. margin is profit divided by selling price, times a hundred.

[pmh] And four print lines. The margin line ends with a percent sign, joined on as a string. Inside quotes, the percent sign is just a character to print. It isn't mod.

[pmi] Step six: check, with five hundred and four hundred.

[pmc1] Line fifty. The user types five hundred: the selling price.

[pmc2] Line fifty one. Four hundred: the cost price.

[pmc3] Line fifty three. profit gets five hundred minus four hundred: one hundred.

[pmc4] Line fifty four. Divide and multiply are worked out left to right. One hundred divided by five hundred is zero point two. Times a hundred: twenty point zero. A float, because of the division.

[pmc5] Line fifty six. Selling Price equals R s dot five hundred.

[pmc6] Line fifty seven. Cost Price equals R s dot four hundred.

[pmc7] Line fifty eight. Profit equals R s dot one hundred.

[pmc8] Line fifty nine. Profit Margin equals twenty point zero percent. The point zero is just how Python shows a float. Twenty, as we worked out by hand.

[bpa] Last bug hunt. This version runs, and prints a margin. Let's run it with five hundred and four hundred.

[bpb] Twenty five percent. Our hand working said twenty. No error message, so we compare with the hand working, and look at the margin line.

[bpc] It divides by the cost price, not the selling price. The sheet says: as a percentage of the selling price. One hundred out of four hundred is twenty five percent. That's a real number in business, but it isn't the one the task asks for.

[bpd] The fix: divide by selling price. Twenty point zero percent again.

[rc1] Let's recap Lab 9A. One file, with a heading for each problem, and three quotes to switch off the ones you've finished while you work. Before you submit, remove them all, so every problem runs.

[rc2] When a value can't come from the user, like the current year or the exchange rate, store it in a variable at the top, so it's easy to change.

[rc3] A long message can be built in pieces, each in its own variable, then joined in one print.

[rc4] round gives the nearest whole rupee, and an exact half goes to the even neighbour.

[rc5] For days numbered one to seven: today minus one plus days, in brackets, mod seven, plus one.

[rc6] Margin is the profit divided by the selling price, times a hundred. And always test more than one example.

[rc6b] And when the sheet can be read in more than one way, know the options, then ask your TA or instructor.

[rc7] That's the end of unit one. Next: unit two, comparisons, if and else.

## Part 3. Pattern cards, as drawn in the videos

A pattern card names a reusable way of solving a common problem: the name, the idea in one line, and a code skeleton with blanks (___). The full library (including patterns for later units) is in the plan, Part 1.

### Pattern card: Remainder tricks (first shown in video 1.4)
Idea: // counts the full groups;  % gives what's left over
```python
boxes = ___ // ___       # full groups
left_over = ___ % ___    # what's left over
day = (___ + ___) % 7    # wrap round the week
odd_even = ___ % 2       # 0: even, 1: odd
```
Used in: S2 Lab 9 calculator  ·  S2 Lab 9A weekdays  ·  odd and even (unit 4)

### Pattern card: Input → process → output (first shown in video 1.7)
Idea: Get the values, calculate, show the result
```python
___ = int(input('___'))
___ = ___ + ___
print('___' + str(___))
```
Used in: Lab 8 T2 · S2 Lab 9 calculator & invoice · most Unit 1 tasks

### Pattern card: Formula from words (first shown in video 1.8)
Idea: Turn the words into a line of code, and check it by hand
```python
# 1. by hand:  ___
# 2. in code:
___ = ___ * ___
# 3. run it: same answer?
```
Used in: invoice, discounts, profit margin, currency

## Part 4. Lab sheets, word for word

These are past labs, used in this course as practice. The text is copied from the sheets exactly, including their typos and spacing. lab key → sheet:
- lab10: S1_Lab_10_Wk112_R1
- lab11: S1_Lab_11_Wk13_R1
- lab12: S1_Lab_12_Wk14_R1
- lab13: S1_Lab_13_Wk16_R1
- lab8: S1_Lab_8_Wk10
- lab9: S1_Lab_9_Wk11
- s2-lab10: S2_Lab10_Conditions_Loops_2
- s2-lab11: S2_Lab11_Applications_Automated_Checking_3
- s2-lab9a: S2_Lab9A_Python_II_1
- s2-lab9: S2_Lab9_Python_I_Automated_Checking_1

### Lab sheet lab10 (S1_Lab_10_Wk112_R1)
```text
DISC 112: Lab 10
Section 1-2 (Fri 9:30 am – 12:20 pm)
Date: Friday, April 10, 2026

Follow the instructions in the given order to complete the assignment:
Go to the Documents folder and create a new folder within it named ‘DISC112 Labs’. 
Download the lab file(s) from LMS and save them in this folder. When creating the python file, name it after the current lab number and your roll number (e.g. L10-2029-11-001).
Once all lab tasks for the day are completed, submit your python (py) file(s) on LMS in the corresponding lab folder. 
As a precautionary measure, you may also save a copy of the file in Dropbox on LMS. Normally we will not view this file unless the instructor deems otherwise.

Important:
For this lab, you are to write code the way you were taught in class and not in other alternative forms. Full marks will only be given if you have followed the approaches and syntax options practiced in class. 
Using or opening any other interpreters/editors such as VS Code, Jupyter or any other application apart from Python IDLE, will result in an automatic DC. 
Using generative AI tool in any shape or form will also be considered as cheating and will result in an immediate DC as well. 
Accessing any other files and folders on the computer or on LMS or any other website is also strictly not allowed. 

Assignment Tasks (45 Marks)
Please make sure to write proper messages/prompts when asking input from the user or displaying other messages to them. Also make sure to name your variables appropriately. Marks may be deducted if proper and appropriate messages or variable names are not used.

Task 1: Random Order Simulation [7]
Create a for loop that simulates receiving 15 orders. For each order, assign a random quantity between 1 and 10 (using randint() by importing the random library). 
If any order is more than 8 units, display: "High Volume Order: Attention Needed"
At the end, print the total number of items ordered

Task 2: Name the City [12]
Write a program that accepts a city name from the user and displays the monument in that city as given below. [7]

City
Monument
Lahore
Badshahi mosque
Karachi
Mazar Quaid e Azam
Islamabad
Shah Faisal Mosque

Tip: Use the lower() method with input function to keep input from user in lower case. This will help in covering for different cases in your code. So if the user enters Lahore, lahore, LAHORE, lAHore, it will convert all of them to lahore. 
Use a while loop to run the code. The condition should be such that only when the user writes ‘Quit’ do you exit the loop. Otherwise, keep running the program. 
If they enter a city name not in the list, respond with a prompt, ‘Monument information not available for this city’

Task 3: Sales Simulation [6]
Using randint(), simulate daily sales for a single product until total sales cross 500 units. Sales per day can range from 20 to 50 units. Display daily sales using a while loop and count how many days it took. Once done print the Total days at the end as well.

Task 4: Compliance Check Logger [6]
Use a for loop to ask the user for 9 compliance audit scores (0–160). For each, print "Alert" if less than 85, otherwise print "Satisfactory" using an if statement inside a for loop.

Task 5: List and Loops [6]
Write a function to accept 10 numbers from the user. If the number enter is odd, add it to the list oddLst. If even, then add to evenLst. Then display the lists.
Initialize the list variables like this -> e.g.  list1 = [] (empty square brackets)
Also to add an item to the list use the append method -> e.g. list1.append(x). This is also a way to add items to a list.

Task 6: Service Review Categorizer [8]
Use a for loop and if/elif/else statements to solve this problem. Ask for service ratings (0–10) for 5 departments. Print category based on the following:
9–10: "Excellent"
6–8: "Good"
0–5: "Needs Improvement"
```

### Lab sheet lab11 (S1_Lab_11_Wk13_R1)
```text
DISC 112: Lab 11
Section 1-2 (Fri 9:30 am – 12:20 pm)
Date: Friday, April 17, 2026

Follow the instructions in the given order to complete the assignment:
Go to the Documents folder and create a new folder within it named ‘DISC112 Labs’. 
Download the lab file(s) from LMS and save them in this folder. When creating the python file, name it after the current lab number and your roll number 
(e.g. L11-2029-11-001).
Once all lab tasks for the day are completed, submit your python (py) file(s) on LMS in the corresponding lab folder. 
As a precautionary measure, you may also save a copy of the file in Dropbox on LMS. Normally we will not view this file unless the instructor deems otherwise.

Important:
For this lab, you are to write code the way you were taught in class and not in other alternative forms. Full marks will only be given if you have followed the approaches and syntax options practiced in class. 
Using or opening any other interpreters/editors such as VS Code, Jupyter or any other application apart from Python IDLE, will result in an automatic DC. 
Using generative AI tool in any shape or form will also be considered as cheating and will result in an immediate DC as well. 
Accessing any other files and folders on the computer or on LMS or any other website is also strictly not allowed. 

Assignment Tasks (50 Marks)
Please make sure to write proper messages/prompts when asking input from the user or displaying other messages to them. Also make sure to name your variables appropriately. Marks may be deducted if proper and appropriate messages or variable names are not used.

E-commerce Order Processing & Pricing
You are working as a junior analyst in an e-commerce company that processes customer orders daily. Your task is to build small functional components of an order processing system, including calculating order values, applying discounts, and generating a final summary. This lab will help you understand how functions can be used to organize code and manage data efficiently.

Imp Note: for each question below you are to define functions and then call them. When commenting out code and going from one task to another, leave the function definition uncommented and go to the next task. This is because some questions will use/call the functions you created in previous tasks:

#task1
def function1():
….
‘’’
num1= input(‘Enter num: ‘)
function1(num1)
‘’’
#task2
def function2():
….
‘’’
function2(204)
‘’’

Task 1: Basic Function Creation and Calling [6]
Write a function called display_store_message() that prints:
“Welcome to the Online Store”
Requirements:
Define the function [2] 
Call the function [2] 
Use proper print message [2]

Task 2: Function with Parameters [8]
Create a function called calculate_total_price() that:
takes unit price and quantity as parameters 
calculates total price 
prints the result 

Requirements:
Define function with parameters [2] 
Correct calculation [2] 
Proper print message [2] 
Call function with user input. Pass those user inputs as arguments to the function. [2] 

Task 3: Function with Return Value [10]
Create a function called apply_discount() that:
takes total price as input 
applies discount: 
≥ 10,000 → 20% 
5,000–9,999 → 10% 
otherwise → no discount 
returns final price 
Then:
Call this function from main code. Pass it a hardcoded price as an argument, in this instance. 
Print final price outside the function 

Requirements:
Correct logic [4] 
Proper use of return [2] 
Function call and output [2] 
Clear messages [2] 
Task 4: Function Calling Another Function [10]
Now build a system using two functions:
Step 1:
Use your previous function:
calculate_total_price() 
Step 2:
Use your previous function:
apply_discount() 
Step 3:
Create a new function: process_order() that:
asks user for price and quantity 
calls calculate_total_price() <- for this you will have to create a second version of this function with a slight tweak to the original. Just mark it as #version2 and use that one. The original can be commented out in #task2
passes result to apply_discount() 
prints final amount 

Requirements:
Proper function calls [4] 
Correct flow of data [3] 
Output clarity [3] 

Task 5: Local vs Global Variables [6]
Create a global variable:
tax_rate = 0.05
Then create a function:
calculate_tax(amount)
calculates tax using global variable 
prints tax amount 
Requirements:
Correct use of global variable [2] 
Function definition [2] 
Correct output [2] 

Task 6: Scope Challenge (Important Concept) [5]
Write the following code:
def test_scope():    x = 10test_scope()print(x)

Questions:
What happens when you run this code? [2] 
Why does this happen? [3] 

Write your answer as a comment in your code.

Task 7: Integrated Mini-System (Stretch Task) [5]
Create a function: order_summary()

This function should:
call: 
calculate_total_price() 
apply_discount() 
calculate_tax() 
display: 
----- Order Summary -----Total Price: ______Discounted Price: ______Tax: ______Final Amount: ______

Requirements:
Proper function chaining [3] 
Clean output format [2]
```

### Lab sheet lab12 (S1_Lab_12_Wk14_R1)
```text
DISC 112: Lab 12
Section 1-2 (Fri 9:30 am – 12:20 pm)
Date: Friday, April 24, 2026

Follow the instructions in the given order to complete the assignment:
Go to the Documents folder and create a new folder within it named ‘DISC112 Labs’. 
Download the lab file(s) from LMS and save them in this folder. When creating the python file, name it after the current lab number and your roll number 
(e.g. L12-2029-11-001).
Once all lab tasks for the day are completed, submit your python (py) file(s) on LMS in the corresponding lab folder. 
As a precautionary measure, you may also save a copy of the file in Dropbox on LMS. Normally we will not view this file unless the instructor deems otherwise.

Important:
For this lab, you are to write code the way you were taught in class and not in other alternative forms. Full marks will only be given if you have followed the approaches and syntax options practiced in class. 
Using or opening any other interpreters/editors such as VS Code, Jupyter or any other application apart from Python IDLE, will result in an automatic DC. 
Using generative AI tool in any shape or form will also be considered as cheating and will result in an immediate DC as well. 
Accessing any other files and folders on the computer or on LMS or any other website is also strictly not allowed. 

Assignment Tasks (60 Marks)
Please make sure to write proper messages/prompts when asking input from the user or displaying other messages to them. Also make sure to name your variables appropriately. Marks may be deducted if proper and appropriate messages or variable names are not used.

Imp Notes: for each question below you are to define functions and then call them. When commenting out code and going from one task to another, leave the function definition uncommented and go to the next task. This is because some questions will use/call the functions you created in previous tasks:

def function_Task1():
….

def function_Task2():
….

#task1
‘’’
num1= input(‘Enter num: ‘)
function1(num1)
‘’’

#task2
‘’’
function2(204)
‘’’

From this lab onward, all major logic must be written inside functions. Writing code outside functions (except function calls) may result in partial marks.

E-commerce Order Analytics System
You are working as a junior analyst in an e-commerce company. Your task is to build a small analytics system that processes order data, generates insights, and produces a structured report. This lab will require you to use functions, lists, loops, and conditional logic together.

Task 1: Collecting Order Data [8]
Write a function called collect_orders() that collects order values from the user and stores them in a list.
For this task:
Ask the user how many orders they want to enter. [1] 
Create an empty list. [1] 
Use a loop to take input for each order value. [2] 
Append each value to the list. [2] 
Return and print the completed list. [2] 

Imp: for task 2-4, use the list returned from task 1 as argument. 

Task 2: Order Analysis (Total and Average) [8]
Write a function called analyze_orders(order_list) that calculates key metrics.
For this task:
Take the list as a parameter. [1] 
Calculate total order value. [2] 
Calculate average order value. [2] 
Return both values (total and average) from the function.(Instructor will demonstrate how multiple values can be returned.)[2]
Print results clearly after function is called. [1] 

Task 3: Order Classification [10]
Write a function called classify_orders(order_list).
For this task:
Take the list as parameter. [1] 
Create two new lists: 
high_value_orders 
low_value_orders [2] 
Use a loop and conditions: 
≥ 10000 → high value 
otherwise → low value [3] 
Append values into appropriate lists. [2] 
Return and print both lists. [2] 

Task 4: Advanced List Operations [14]
Write a function called modify_orders(order_list).
For this task:
Sort and print the list in ascending order. [1] 
Sort the list in descending order using sort(reverse=True). Print the list. [1] 
Display the largest and smallest order using indexing (including negative index). [2] 
Check if a value entered by user exists in list using in. [2] 
Also, if value doesn’t exist in the list, ask user if they wish to add the value to the list (‘y/n’) and do accordingly.[2]
Also, If value exists in list, ask user if they wish to remove the value from the list and then do accordingly.[2]
Use enumerate() to display index and value of each order. [2]
Shuffle and print the list using random.shuffle(). [2] 

Task 5: Mini Game / Pattern System [12]
Now we shift to a creative but structured problem.

Write a function called build_pattern().
For this task:
Ask the user for a number. [1] 
Create and print a pattern using loops such as: [2]
**********
Then create and print a reverse pattern: [2]
**********
Then modify your code to store each row in a list instead of printing directly (comment out the print statement). [2] 
Use a while loop to print all rows from the list. [2] 
Display total number of rows generated. [1] 
Add a message at the end (e.g. “Pattern Complete!”). [2]

Task 6: Category-wise Sales Matrix (Nested Loops) [8]
Write a function called calculate_total() that calculates total sales of each category and displays the output. 

For this task:
Copy the list and comments below to your python file: You are given sales data for different product categories across multiple days. [1]

#Each item represents sales of one category over 3 days.
sales = [[12000, 15000, 10000],[8000, 9500, 7000],[5000, 6500, 7200]]

Calculate total sales for each category using nested loops [2] and store the totals in a new list[3] 
Display the totals of the categories with a similar output as shown below [2] 
Total sales Category 1 : 37000
Total sales Category 2 : 24500
Total sales Category 3 : 18700
```

### Lab sheet lab13 (S1_Lab_13_Wk16_R1)
```text
DISC 112: Lab 13
Section 1&2 (9:30 am - 12:20 pm)
Date: Wednesday, May 6, 2026
Follow the instructions in the given order to complete the assignment:
Go to the Documents folder and create a new folder within it named ‘DISC112 Labs’. 
Download the lab file(s) from LMS and save them in this folder. When creating the python file, name it after the current lab number and your roll number 
(e.g. L13-2029-11-001).
Once all lab tasks for the day are completed, submit your python (py) file(s) on LMS in the corresponding lab folder. 
As a precautionary measure, you may also save a copy of the file in Dropbox on LMS. Normally we will not view this file unless the instructor deems otherwise.

Important:
For this lab, you are to write code the way you were taught in class and not in other alternative forms. Full marks will only be given if you have followed the approaches and syntax options practiced in class. 
Using or opening any other interpreters/editors such as VS Code, Jupyter or any other application apart from Python IDLE, will result in an automatic DC. 
Using generative AI tool in any shape or form will also be considered as cheating and will result in an immediate DC as well. 
Accessing any other files and folders on the computer or on LMS or any other website is also strictly not allowed. 

Assignment Tasks (61 Marks)
Important: To attain full marks, for each question/sub question, please print appropriate messages and make everything neat and proper to the best of your ability. 

Excel Q1 – Product Profit and Inventory Analysis [16 Marks]
You are assisting the inventory planning team at a consumer electronics company. The company wants to assess profitability and identify underperforming products in the inventory.

Tasks: (use the sheets ‘Product Data’ and ‘Category Priority’)
Calculate Total Revenue → Formula: Selling Price × Quantity Sold [1]
Calculate Profit per Unit → Formula: Selling Price - Cost Price [1]
Calculate Total Profit → Formula: Profit per Unit × Quantity Sold [1]
Use XLOOKUP to display the Total Profit for a selected product entered in cell O2 [2]
→ Example cell for input: O2; result in O3
Apply Conditional Formatting to highlight products with:    → Negative profits (fill color: red) [1]    → Low stock (Units in Stock < 10; fill color: yellow) [1]
Advanced:    → Create a formula to flag products with Profit Margin < 10% as “Low Margin” [3]    → Formula: (Profit per Unit ÷ Selling Price)
Advanced:    → Use VLOOKUP to retrieve the Category Priority for each product from a separate table in sheet ‘category priority’ [2]    → In another column, with IF flag products for review if: [4]   • Priority is High    • AND Total Profit is less than 500→Label such products as "Review Urgently", others as "OK"

Excel Q2 – Department Budget Summary [9 Marks]
You are part of the finance team analyzing monthly department-wise spending. Your manager wants a clear summary that shows overall expenditure and highlights trends across departments.

Tasks: (use sheet ‘Budget’)
Create a Pivot Table [3]
Rows: Department
Values:
Sum of Amount Spent
Average of Amount Spent
Create a Combo Chart [4]
Column: Total Spend (Sum of Amount Spent)
Line: Average Spend (Average of Amount Spent)
Add proper chart titles, axis labels, and formatting
Apply a Slicer [2]
Use a slicer to filter the data by Quarter

Excel Q3 – Profitability Forecast with Variable Costs [13 Marks]
You are part of the financial analysis team for a manufacturing firm evaluating different pricing and cost strategies. Your supervisor wants to assess how changing unit price, variable cost, and marketing spend affects overall net profit.

Net Profit = (Unit Price - Variable Cost) × Units Sold - Marketing Spend
Tasks: (use a new sheet for this)
Set up a Net Profit formula using the variables above in sheet ‘SM’. [1]
Use Scenario Manager to define and analyze the following scenarios:
Optimistic Case: [2]
Unit Price = $30
Variable Cost = $12
Marketing Spend = $50,000
Base Case: [2]
Unit Price = $25
Variable Cost = $15
Marketing Spend = $70,000
Pessimistic Case: [2]
Unit Price = $20
Variable Cost = $18
Marketing Spend = $90,000

Create a summary report from the Scenario Manager comparing the net profits for all three scenarios. [2]
Add a Data Table to analyze Net Profit for a range of Unit Prices ($20 to $35) across different Units Sold (from 8,000 to 15,000). [4]

Python Q1 – Nutrition Label Analyzer [23 Marks]
You’re part of a startup that is developing an app for users to scan food products and analyze their nutritional contents. Your team wants a prototype that evaluates nutritional balance based on calories, protein, and fat.

Tasks:
Write a function that does all of the following: (Read all parts first and then determine how to set up your code)
Asks the user how many products they want to scan (e.g., 4). [1]
For each product, take the following input and store in separate lists for each: [4+4]
Product name
Calories (int)
Protein (grams) (int)
Fat (grams) (int)
For each product: (store the info in a list called flag)[6]
If calories > 500 → flag as "High Calorie"
If protein >= 10 and fat <= 15 → flag as "Healthy"
Otherwise → "Average"
Once done with the above: 
Print a formatted nutrition report [6]
Show total and average calories across all products [2]

Sample output: 
--------------------Nutrition Report
---------------------
Product Name: P3
Calories: 1000
Proteins: 405
Fats: 400
Flag: High Calorie

Product Name: P3
Calories: 1000
Proteins: 405
Fats: 400
Flag: High Calorie

Product Name: P3
Calories: 1000
Proteins: 405
Fats: 400
Flag: High Calorie

Total Calories: 1760
Average Calories: 586.66
```

### Lab sheet lab8 (S1_Lab_8_Wk10)
```text
DISC 112: Lab 8
Section 1-4 (Fri 10:00 am – Sat 7:00 pm)
Date: Friday, March 27, 2026

Follow the instructions in the given order to complete the assignment:
Go to the Documents folder and create a new folder within it named ‘DISC112 Labs’. 
Download the lab file(s) from LMS and save them in this folder. When creating the python file, name it after the current lab number and your roll number (e.g. L8-2029-11-001).
Once all lab tasks for the day are completed, submit your python (py) file(s) on LMS in the corresponding lab folder. 
As a precautionary measure, you may also save a copy of the file in Dropbox on LMS. Normally we will not view this file unless the instructor deems otherwise.

For this lab, you are to write code the way you were taught in class and not in other alternative forms. Full marks will only be given if you have followed the approaches and syntax options practiced in class. 
e.g. for output we used – print(‘Hello’ +  myName). If you write it using alternative syntax options such as – print(f  “Hello {myName}”) or print(‘Hello’, myName) etc, you will receive partial marks only (1/3 of full marks).   

Introduction: Welcome to your first Python programming lab! In this lab, you'll experience how programming works.
Software: We'll be using IDLE, a Python development environment, to write and run our code.

Assignment Tasks (46 Marks)
For each of the questions below, you will likely have to ask the user for some input and store them in variables, then apply other actions to them and perhaps display some output. Please make sure to write proper messages/prompts when asking input from the user or displaying other messages to them. Also make sure to name your variables appropriately. Marks may be deducted if proper and appropriate messages or variable names are not used.

Task 1: User Input and Output [8]
Write a program that asks the user for their name and LUMS ID and then print this information with appropriate messages.
Use the print() function to ask the user for their name. [1]
Use the input() function to get input from the user and place it in a variable with an appropriate name. [2]
Remember: Variable names must obey the following three rules:
• It can be only one word with no spaces.
• It can use only letters, numbers, and the underscore (_) character.
• It can’t begin with a number.
Use the print() function to ask the user for their LUMS ID. [1]
Use the input() function to the ID and place it in a variable with an appropriate and meaningful name. [2]
Once you have both the name and ID concatenate the two and display to user as follows: [2]
‘Your name is X and your ID is Y’
__________________________________________________________________________________________________
Important note:
Once you are done with Task 1, and want to go to Task 2, you can temporarily comment out code for Task 1 by placing it in between 3 single quotes as follows: 
‘’’
# Task 1
Block of code
Block of code
‘’’    <- this will comment out the code temporarily so you may work on the next task
#Task 2
Block of code
Block of code
When you go to the next task, you can comment out each previous task in the same way. When checking we will uncomment the task to run them. 
______________________________________________________________________________________________________

Task 2: Data Types and Variables [10]
Write a Python program that takes 3 numbers from the user and prints their total.  
For this task you will create three separate variables to store the 3 numbers. Name them appropriately. Initialize the variables with the value 0. [3]
Use the input() function to get the 3 numbers separately from the user one by one and save them into the different variables. Use appropriate prompts/messages to ask the user to enter each number. (e.g. ‘Enter first number: ’ etc). [3] 
Don’t forget the input() function returns input in the form of string value. In order to add the numbers, you will first have to convert them into integers using the int() function (like we did in class in one of the examples)
You will then add the numbers using the arithmetic operators for adding (+) numbers and print() the output to the user with appropriate messages (e.g. ‘The sum of the numbers is : ‘ ). [2]
At the end, print the 3 numbers in a final message to the user by concatenating them together, with appropriate spaces. [2]

Task 3: Conditional Statement [8]
Now let’s make things a little more interesting. Write a Python program to check if a company's ad budget qualifies as high, medium, or low:
High: More than $50,000 
Medium: $20,000 to $50,000
Low: Less than $20,000

For this task:
You will use if, elif, and else statements to solve the problem.
First, ask the user to give you the budget. Store this value in a variable as a float (not integer).  Hint: use the float() function to convert the string value returned from input() function into data type float. [2]
Then use the if-elif-else conditions along with comparison operators etc to create the appropriate logic and display messages accordingly. [2+2+2] . You just need to display whether the entered budget is ‘High’, ‘Medium’ or ‘Low’. Use comparison operators where needed. 

Task 4: Days of the week with conditions [9]
Now that you have some practice with if-elif-else, let’s expand on it some more. Write a program to accept a number from 1 to 7 and display name of the day like 1 for Sunday, 2 for Monday, etc. Do this for all 7 days.

For this task:
Use if, elif, and else statements to solve the problem. However, this time you will have multiple elif statements in between. 
Take input from the user as a number. Make sure to use appropriate prompts [1]. Ofcourse you will store that number in a variable. 
Then use if-elif-else statements to cover for all 7 days and display appropriate messages with each option. [7]
The else statement should cover for the case when the user enters a number that is not 1-7 and display the message ‘You did not enter a number between 1-7’. [1]

Task 5: Discount Calculation [11]
A digital marketing agency offers clients the following discount based on their total ad spend:
If the spend is $10,000 or more, they get a 25% discount [3]
If the spend is between $5,000 and $9,999, they get a 15% discount [3]
If the spend is between $2,000 and $4,999, they get a 10% discount [3]
Otherwise, there is no discount [2]

Write a Python program that takes the total ad spend as input, applies the correct discount, and prints the final amount after discount. Again you will be using if-elif-else statements and comparison operators in the code.
```

### Lab sheet lab9 (S1_Lab_9_Wk11)
```text
DISC 112: Lab 9
Section 1-4 (Fri 9:00 am – Sat 7:00 pm)
Date: Friday, April 3, 2026

Follow the instructions in the given order to complete the assignment:
Go to the Documents folder and create a new folder within it named ‘DISC112 Labs’. 
Download the lab file(s) from LMS and save them in this folder. When creating the python file, name it after the current lab number and your roll number (e.g. L9-2029-11-001).
Once all lab tasks for the day are completed, submit your python (py) file(s) on LMS in the corresponding lab folder. 
As a precautionary measure, you may also save a copy of the file in Dropbox on LMS. Normally we will not view this file unless the instructor deems otherwise.

For this lab, you are to write code the way you were taught in class and not in other alternative forms. Full marks will only be given if you have followed the approaches and syntax options practiced in class. 
e.g. for output we used – print(‘Hello’ +  myName). If you write it using alternative syntax options such as – print(f  “Hello {myName}”) or print(‘Hello’, myName) etc, you will receive partial marks only (1/3 of full marks).   

Software: We'll be using IDLE, a Python development environment, to write and run our code.

Assignment Tasks (43 Marks)
Please make sure to write proper messages/prompts when asking input from the user or displaying other messages to them. Also make sure to name your variables appropriately. Marks may be deducted if proper and appropriate messages or variable names are not used.

Task 1: While loops and if statements. Lead Scoring System [6]: Use a while loop [2] and if/elif/else statements to solve this problem. Ask the user to input a score 10 times (for 10 different leads). For each score apply the following criteria: 
When score is
80 and above, display ‘Hot lead’ [1]
Between 50 and 80 (80 not included), display ‘Warm Lead’ [2]
Less than 50, display the message ‘Cold Lead’ [1]
________________________________________________________________________________________________________
To add a new line: 
Use the escape character  ‘\n’  with the prompt in the input() function to help add a new line. E.g. name = input(‘What is your name? \n’ ) <- this will print ‘What is your name?’ in one line and then take user input in the next line. 
________________________________________________________________________________________________________ 
Sample output: 
Enter score 1
10
Cold Lead
Enter score 2
40
Cold Lead
.
.
.
Enter a score 9
67
Warm Lead
Enter score 10
99
Hot Lead
Thank you

Task 2: Doing more with the variables and logic with loops. Campaign Budget Allocation [12]: Ask the user how many campaigns they want to enter. Then for each campaign, input the campaign name and budget. After the loop, display: 
The total budget
The campaign name with the highest budget

For this task:
First ask the user for the number of campaigns. [1]
Then create your while loop with that number as for number of loops to make. [2]
Within the loop, ask for campaign name and budget. [2]
Use a third variable to store the total budget for all campaigns combined and display that total after the loop is completed. [3]
Also, use additional variables and if statements to build logic that will help determine out of all campaigns which one had max budget and display the name and budget of that campaign when done with the loop. [4]

Sample output: 
Number of campaigns: 3
Campaign name: A
Budget: 10000
Campaign name: B
Budget: 300
Campaign name: C
Budget: 25000
Total budget: $35300
Highest budget: C with $25000

Task 3: Challenging logic creating with if statements. Product Approval Based on Category and Budget [11]
Ask the user for a product category ('A', 'B', or 'C') [1] and its budget [1]. Use nested if statements to determine if the product is approved: (there are no loops in this question)
If category is 'A': [1]
Approve if budget >= 10000, otherwise not approved. [2]
If category is 'B': [1]
Approve if budget >= 7000, otherwise not approved. [2]
If category is 'C': [1]
Approve if budget >= 5000, otherwise not approved. [2]

Task 4: Regional Bonus Program Evaluation [8]
Use while loop [2] with if statements to solve this problem. A business is evaluating the performance of five regional offices. For each region, the manager inputs the name of the region and its reported profit. Based on this information:
If profit exceeds $100,000: [1]
If the region is 'North' or 'West', print "Bonus Approved" [2]
Otherwise, print "Review Required" [2]
If profit is $100,000 or less, print "No Bonus" [1]

Sample output: 
Enter region name: East
Enter profit: 50000
No Bonus
Enter region name: North
Enter profit: 670000
Bonus Approved
Enter region name: West
Enter profit: 100000
No Bonus
Enter region name: West
Enter profit: 500000
Bonus Approved
Enter region name: South
Enter profit: 500000
Review Required

Task 5: Product Launch Countdown [6]
Simulate a countdown using a while loop [2] from 10 to 1 and print "Launching product!" at the end. Add a small pause using time.sleep(1) between each second.
For this task:
At the very top of the editor file, write import time. This will enable you to use the time.sleep(1) function in your code. [2]
import time <- write it at the very top of your .py file
‘’’
# Task 1
Block of code
Block of code
‘’’    
Tip: In this loop instead of incrementing counter, you will be decrementing it instead. [2]
```

### Lab sheet s2-lab10 (S2_Lab10_Conditions_Loops_2)
```text
DISC 112 - Lab 10
 
Follow the instructions in the given order to complete the assignment:
Create a python file in python editor and name it like T1-L9-2027-11-001 where  T1 is the task number, L9 is the Lab number, followed by your roll number.
At the very top of the python file add comments using the # sign and enter information about you and your group partner. (Name, ID)

CREATE A SEPARATE FILE FOR EACH TASK AND UPLOAD IN SEPARATE QUESTIONS ON LMS.

Software: You are allowed to use IDLE and only that, to write and run our code.
Points to keep in mind: 
Use the relevant functions where required. 
As you keep writing code, you will see you can copy/paste previously written code, make slight edits to it where needed and speed up your code writing speed.
CREATE A SEPARATE FILE FOR EACH TASK AND UPLOAD IN SEPARATE QUESTIONS. 
Comment (#) your code with Question number before the start of each code.
Good programming practice dictates that you write code bit by bit and test run after each bit, to catch bugs as and when they occur. Print variables at every stage to confirm that they contain the values they’re supposed to contain. 

Python Lab Assignment - Business Applications
 Total Marks = 42

Discount Eligibility Checker: Write a Python program that determines if a customer qualifies for a discount based on their age and purchase amount.
Define variables for minimum age for discount and set it to 65 years and minimum purchase amount and set it to 100. [2]
Prompt the user to enter their age. [1]
Enter age: 
Prompt the user to enter their purchase amount. [1]
Enter amount:
Use an if statement to check if both conditions are met. [3]
(age and amount)
Display appropriate messages of whether customer qualifies for discount. [2]
- "Congratulations, you qualify for a discount"
 - "Sorry, you do not meet the criteria for a discount" 
Example Output:
Enter age:
25
Enter amount:
250
Congratulations, you qualify for a discount

SCM (Supply Chain Management): Inventory Management is one important feature of SCM. Write a Python program that keeps track of your products’ quantity in stock. (Assume you have only two items – Tshirts and Jeans)
Define variables for initial quantity of stocks for the two items and initialize them with values 300 and 400 respectively. [2]

Allow the user to select an item by entering 1 or 2 and then enter quantity sold. You may show a menu to the user for choosing an item to avoid spelling mistakes. [1]
- Prompt the user:
Enter choice:
1. T-Shirts
2. Jeans
- After which the user will either enter 1 or 2 to select the item in the next line
- Then prompt the user:
Enter quantity:
-take input on the next line
 
Use an if statement to check if the sold quantity is greater than the current stock. [4] 
Depending on the result, display the appropriate message indicating stock sufficiency or insufficiency. 
"Insufficient stock for Y! Only X units available." [2]
Make sure Y is either T-Shirts or Jeans and X is the quantity left behind
"Sale of Y successful! New stock level: X units". [3]
      Make sure Y is either T-Shirts or Jeans and X is the quantity left behind
In case it’s not an item from the two given [2]
“Invalid Product” 

Example Output:
Enter choice:
1. T-Shirts
2. Jeans
1
Enter quantity:
250
Sale of T-Shirts successful! New stock level: 50 units

Guess the Number Game: Make a game in which the computer thinks of a random number and the player guesses that number. 
Let the computer pick a random number between 1-100 and keep it secret from the player. [2]
Ask the player to guess that number. [1]
- Prompt should be:
“Your guess:”
Input should be taken from the next line
Display message if the player guessed correctly. [1]
“You guessed the number correctly”
Else display appropriate message if the guessed number is lower or higher than the secret number. [2]
“Your guess is higher than the secret number”
“Your guess is lower than the secret number”
Allow six guesses to the player (hint: repeat steps 2-4 in a loop until ??). [1]
If the 6th guess is wrong you lose.
Display guess attempt number each time the player guesses. [1]
-“Atempts left: X”
-This statement should be printed at the end of each attempt meaning the prompts from step 2-4 should be before!
Display “Better Luck Next Time” if the player fails to guess in six attempts along with the secret number. [1]
Example Output: (assuming secret number = 40)
Your guess:
20
Your guess is lower than the secret number
Attempts left: 5
Your guess: 
41
Your guess is higher than the secret number
Attempts left: 4
Your guess:
40
You guessed the number correctly

Fishing For Digits: Write a program that takes a number from user and prints quantity of each digit appearing in that number. [10]
Sample Input 
502250
Sample Output
Digit 0: 2 times
Digit 1: 0 times
Digit 2: 2 times
Digit 3: 0 times
Digit 4: 0 times
Digit 5: 2 times
Digit 6: 0 times
Digit 7: 0 times
Digit 8: 0 times
Digit 9: 0 times
```

### Lab sheet s2-lab11 (S2_Lab11_Applications_Automated_Checking_3)
```text
DISC 112: Lab 10

Follow the instructions in the given order to complete the assignment:
Create a python file in IDLE and name it after the Assignment number and your roll number (e.g. L10-2027-11-001).
At the very top of the python file add comments using the # sign and enter your Name and ID.
You are allowed to use IDLE and only that, to write and test our code.
Only your functions would be marked for functionality. Make sure you name them accurately, pass arguments in the exact same order and values are returned as instructed.
Use Main (area / function) to call / test your functions. It will be treated as rough work and won’t be marked. 
Good programming practice dictates that you write code bit by bit and test run after each bit, to catch bugs as and when they occur. Print variables at every stage to confirm that they contain the values they’re supposed to contain.
Alternatively, use “debugging” functionality to fix logical bugs. You are responsible for the quality of your work. 

Total: 30 Marks
Task 1 – Age Bracket (3 Marks):
Minor (0 – 17)
Adult (18 – 65)
Senior Citizen (65+)

Write a function “ageBracket” that takes an age in years and returns 1 if the age is less than 18, 2 if the age is between 18 and 65 (inclusive), 3 if the age is greater than 65. Negative ages should return 0.
Task 2 – Air Quality Index (4 Marks):
Negative error
0 – 50 ppmlow
51 – 100 ppm medium
100+ ppmhigh 

Develop a Python function “AQI” that analyzes air quality levels based on the concentration of pollutants. The function should take the concentration of a pollutant in the air as a parameter. Depending on the entered value, the function should classify the air quality into one of three categories: 'low', 'medium', or 'high'. If the concentration of pollutants is within the range of 0 to 50 parts per million (ppm), it should return 'low'. Concentrations between 51 and 100 ppm should return 'medium', while concentrations exceeding 100 ppm should return 'high'. A negative concentration value should return ‘error’. Inputs can have decimal point values such as 51.5.
Task 3 – Highest (3 Marks):
Write a function “highest” that takes five positive numerical values and returns the biggest value. 
Task 4 – Lowest (3 Marks):
Write a function “lowest” that takes five numerical values (less than 1000) and returns the lowest value. Can include negative numbers, no lower bound. 
Task 5 – Equals (3 Marks):
Write a function ‘equals’ that takes three integers as arguments, determines how many of them are equal to each other and returns 3, 2, or 0. 3 (if all integers are the same), 2 (if only two of them are equal to each other) or 0 (if all numbers are different).
You can test your code on the following test cases:
equals(10, 20, 10) returns 2
equals(10, 10, 20) returns 2
equals(10, 20, 20) returns 2
equals(20, 20, 20) returns 3
equals(21, 20, 22) returns 0
Task 6 – Factorial (3 Marks):
Write a function “factorial” that takes in a positive number and returns its factorial. E.g. factorial(5) returns 120. (5x4x3x2x1 = 120)
Task 7 – Prime Number (4 Marks):
Write a function “prime” that takes in a positive number and returns True if it’s a prime number and False otherwise. Prime Numbers are numbers which can only be divided by themselves and 1. E.g. 3, 5, 7, 11, 13, 17, 19, 23
Task 8 – ATM (7 Marks):
Clear or comment your main (area / function) by using triple quotes ‘’’ in the start and end of the main area only. Do not comment your functions. And write the following program in the main area. 
Develop a Python program for an ATM machine. Predefine the user’s account balance as Rs.20,500 and PIN as 0786.
The program should prompt the user to enter their PIN. If PIN is incorrect, prompt the user “Incorrect PIN” and ask for PIN again. If PIN is correct, the program should then offer a choice of operations: 1. Withdraw, 2. Deposit, or 3. Check Balance. Depending on the user's choice, the program should prompt for additional inputs (amount to withdraw/deposit). Check if the user's account balance is sufficient for withdrawal. Prompt the user “Insufficient Balance” if withdraw amount is greater than available balance. Display the final resulting balance after each withdrawal / deposit. Check balance should simply display the account’s balance. Amounts will always be integers.
After every transaction, ask the user whether he wants another transaction. Exit if no more transactions required.

You can test your code on the following test cases:
User enters incorrect PIN. (1 mark)
User enters the correct PIN. (1 mark)
Menu is displayed. (1 mark)
User Checks Balance. (1 mark)
User Withdraws 10,000, correct remaining Balance is displayed. (1 mark)
User Deposits 3,000, correct remaining Balance is displayed. (1 mark)
User Withdraws 30,000, “Insufficient Balance” is prompted. (1 mark)
```

### Lab sheet s2-lab9a (S2_Lab9A_Python_II_1)
```text
DISC 112 - Lab 10
 
Follow the instructions in the given order to complete the assignment:
Create a python file in python editor and name it after the Assignment number and your roll number (e.g. L10-2027-11-001).
At the very top of the python file add comments using the # sign and enter information about you and your group partner. (Name, ID)

Software: We'll be using IDLE, a Python development environment, to write and run our code.
Points to keep in mind: 
Use the relevant functions where required. 
As you keep writing code, you will see you can copy/paste previously written code, make slight edits to it where needed and speed up your code writing speed.
Write all your code in one file. Split the code by using comments (#) as a heading for each problem. 
When done with one problem, use triple quotes (‘’’) at start and end of that problem’s block of code to comment it out, temporarily, while you work on the next problem code. This will be useful when running the code so that all previous code does not run too.
Good programming practice dictates that you write code bit by bit and test run after each bit, to catch bugs as and when they occur. Print variables at every stage to confirm that they contain the values they’re supposed to contain. 

Python Lab Assignment - Business Applications
 Total Marks = 30

Assignment 1 – Konnichiwa 
Input firstName and secondName from user. [1]
Ask the user for language preference.
(to understand following example, assume user’s name is Suleman Dawood)
If user enters French, then print “Bonjour Suleman Dawood.” [1]
If user enters Spanish, then print “Hola Suleman Dawood.” [1]
If user enters Japanese, then print “Konnichiwa Suleman Dawood.” [1]
If user enters Arabic, then print “Marhaba Suleman Dawood.” [1]
If user prefers any other language other than these, then default with English “Welcome Suleman Dawood”. [1] 

Assignment 2 – Age Is Just A Number
Ask user for his birth year and any year in the future. [1]
Calculate user’s age today, assuming his birthday has passed this year. [1]
Calculate user’s age in the future, assuming his birthday would have passed in that year. [1]
E.g. Print “You are 23 years old now. You will be 75 years old in 2083” [1]
Calculate which year did the user became a toddler, child, teen, adult, middle aged and a senior citizen. [3]
Toddler1-5 years
Child5-12 years
Teen13-19 years
Adult20-35 years
Middle Age35-50 years
Senior50+ years
Print “You became a toddler in 20xx, child in 20xx, started teens in 20xx, turned adult in 20xx, will enter middle age in 20xx and a respected senior citizen in 20xx.” [1]

Assignment 3 – Times Tables
Input a number from user. E.g. 7
Write times tables of that number upto 7x10 in the following format. [5]
7 x 1 = 7
7 x 2 = 14

Assignment 4 – Currency Converter
The USD to PKR rate today is 277.19. Hard-code this rate in a variable.
Input $ from user and Output Rs. Amount rounded off to the nearest rupee. [4]

Assignment 5 – Weekdays
Ask the user what day of the week is it today? 1 means Monday, 2 means Tuesday, 5 means Friday etc.
Ask the user to enter any number of days. E.g. 54 [1]
Calculate which weekday would it be after 54 days from today. [4]
Output: “It will be xth day of the week after 54 days from today” [1]

Profit Margin Analyzer: Write a Python program that helps assess a product's profit margin.
Prompt the user to enter the selling price.
Prompt the user to enter the cost price.
Calculate the profit by subtracting the cost price from the selling price. [1] 
Calculate the profit margin as a percentage of the selling price. [2]
Display the entered selling price, cost price, calculated profit, and profit margin percentage with appropriate labels. [2]
```

### Lab sheet s2-lab9 (S2_Lab9_Python_I_Automated_Checking_1)
```text
DISC 112 - Lab 9
 
Follow the instructions in the given order to complete the assignment:
Create a python file in python editor and name it like T1-L9-2027-11-001) where  T1 is the task number, L9 is the Lab number, followed by your roll number.
At the very top of the python file add comments using the # sign and enter information about you and your group partner. (Name, ID)

CREATE A SEPARATE FILE FOR EACH TASK AND UPLOAD IN SEPARATE QUESTIONS ON LMS.

Introduction: Welcome to your first Python programming lab! In this lab, you'll experience how programming works.

Software: We'll be using IDLE, a Python development environment, to write and run our code.
Points to keep in mind: 
Use the relevant functions where required. 
As you keep writing code, you will see you can copy/paste previously written code, make slight edits to it where needed and speed up your code writing speed.
CREATE A SEPARATE FILE FOR EACH TASK AND UPLOAD IN SEPARATE QUESTIONS. 
Comment (#) your code with Question number before the start of each code. 
Good programming practice dictates that you write code bit by bit and test run after each bit, to catch bugs as and when they occur. Print variables at every stage to confirm that they contain the values they’re supposed to contain. 
Python Lab - Basics
 Total Marks = 30

String Concatenation: Write a Python program that takes in five words from the user and prints their concatenation.
Take five words from user and store them in separate variables [1]
For each word give the following prompt: “Enter Word:”
The input should be given in the next line
Repeat this five times
Concatenate all five words, with appropriate spaces and store it in a separate variable. [2]
Print the concatenated variable. [1]
Test Data: Test your program by entering the following words; 
Suleman, Dawood, School, of, Business
Salman, bin, Abdulaziz, Al, Saud

Simple Calculator: Write a Python program that imitates a calculator.
Take two numbers from user and store them separately. [1]
Enter the following prompts “First Number:”
Take the input on the next line for num 1
Enter the following prompts “Second Number:”
Take the input on the next line for num 2
Add both numbers and store them in a variable with a meaningful name. [1]
Subtract second number from first and store the difference in a variable with a meaningful name. [1]
Multiply both numbers and store the product in a variable with a meaningful name. [1]
Empower the first number with the second number, using exponent operator, and store the answer in a meaningful variable. [1]
Divide the first number with second number and store the answer in a variable with a meaningful name. [1]
Use integer division and modulus operator to divide first number with second number, store quotient and remainder separately. [2]
 Print all answers appropriately as below. [6]
Sample Input: 
First Number: 
9
Second Number: 
4
Sample Output:
The sum of 9 and 4 is 13
The difference of 9 and 4 is 5
The product of 9 and 4 is 36
9 raised to the power of 4 is 6561
9 divided by 4 is 2.25
Where quotient is 2 with a remainder of 1
Make sure your output matches the template exactly (watch out for spaces) !

 

Invoice Generator: Write a Python program that generates item invoice after taking cost, profit margin and applying sales tax.
Define and initialize a variable for the sales tax rate at 8%. [1]
Prompt the user to enter the item cost. [1]
“Item Cost:”
Take input on the next line
Prompt the user to enter his profit margin. [1]
“Profit Margin:”
Take input on the next line
Calculate item price by adding profit to cost. [1]
Calculate and store sales tax by multiplying price with tax rate [1] 
Calculate the bill amount customer has to pay after adding the sales tax to price. [2]
Display the entered price, calculated tax amount, and total cost with appropriate labels as below. [5]
Sample Input:
Item Cost: 
80
Profit Margin:
20
Sample Output:
Item Cost = Rs. 80
Profit Margin = Rs. 20
Item Price = Rs. 100
8% Sales Tax = Rs. 8
Total Invoice = Rs. 108
Make sure you follow the template exactly (watch out for spaces)!
```
