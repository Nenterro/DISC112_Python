# DISC 112 – Python Module: Video Course Plan

Book: *Automate the Boring Stuff with Python*, 2nd ed. (free at automatetheboringstuff.com) — Ch 1 Basics, Ch 2 Flow Control, Ch 3 Functions, Ch 4 Lists.

## Progress
Videos are built in the order students watch them. ✅ done · 🔧 needs revision · ⬜ not started

| Video | Status |
|---|---|
| 1.1 Your first program, IDLE & comments | ✅ reviewed (`videos/u1_01_first_program.py`, 9:41) |
| 1.2 Variables & the dry run | ✅ reviewed (`videos/u1_02_variables.py`, 12:53) |
| 1.3 Arithmetic & order of operations | ✅ reviewed (`videos/u1_03_arithmetic.py`, 13:12) |
| 1.4 More operators: // % ** round() | ✅ reviewed (`videos/u1_04_more_operators.py`, 12:20) |
| 1.5 Strings: text vs numbers | ✅ reviewed (`videos/u1_05_strings.py`, 9:16) |
| 1.6 Printing results the class way | ✅ reviewed (`videos/u1_06_printing.py`, 10:30) |
| 1.7 Asking the user: input() | ✅ reviewed (`videos/u1_07_input.py`, 10:05) |
| 1.8 Business formulas in code | ✅ reviewed (`videos/u1_08_business_formulas.py`, 14:48) |
| 1.9 Reading error messages | ✅ reviewed (`videos/u1_09_error_messages.py`, 12:30) |
| 1.10 Debugging wrong answers with print | ✅ reviewed (`videos/u1_10_debugging_print.py`, 10:16) |
| L1.0 How to tackle a lab task | ✅ reviewed (`videos/u1_L0_tackle_a_lab.py`, 9:55) |
| L1a Lab 8 T1–T2 guide | ✅ reviewed (`videos/u1_La_lab8.py`, 14:26), awaiting lab rulings |
| L1b S2 Lab 9 guide | ✅ reviewed (`videos/u1_Lb_s2lab9.py`, 24:14), awaiting lab rulings |
| L1c S2 Lab 9A guide | ✅ reviewed (`videos/u1_Lc_s2lab9a.py`, 22:19) |

Finished 1080p files are in `final/`. Per-video review notes: `REVIEW_LOG.md`.
| Units 2–6 | ⬜ |

## How the course is organised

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

## Things every video does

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

### On-screen tools: where each is first explained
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

### Problem-solving routine (taught in L1.0, repeated in every lab guide)
1. **Understand**: read the task and the sample input and output. What goes in, what must come out, and what is the exact wording?
2. **Break it down**: split a big task into small sub-tasks that can each be built and tested on their own (ATM: check PIN → show menu → do one transaction → ask to repeat).
3. **Spot the patterns**: name the pattern each sub-task uses ("this is a running max", "this is a sentinel loop"), and show its pattern card (see the pattern library).
4. **Plan**: write the steps in plain English as `#` comments.
5. **Build**: write a bit, run it, print the variables, then add the next bit.
6. **Check**: test with an example worked out by hand, then the boundaries and odd inputs.

### Analogy bank (use only where it helps; each must match real Python behaviour)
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

## Unit 1 — Python Basics  (Book Ch 1)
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

## Unit 2 — Making Decisions  (Book Ch 2, first half)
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

## Unit 3 — While Loops  (Book Ch 2, second half)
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

## Unit 4 — For Loops, range & random  (Book Ch 2)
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

## Unit 5 — Functions  (Book Ch 3)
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

## Unit 6 — Lists  (Book Ch 4)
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

## Review — The pattern toolbox  (for the review week before the final)
| # | Video | Teaches | Builds on |
|---|---|---|---|
| R.1 | The pattern toolbox | Every pattern card in the library, side by side, with the problems it solved across the labs. Then spot-the-pattern practice: new exam-style problems, a pause to name the patterns, then the answer and a sketch of the solution | Unit 6 |

**Total: 66 videos** — 45 concept, pattern, debugging and review videos; L1.0 (how to tackle a lab task); and 20 lab guides. Videos are as long as they need to be to go slowly: expect 6–12 minutes each.

### The debugging thread
Debugging is taught in stages. Each stage uses the tools students have at that point:
- **1.2** The dry run: following code by hand, line by line.
- **1.9** Errors that stop the program: read the message, find the line.
- **1.10** Wrong answers with no error message: debug prints, and building a bit at a time.
- **2.D** Testing the boundaries of if/elif conditions.
- **3.D** Debugging loops by printing each pass.
- **5.D** Debugging functions, and IDLE's Debugger.
- **6.D** Debugging lists.
- **Every lab guide** includes a bug hunt that uses these skills.

### The pattern library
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

## Output toolkit (what the labs' exact checks need)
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

## Questions for the instructor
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

## Production pipeline
- Visuals: **Manim Community** (Python). The reusable walkthrough (IDLE editor + Memory + Shell) is driven by a real trace of the code (`sys.settrace`).
- Voice: **Kokoro-82M** (open source, runs locally). Narration is generated per sentence, and each animation is timed to the audio length.
- Output: 1080p MP4, one file per video, plus a separate narration script file.
