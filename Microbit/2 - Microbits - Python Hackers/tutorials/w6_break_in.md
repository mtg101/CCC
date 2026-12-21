# Week 6 · micro:bits: Python Hackers
## Break in (15 minutes)
Remember the rules on the [week's page](../week_6.md#the-rules-read-these-first). The Python editor: https://python.microbit.org/

![A vulnerability report: the vault (Ada and Sam's safe), what's wrong (no lockout), how we did it (tried all 16 codes in 3 minutes), how bad (high) and how to fix it (lock it for 30 seconds after 3 wrong codes). On the board, it's CCC-2026-001.](../ideas/vuln_report.png)

**Red team, blue team:** an assistant swaps you with another pair. Look at their vault (don't touch the wires!). **Master locksmiths:** attack your own lock. Either way, think like an attacker:
- **Guessing:** how many codes are there? Is there a lockout? Does it tell you anything as you go, like the leaky safe?
- **Watching:** can you see the code being typed? Does it make a different sound for right and wrong?
- **Radio:** can you hear its messages, and replay them? What group is it in? (Week 5's spy.)
- **Sensors:** can you get past the alarm slowly, or from the side? Fool the door sensor with your own kit's magnet?
- **People:** will the owners tell you something useful if you ask nicely? Real attackers try this first. (This is how phishing works, and [talking your way in](w4_fool_the_sensors.md#or-just-ask-social-engineering).) Only on the vault's owners, in the game: never on anyone else.

Every way in you find (or nearly find) goes on a **vulnerability report**, one for each hole:

| | |
|---|---|
| **Vault** | Whose vault, and what it is |
| **What's wrong** | One sentence: "The safe has no lockout" |
| **How we did it** | The steps, so the owners can do it too: "We tried all 16 codes. It took 3 minutes." |
| **How bad** | Low, medium or high: could anyone do it, and what would they get? |
| **How to fix it** | Your idea: "Lock it for 30 seconds after 3 wrong codes" |

Give your reports to the vault's owners (locksmiths: keep your own), and an assistant writes each hole on the board with a number: **CCC-2026-001**, **CCC-2026-002**…

### Real security works like this
- **CVEs:** when someone finds a hole in real software, it gets a number on a public list, like `CVE-2014-0160` (a famous one, nicknamed Heartbleed, in the padlock part of websites). Your numbers on the board work the same way. There are hundreds of thousands of CVEs: every program has bugs.
- **Responsible disclosure:** if you find a hole in something real, you don't tell the world, and you don't use it. You tell the owners privately, and give them time to fix it. Many companies pay a **bug bounty** for this: some have paid people thousands of pounds for one report.
- **Always with permission:** red teams and **penetration testers** have it in writing, with rules about what they can and can't touch, just like yours today. Without it, it's a crime.
- **It's a job:** penetration testers, security analysts (who read logs all day, looking for attackers), and the people who build safer locks, cards and apps. The UK government runs free courses and competitions for teenagers who like this: [CyberFirst](https://www.ncsc.gov.uk/cyberfirst).

---

Done? Go back to the tab with [Week 6's page](../week_6.md).
