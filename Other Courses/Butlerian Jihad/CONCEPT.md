# Butlerian Jihad
*What if AIs take down the internet? Don't worry: we can still have class. And lunch.*

Ready to run: [two drop-in classes](classes.md) for the day it happens.

# Why
Just this week (end of November 2026):
- the DWP is under cyberattack, with its online benefits and pensions services taken down ([timeline](https://www.cm-alliance.com/dwp-cyber-attack-timeline))
- the US Air Force's Cloud One computing platform has been hacked ([CNBC](https://www.cnbc.com/2026/11/27/hackers-breach-us-air-force-flagship-cloud-one-computing-platform.html))
- a mathematician at Anthropic says he and Claude have proved the Riemann hypothesis, one of the biggest unsolved problems in maths, though other mathematicians haven't checked it yet ([Phys.org](https://phys.org/news/2026-11-anthropic-claude-math-greatest-riddle.html))
- and there are rumours that the AI labs have worked out how to factorise huge numbers in polynomial time, i.e. fast, which would break the encryption the internet uses now... (Update: don't worry, the rumours say it "only" breaks the new post-quantum encryption too...) Nothing's been published, so for now it's only rumours ([Quantum State](https://quantumstate.news/news/2026/11/25/scott-aaronson-unconfirmed-rumors-of-ai-factoring)).

Tech gibberish aside: AIs could break the encryption the internet relies on to keep banking, shopping, and anything private safe, and to keep things working at all.

If that happens... well, in Frank Herbert's *Dune*, humans fought the Butlerian Jihad, a crusade against thinking machines, and afterwards all AIs were banned: "Thou shalt not make a machine in the likeness of a human mind."

More immediately, though: what happens if AIs take down the internet for a while? And the power grid gets unstable?

# We can still run a class!
Let's make it a learning opportunity.

There's nothing magic about the internet. It's just a network: lots of computers passing messages along. Most of it is owned and run by big tech companies, but anyone can make a network, and people have.

# Mesh networks
LoRa radios are small, fairly cheap (around £50) devices that link up to make a network. Your phone talks to your radio over Bluetooth, and the radios pass messages on to each other: no internet or mobile signal needed.
- The original LoRa mesh network: [Meshtastic](https://meshtastic.org/)
- A newer, improved one: [MeshCore](https://meshcore.io/)
- Radios: [search Amazon for "lora mesh"](https://www.amazon.co.uk/s?k=lora+mesh)

If AIs take down the internet, or even the power grid, these mesh networks keep working. The radios need very little power, repeaters on solar panels keep the network running, and power banks charged while the grid is up keep our phones going. We can still communicate!

The network round here is good: it reaches across the country, and we can chat on it.

![The MeshCore app's map of south-east London, with radio repeaters around Catford, Brockley and Lewisham](local_mesh.jpg)
![The MeshCore app's map of England, with clusters of mesh radios from Southampton to Norwich, over 100 round London](country_mesh.jpg)
![The MeshCore app's #london channel: people chatting over the mesh, each message showing how many hops it took](chat_mesh.jpg)

# I've got a kit for a lesson! (Plus a camp stove and ramyun!)
I have 3 radios (2 on MeshCore, 1 on Meshtastic), and a phone and a tablet with the apps, to show them working.

So I can run a class with the power and the internet both out, and show students that we can carry on: power banks, mesh networks for chatting, and a gas camp stove with packs of instant ramyun (Korean instant noodles).

We can still have class! And lunch.

# The basic survival kit
The radios are the fun part, but they're one piece of a basic emergency kit. The UK government's "Be Ready" campaign asks every household to have enough to get through about three days ([ITV's summary of the checklist](https://www.itv.com/news/2026-10-23/what-items-are-on-the-be-ready-checklist-and-how-can-households-get-prepared)). The kit for class:
- **Water:** bottled, enough to drink and cook with.
- **Food that keeps:** ramyun, plus tins (and a tin opener).
- **A gas camp stove,** with spare gas canisters, to cook it.
- **A wind-up FM radio:** no batteries or mains needed, so we can still hear the news and emergency announcements. Write down the local and national station frequencies and keep them with it. The mesh radios let us talk to each other; the FM radio lets us hear what's going on.
- **Mesh radios,** and a phone and tablet with the apps.
- **Power banks,** charged up while the power's on, plus spare batteries.
- **A torch,** not candles (candles are a fire risk).
- **A first aid kit,** hand sanitiser and wet wipes.
- **A head torch:** hands free for cooking and first aid.
- **A foil space blanket and a whistle:** about £1 each.

## More cheap tech
- **micro:bits!** We already have them, and their built-in radio is a ready-made offline message system. Students can build their own emergency messenger in MakeCode (see the [micro:bit courses](../../Microbit/README.md)).
- **Walkie-talkies:** a pair of PMR446 ones is about £20, licence-free in the UK, and needs no phone or app.
- **An all-in-one wind-up radio:** many have a torch and a USB socket built in, so winding the handle charges a phone a bit too. Get that kind for the kit.
- **A small folding solar panel** (about £20-30, USB) to recharge the power banks once they've run out.
- **A Raspberry Pi running Kiwix, powered by a power bank:** an offline "internet in a box" the whole room can browse over its own Wi-Fi. A stretch project for older students.

## Download it before you need it
Offline only works if you got it ready while everything was working. Free apps to get now:
- **First aid:** the British Red Cross First Aid app keeps its guides on your phone, so they work without signal. (St John Ambulance has one too.) A first aid kit is much more use when you know what to do with it.
- **Offline maps:** Organic Maps or OsmAnd. Download the map of London first, and you get directions with no internet.
- **Offline Wikipedia:** Kiwix. All of Wikipedia fits on a phone or an SD card.
- **Meshtastic and MeshCore:** the apps for the two LoRa mesh networks. Even with no radio of your own, have them ready. If it all goes wrong, people who do mesh might hand out their spare or old radios, or open theirs up for anyone to use and stick the connection details on a lamppost. But that's only any use if the app's already on your phone: with no internet, you can't download it then.
- **Mesh chat with no radios:** Briar (Android). Phones message each other directly over Bluetooth and Wi-Fi: you've already got a mesh network in your pocket.

## Family passwords and secret codes
Scams are bad enough when the internet's working. When everything's gone wrong, they'll be worse, and AI can now copy someone's voice from a short clip of them talking.
- **A family password.** Agree a word with your family that's never written down online. If someone calls saying they're your mum, or that your child is in trouble and they need money, ask for the password. No password? Hang up, and call back on the number you already have.
- **The same for pickups:** if someone you don't know says "your dad sent me to collect you", they need to know the password.
- **A get-me-out-of-here code.** Agree a harmless text, like *"Did you feed the cats?"*, that really means "call me, give me an excuse, and come and get me". Then if you're somewhere that's gone wrong, like a party, and you can't just walk out, you send it and your family does the rest: *"Sorry, family emergency, I'm on my way to pick you up."* No questions asked, and nobody's in trouble for using it.

## More tips
- **Write important numbers on paper.** When your phone dies, you won't remember anyone's number.
- **Agree a family meeting place,** in case you're split up and phones don't work.
- **Keep a bit of cash.** Card machines need the internet.
- **Text 999:** in the UK you can text 999 if you register your phone first (text "register" to 999). It's meant for people who can't speak on the phone, and it can get through when the signal's too weak to call.
- **Save your battery:** low power mode, and flight mode when you don't need the network.
- **A paper map** of the local area.
- **Check the kit every few months.** Power banks go flat on their own, and water and food go out of date.
- **Check on your neighbours,** especially older ones.

For students to take home: make your family's own kit list together, and show it to your family at pickup. What's already in your house? What's missing? And agree your family password and your get-me-out code.

# What a class could do
Ideas, not a plan yet:
- **Be the network.** Students pass a paper message across the room, each only allowed to hand it to a neighbour. That's a mesh. What happens when someone in the middle leaves? Can the message find another way round?
- **Send real messages** between the radios, with no internet, and see them pop up on the phone and tablet.
- **How far does it reach?** Walk a radio down the corridor (or outside, with an assistant) until it drops out. Where would you put a repeater?
- **Wind up the FM radio** and find a news station. How many turns of the handle for how long of listening?
- **Download it before you need it.** Everyone installs a first aid app and an offline map, switches to flight mode, and tries them out. Learn one thing from the first aid app, like the recovery position.
- **Build a micro:bit messenger** with the micro:bit's radio, and send messages across the room.
- **Walkie-talkie range test.** How far do they reach compared with the mesh radios?
- **Who can read it?** Channels, and why messages are scrambled (encrypted): back to why the internet needs encryption in the first place.

# Before running it
- **The camp stove:** check with the school first. Gas indoors needs permission and a well-aired room, and only an adult cooks.
- **The food:** ask the Club Manager to check allergies with families first. Instant noodles usually contain wheat and soy, and some flavours contain egg, milk or shellfish.
- **Hot water:** noodles are served by adults, and only once they've cooled a bit.
