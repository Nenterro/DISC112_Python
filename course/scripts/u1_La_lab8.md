# Script — Unit 1 · Lab Guide L1a: Lab 8, Tasks 1 and 2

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
