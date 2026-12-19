# Week 4 · micro:bits: Python Hackers
## Crack your partner's safe
Use your safe from Start here. The Python editor: https://python.microbit.org/

![All 16 possible codes for the safe, from AAAA to BBBB: one of them, ABBA, opens it. So 16 tries is the most it can ever take.](../ideas/brute_force.png)

1. Each of you, on your own micro:bit, changes `secret` to a new four-letter code of **A**s and **B**s, without the other seeing. [Send it](../week_4.md#send-it-to-your-microbit).
2. Swap micro:bits. Try to open your partner's safe. **Count your tries** on paper. Take your time: it's about counting, not speed. (Be gentle with the buttons.)
3. **The maths:** each press is A or B: 2 choices. Four presses: 2 × 2 × 2 × 2 = **16** possible codes. So the most tries it can ever take is 16. How many did you need?

Trying every possible code is called **brute force**. Real crooks don't do it by hand: a computer can try **billions** of passwords a second. So how long's long enough?

| Code | How many possible | |
|---|---|---|
| 4 presses of A or B | 16 | Cracked by hand in a minute |
| 8 presses of A or B | 256 | Boring, but you'd get there |
| A 4-number phone PIN | 10,000 | Why phones lock you out |
| 8 small letters (`sunshine`) | about 200,000,000,000 | A computer could try them all |
| 3 random words (`purple tractor sandwich`), from 20,000 words | about 8,000,000,000,000 | 40 times more, and easier to remember |

**Length beats cleverness:** swapping an `o` for a `0` hardly helps, because crooks' computers try that too. Every extra random word multiplies the number by 20,000. Phones and websites also **lock you out** after a few wrong tries, so even a computer can't guess fast ([Challenge 1](w4_challenges.md#challenges): make your safe do it).

---

Done? Go back to the tab with [Week 4's page](../week_4.md) for the next one: [what's my card's number?](w4_card_number.md).
