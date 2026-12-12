# Introduction to Block Code
A 6-week course for students new to making computers do what they're told. 

All classes: https://github.com/mtg101/CCC/tree/main/Scratch%202026-11

## Class 5 - December 12th
**Short link to this page: [mtg101.github.io/CCC/nov26-5](https://mtg101.github.io/CCC/nov26-5)** ([TV version](https://mtg101.github.io/CCC/nov26-5/tv))

No class on Dec 5th.

### Title: Hello, Micro:bit!
Laptops aren't the only thing that Block Code can control. Today we're going to play with Micro:bits https://microbit.org/ - tiny little computers with lots of sensors (temp, light level, tilt, acceleration, buttons, touch sensors... etc), some LEDs and a speaker.

We're not using Scratch for this, but MakeCode works just like Scratch with nice blocks, plus it knows how to work with these Micro:bits.


### Course: https://makecode.microbit.org/
- here you can find all of today's tutorials to edit and download to the Micro:bit

### Download it to your Micro:bit
Try your code in the simulator (the pretend Micro:bit on the left) first, then:
1. Plug your Micro:bit into the laptop with the USB cable.
2. The first time, click the **...** next to **Download**, choose **Connect device**, and pick your Micro:bit. After that, just click **Download**.
3. Watch the light on the back flash. Now your code is on the real Micro:bit!
4. Got a battery pack? Plug it in, unplug the cable, and take it for a walk.
5. Changed your code? Download it again.

### Goals: 
Let's work as a class to try some fun things with the Micro:bit devices...

1. draw your own emoji on your Micro:bit
    - https://makecode.microbit.org/#tutorial:/projects/flashing-heart
    - try it in the simulator on the website
    - then download to your Micro:bit and try it for real!
    - draw your own emoji instead of a heart: happy, sad, surprised, a cat...
2. scroll your name across your Micro:bit, like a name badge
    - https://makecode.microbit.org/#tutorial:/projects/name-tag
3. buttons and sounds: show a different face for each button
    - https://makecode.microbit.org/#tutorial:/projects/smiley-buttons (note: this tutorial only does the faces, with no sounds: the sounds are the next step)
    - then add a `play sound` or `play melody` block (in Music) so each button makes a noise too
4. sensors: shake your Micro:bit to roll a dice
    - https://makecode.microbit.org/#tutorial:/projects/dice
    - shaking is spotted by a sensor called the accelerometer: it feels movement
5. more sensors: pick any you like, in any order. You don't need to do them all!
    - **light:** a light meter
        - https://makecode.microbit.org/#tutorial:/projects/light-level-meter
        - cover the Micro:bit with your hand, or shine a torch on it, and watch the bars change
    - **sound:** clap to change the screen, using the microphone
        - from Input, drag an `on loud sound` block onto the screen, and put a `show icon` block inside it
        - clap! The face changes. Can you make a quiet sound show a different face?
        - in the simulator, drag the sound slider up to make a "clap"
        - want more? Clap Lights switches the lights on and off with each clap: https://makecode.microbit.org/#tutorial:/projects/v2-clap-lights
    - **touch:** touch the gold logo
        - from Input, drag an `on logo pressed` block onto the screen, and put a `show icon` or `play sound` block inside it
        - touch the gold logo on the front of your Micro:bit. What happens?
        - in the simulator, click the gold logo
        - want more? Pet Hamster is a pet that giggles when you tickle its logo: https://makecode.microbit.org/#tutorial:/projects/v2-pet-hamster
6. radio: send a message to someone else
    - https://makecode.microbit.org/#tutorial:/projects/micro-chat
    - remember to agree which Radio Channel your Micro:bits will be sharing! They have to agree, and you don't want to affect other Micro:bits in the class so your groups need their own channel
7. make a sound when you receive a message
    - think how to do to this yourself, or by talking to someone else in the class

### Stretch Goals: more things you can do with this project, in class or later at home
- find other tutorials to try!
    - https://makecode.microbit.org/#
- you don't need your own Microbit
    - you can use the simulator in Makecode
- try Techno:bit yourself and use it to make your own tracks and songs
    - https://github.com/mtg101/Techno-bit
- if you want your own Microbit...
    - https://kitronik.co.uk/collections/coding/microbit-and-accessories/bbc-microbit
    - https://thepihut.com/collections/micro-bit-kits-bundles 
- think about how you could connect a Micro:bit to other sensors, or even to control a robot!
    - https://kitronik.co.uk/collections/coding/microbit-and-accessories/accessories-for-the-bbc-micro-bit 
    - https://thepihut.com/collections/bbc-micro-bit-robotics


