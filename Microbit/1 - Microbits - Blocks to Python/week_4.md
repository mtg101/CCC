# micro:bits: Blocks to Python
## Week 4: Secret Codes: Why Spies Type
Week 4 of 6. MakeCode (where we write the code): https://makecode.microbit.org/

**Short link to this page: [mtg101.github.io/CCC/mb-btp-4](https://mtg101.github.io/CCC/mb-btp-4)** ([TV version](https://mtg101.github.io/CCC/mb-btp-4/tv))

How every class works: [the course page](README.md#for-students-how-every-class-works). Stuck on a name? The [cheat sheet](cheatsheet.md) has blocks and Python side by side.

**Asking for help?** Say what you're trying to do and what happens instead, like "my partner's micro:bit shows the wrong phrase", not just "it's broken".

**You're spies this week.** Spies send secret messages by radio, where anyone could be listening, so they send them in **code**. They use a **codebook**: a list of secret phrases, each with a number. Both spies took a copy before they set off on their missions, so now only the number goes over the radio. People who make and break codes always call the sender **Alice**, the receiver **Bob**, and the one listening in **Eve**, the eavesdropper.

![Animation of how a codebook works. Before their missions, Alice (you) and Bob (your partner) each took a copy of the same codebook, a numbered list of secret phrases. On the mission, Alice picks number 2 and sends only the 2 by radio; Bob's micro:bit looks up number 2 and shows "Meet at the gate". Eve, listening in, hears just a 2, which means nothing without the codebook.](ideas/codebook.gif)

Today you build a spy radio **in pairs**, and make it cleverer every time Eve does. You find out something on the way: Blocks and Python can do the same things in MakeCode, so why do programmers type? Spies know. First **one of you in Blocks, the other in Python**, then both of you in Python together.

Struggling with Python? [There's a way with no typing too](#struggling-with-python).

### Your mission
**Parts 1 to 3 are a good hour.** Parts 4 and 5 if you have time. You need both your micro:bits, and your pair's **radio group number** from an assistant.

#### Part 1: Alice and Bob share a codebook
Eve hears a 2 on the radio. Two what? Two elephants?

A codebook is a **list** of phrases. In Python a list goes in square brackets, with a comma between each phrase:

```python
codebook = ["Yes", "No", "Run!"]
basic.show_string(codebook[1])
```

Type it in a **New Project** in MakeCode (https://makecode.microbit.org/), in **Python**: use the switch at the top, and if its second half says **JavaScript**, click the arrow ▾ next to it and pick **Python**. Which word shows? Every phrase in a list has a **number** saying where it is (programmers say its **index**), and the numbers **start at 0**, like floors in a UK building: the ground floor is floor 0. So `codebook[0]` is `"Yes"`. Change the `1` to `0`, then `2`. What happens with `3`? (It says `undefined`: there's no number 3 in the list. Nothing's broken.)

**Then, with your partner: [A codebook, two ways](tutorials/w4_codebook.md).** Send a number, and your partner's micro:bit looks it up and scrolls the secret phrase. One of you in Blocks, one in Python. Then add 4 more phrases, and change every "gate" to "library": one of you needs one change, the other lots.

#### Part 2: Alice has a lot to say
**[A whole message](tutorials/w4_secret_message.md):** a list of numbers, and a loop that sends them all. Both of you in Python now: one types, one checks, then swap.

#### Part 3: Eve steals the codebook!
Now she can look up every number she hears. A new codebook is no good: she'd only steal that too. Alice and Bob need one that still works when Eve has a copy.

**[A cipher, with a secret key](tutorials/w4_spy_radio.md):** Julius Caesar's cipher. (He led the armies of ancient Rome, over 2,000 years ago, and sent his generals secret orders this way.) Add your key to every number before it's sent, and take it away when it arrives. Then be Eve, guessing keys: nonsense (Steps 1 and 2). And if they think Eve has worked their key out? They only have to agree a new key.

![Eve has stolen the codebook, so Alice and Bob add a secret key, 3. Alice's message is numbers 2, 8, 9: she adds 3 to each and sends 5, 11, 12. Bob takes 3 away and reads "Meet at the library", "Tonight", "Trust nobody". Eve hears 5, 11, 12. First she looks those numbers up as they are, in her stolen codebook: "Run!", undefined, undefined (there's no number 11 or 12). Then she guesses a key, 5: "Yes", "All clear", "Help!". Nonsense.](ideas/cipher_key.png)

#### Part 4: Alice gets caught!
Eve makes her hand over the key. So Alice hands over a **fake** one, which turns "Meet at the library, tonight" into "Meet at the park, tomorrow". That's a **double cipher**.

**[The double cipher](tutorials/w4_spy_radio.md#step-3-the-double-cipher):** one message on the radio, two ways to read it. Your real key gives the real meeting; your fake key gives the wrong place and the wrong time (Step 3).

![A double cipher. The numbers 8, 11, 12 go over the radio. Read with the real key, take away 3, they are 5, 8, 9: "Meet at the library", "Tonight", "Come alone". Read with the fake key, take away 8, they are 0, 3, 4: "Meet at the park", "Tomorrow", "Bring a friend".](ideas/double_cipher.png)

#### Part 5: your turn
**[Spy radio](tutorials/w4_spy_radio.md#step-4-spy-radio):** join up with another pair, who've agreed to it. They send, you listen in. Capture a spy and demand the key... then try every key yourself. Two of them make sense! Then swap (Step 4).

### Talk about it
Which was quicker to change, Blocks or Python, and which was easier to start with? When would you still use Blocks? (There are good answers! Blocks are great for starting out, and for seeing the shape of a program.) When would you rather type?

### Struggling with Python?
That's fine: you can do this week without typing any Python. **You don't have to swap to typing.** Tell your partner, and agree it together.
- **Part 1, the codebook and the gate:** be the Blocks partner, both times. Your partner does the Python, and you compare.
- **Parts 2 to 5: you're the checker and the code-breaker.** Your partner types. You check every line against the page, and you do the spy work on paper:
  - **Part 2:** what does `message = [2, 8, 9]` say? Count from 0 in your codebook, and write it down before it's sent. Then pick the numbers for your pair's own message.
  - **Part 3:** be Eve. Write down the numbers on the radio. Take a key away from each one by hand, and look the answers up in the codebook. Nonsense?
  - **Part 4:** work out your pair's fake key (your real key add 5). Then work out what the fake message says.
  - **Part 5:** write down the numbers you hear. Try key 1 on each, then key 2, then 3... Find the two keys that make sense.
- **Want the program in Blocks, on your own laptop?** No typing: copy it from [the finished code](tutorials/w4_finished_code.md) (select it, then **Ctrl+C**). In MakeCode's **Python**, click in the code, press **Ctrl+A**, then **Ctrl+V**. Flip to **Blocks**: find the list, the loop and the key. Change a number in the blocks, and flip back to see what changed in the Python.
- A few programs on this week's pages don't fit in Blocks (part of them turns into a grey block): ask an assistant which.

### More
**Finished fast?** The hard ones are at the bottom: **Copy me**, **Caesar's own cipher**, **More for your spy radio** and the **Challenges**.

- **[Loops and lists](tutorials/w4_loops_and_lists.md):** new to loops? Start here. More of where Python really wins: a loop that draws, and a tune from a list.
- **More Blocks against Python:**
  - **[Two races](tutorials/w4_two_races.md):** make everything twice as fast, and the 7 times table.
  - **[More jobs, two ways](tutorials/w4_more_jobs.md):** a waving stick person, a combo score, renaming a variable (Blocks might win!), and sparkles.
  - **[A magic 8-ball, two ways](tutorials/w4_magic_8ball.md):** ask it a question and shake it. A list of answers, like your codebook.
- **[Read the code](tutorials/w4_read_the_code.md):** five short programs. What will each one show? Work it out before you type it.
- **[Find the bugs, with the debugger](tutorials/w4_debugger.md):** watch your code run one line at a time, and catch two bugs that get no red squiggle.
- **Official projects:** the **[Poetry generator](https://microbit.org/projects/make-it-code-it/poetry-generator/)** (random phrases from lists: build it from its page's **MakeCode** code, flip it, find its lists), the **[Magic 8-ball](https://microbit.org/projects/make-it-code-it/magic-8ball/)**, the **[Activity picker](https://microbit.org/projects/make-it-code-it/activity-picker/)** and the **[Times tables tester](https://microbit.org/projects/make-it-code-it/times-tables-tester/)**.
- **[Copy me: a memory game](tutorials/w4_copy_me.md):** a list that grows, and a loop that shows it. Then flip it to Blocks: which would you rather build?
- **[Caesar's own cipher, with letters](tutorials/w4_caesar.md):** scramble any words you like, a letter at a time. And a puzzle: COLD is hiding a FROG.
- **[More for your spy radio](tutorials/w4_spy_radio.md#change-it):** let the micro:bit try every key for you, a key that changes after every message, three messages in one, and a codebook only you two know.
- **[Challenges: lists and loops](tutorials/w4_challenges.md):** an excuse machine, a tune with rhythm, an edge runner, and more.
- **[Spy on a remote control](tutorials/w4_spy_on_a_remote.md):** a remote talks in a secret code too, in light you can't see. Ask an assistant or the teacher if the club's kit has an **infrared receiver** today. If it does, you can try building a spy's ear for it, on a breadboard: read each button's secret number, then make a lock only one button opens.
- **Your own idea?** Want to try something an assistant showed the class, or have an idea of your own about this week? Ask an assistant: tell them what you'd like to make.

### Download it to your micro:bit
Try it in the simulator first. Then plug your micro:bit in with the USB cable and click **Download**.
- **The first time** (and whenever you swap laptop or micro:bit), MakeCode pairs with your micro:bit: follow its steps, click your micro:bit in the list, then **Connect**. Step by step, with pictures: [Connecting your micro:bit](../connecting.md).
- **After that,** **Download** puts it straight on. Changed your code? Download it again.

### Before you go
- **Show your family** what you made at pickup: leave it running on your micro:bit.
- **Carry on at home:** click **Share**, then **Share Project**. Scan the **QR code** with a phone, take a photo of the **link**, or copy it onto paper. It opens in MakeCode at home, no account needed. Anyone with the link can see it, so don't put your full name, school or photo in it. More: [Keeping your projects](../saving.md).
- **Missed this class, or want to play at home?** [The finished code](tutorials/w4_finished_code.md): every program from this week's tutorials, ready to copy and paste. **Not in class:** you learn by typing it and fixing it, so if you're stuck, ask an assistant.

### For families
- **What we did:** Your child was a spy: with a partner, they sent secret messages between two micro:bits by radio, using a codebook (a list), a loop to send a whole message, and a cipher with a secret key (and a second, fake key, which turns the same message into a different one that still makes sense), then tried to crack another pair's. On the way they built the same thing in Blocks and in typed Python, to see why programmers type.
- **At home:** Open their **Share** link, or copy a program from [the finished code](tutorials/w4_finished_code.md). No micro:bit needed: every project runs in the editor's **simulator**, the picture of a micro:bit on screen.
- **Secret words are for families too.** Two worth agreeing at home, and practising once:
  - **A family password,** to prove someone is who they say: a word only your family knows. If a call or message says "it's me, I've lost my phone, send money", or a stranger says "your mum sent me to pick you up", ask for the word. A crook won't know it, even with a copied voice.
  - **A "come and get me" word:** a word or phrase your child can text or say on the phone that means "pick me up now, no questions asked". It gets them out of somewhere they don't want to be, without having to explain in front of friends. The questions can wait until they're home.
  - More, and how to choose them: [Secret words for families](secret_words.md).
- **Want to buy the kit to try at home?**
  - **A micro:bit:** the **micro:bit V2 Go** kit (the micro:bit, a USB cable and a battery pack), about £18 plus postage, from [The Pi Hut](https://thepihut.com/products/micro-bit-v2-go-starter-kit) or [Kitronik](https://kitronik.co.uk/products/56117-bbc-micro-bit-v2-go-pack).

---

[← Week 3](week_3.md) · [All weeks](README.md#the-six-weeks) · [Week 5 →](week_5.md)
