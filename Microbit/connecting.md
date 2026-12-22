# Connecting your micro:bit and downloading your code
How to get your code from MakeCode onto a real micro:bit, for every MakeCode week. (python.microbit.org's steps are in each Python week's Send it section.)

You need **Chrome** or **Edge**, and a USB cable that carries data (not just a charging cable).

**The first time** you download from a laptop to a micro:bit, MakeCode has to **pair** with it, which takes a minute. **After that**, you just click **Download**. If you swap to a different laptop or a different micro:bit, you'll need to pair again.

## The first time: pair your micro:bit
Plug your micro:bit into the laptop with the USB cable, then click **Download** in MakeCode.

### 1. Connect your micro:bit to your computer
MakeCode reminds you to plug it in. It's plugged in already, so click **Next**.

![MakeCode: 1. Connect your micro:bit to your computer, with a Next button](images/connecting/1_connect.png)

### 2. Pair your micro:bit to your browser
Click the blue **Pair** button. (Not **Download as File**: that's the slow way, for when pairing doesn't work. See [If it doesn't work](#if-it-doesnt-work).)

![MakeCode: 2. Pair your micro:bit to your browser, with Download as File and Pair buttons](images/connecting/2_pair.png)

### 3. Pick your micro:bit
A box appears at the top of the browser saying **makecode.microbit.org wants to connect**. Click **BBC micro:bit CMSIS-DAP** in the list (that's your micro:bit), then click **Connect**. The **Connect** button stays grey until you've clicked your micro:bit.

![The browser's box: makecode.microbit.org wants to connect, listing BBC micro:bit CMSIS-DAP, with Connect and Cancel buttons](images/connecting/3_browser_connect.png)

### 4. Connected!
MakeCode says **Connected to micro:bit**. Click **Download**.

![MakeCode: Connected to micro:bit. Pressing Download will now automatically copy your code to your micro:bit.](images/connecting/4_connected.png)

### 5. Downloading
MakeCode shows **Downloading...** with a bar, and the light on the back of the micro:bit flashes. When the bar's full, your code is on the real micro:bit!

![MakeCode's Downloading... screen with a progress bar](images/connecting/5_downloading.png)

## Every time after that: just click Download
Changed your code? Click **Download**. No more pairing: you go straight to the **Downloading...** screen (step 5), and your new code runs on the micro:bit.

Then plug in the battery pack, unplug the cable, and take it for a walk.

## If it doesn't work
- **Nothing in the list in step 3?** Check the cable is pushed in at both ends. Still nothing? It may be a charge-only cable: swap it for another.
- **Using a different browser?** Pairing only works in Chrome or Edge.
- **Download fails, or the file copy fails?** Another tab may be holding the micro:bit: close every other MakeCode or python.microbit.org tab (only one tab at a time can talk to it), then try again.
- **Pairing doesn't start when you click Download?** Click the **...** next to **Download** and choose **Connect device**.
- **Still stuck? Download as File:** click **Download as File** in step 2 (or **Download** when MakeCode isn't paired). A `.hex` file downloads. Open the laptop's file explorer and drag that file onto the **MICROBIT** drive. Ask an assistant if you're not sure how.

---

[micro:bit courses](README.md)
