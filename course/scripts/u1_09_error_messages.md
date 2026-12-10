# Script — Unit 1 · Video 1.9: Reading error messages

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
