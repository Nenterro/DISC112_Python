# Script — Unit 1 · Video 1.1: Your first program, IDLE & comments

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
