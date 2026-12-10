# Script — Unit 1 · Lab skills L1.0: How to tackle a lab task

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
