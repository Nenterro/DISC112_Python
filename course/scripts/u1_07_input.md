# Script — Unit 1 · Video 1.7: Asking the user: input()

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
