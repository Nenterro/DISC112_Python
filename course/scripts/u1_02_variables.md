# Script — Unit 1 · Video 1.2: Variables & the dry run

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
