# Script — Unit 1 · Video 3: input() always gives you text

Prepares for Lab 8 Task 2 (and float() for Task 3). Each [tag] is one narration beat in the video.

[intro] input always gives you text. Or: why Python thinks five plus three plus two is five hundred and thirty two.

[task] This is Task 2 from Lab 8. Ask the user for three numbers, add them up, and print the total.

[run] We type five, three, and two. We expect ten.

[wrong] Python says five hundred and thirty two.

[hook] Python isn't bad at maths. It did exactly what we told it to do. By the end of this video you'll know why, and you'll be able to spot this bug in two seconds.

[recep1] Think of input as a receptionist. Whatever the visitor says, the receptionist writes it on a slip of paper, and hands that slip to your program.

[recep2] The visitor says five. The receptionist writes down the symbol five. Not the amount five. A written character, exactly like the letters of a name.

[recep3] In Python, written text is called a string, s t r for short. You can always spot one, because Python shows it inside quotes.

[coins1] Here's why that matters. The number five is an amount, like five coins. The string five is a sticker with a five printed on it.

[coins2] For numbers, plus means add. Five coins and three coins make eight coins.

[coins3] For strings, plus means glue. The five sticker, stuck next to the three sticker, makes fifty three. Not a sum. Just a longer sticker.

[shell1] You can test this yourself in the IDLE shell. Five plus three: eight. The string five plus the string three: fifty three.

[shell2] And whenever you're not sure what a value is, ask Python with the type function. Quotes mean str. No quotes and no decimal point means int, an integer.

[dry0] Now let's dry run the lab program, one line at a time, exactly the way Python does. On the right is memory, where the variables live, and the shell, which is what the user sees.

[dry1] Line one is a comment. Python skips it. Lines two to four create three boxes and put zero in each. Notice the tag: int.

[dry2] Line five. Python always does the right hand side first. input shows the prompt and waits. The user types five. The receptionist hands back the string five, and it goes into num1.

[dry3] Look at the tag. It changed from int to str. Putting zero in first did not make num1 a number box. A variable is just a label. It holds whatever you put in it last.

[dry4] Lines six and seven do the same. Two more strings.

[dry5] Line eight. Three strings joined with plus. That's glue, not addition. So total becomes the string five three two.

[dry6] And line nine prints it. Mystery solved.

[fix1] The fix: convert the text into a number before storing it. That's what the int function does. Think of it as an adapter. Text goes in, an integer comes out.

[fix2] We wrap input inside int. Python works from the inside out. First, input collects the text. Then int converts it. Then the result goes into the box.

[run2] Let's run it again. This time every tag stays int.

[run3] Total is ten. Real addition.

[err1] And then, an error. TypeError: can only concatenate str, not int, to str.

[err2] Read it slowly. It's the same rule, in reverse. Plus can glue two strings, or add two numbers, but it refuses to mix them. Python won't guess what you meant, so it stops and tells you.

[fix3] For printing, we convert the other way. str turns the number back into text, so it can be glued onto the message.

[run4] Run it one last time. The sum is ten. Done.

[flt1] One more adapter you'll need in Task 3: float. If the user types a decimal, like a budget of 2500.75, int can't handle it, and you get a ValueError.

[flt2] float can. Use float whenever the input might have a decimal point.

[pred1] Your turn. Pause the video and dry run this in your head. The user types four. What gets printed?

[pred2] Ready? It prints four four. price holds the string four, and times two on a string repeats it. If you said eight, go back and look at what input gives you.

[recap] So, three rules. One: input always returns a string, even if the user types digits. Two: convert on the way in, with int or float wrapped around input. Three: convert on the way out, with str, when you join a number onto text.

[habit] And a debugging habit for life: when a result looks strange, check its type. Next up: printing the class way, and matching the lab's output exactly.

