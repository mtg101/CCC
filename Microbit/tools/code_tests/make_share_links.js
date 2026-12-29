// Makes the finished projects for Blocks to Python's Weeks 1 and 2 (the Blocks weeks, with no Python to copy):
// each program below goes into a real MakeCode project with its name, is checked (no red squiggles, nothing grey
// when flipped to Blocks), flipped to Blocks, and **published with MakeCode's Share**, so anyone with its link can
// open it. The links are kept in share_links.json, and the two pages, tutorials/w1_finished_projects.md and
// tutorials/w2_finished_projects.md, are written from it.
//
//   node make_share_links.js --check    check every program in MakeCode, publish nothing
//   node make_share_links.js            check, and publish any program that's new or changed since its link was made
//   node make_share_links.js --pages    only write the two pages again from share_links.json (after changing a
//                                       program's line or where it's from): opens nothing, publishes nothing, and
//                                       leaves a program with no link yet off the page
//
// A published project can't be taken back: a changed program gets a new link, and the old one still works.
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const { launch, newPage, MakeCode, sleep } = require("./editors.js");

const COURSE = path.resolve(__dirname, "..", "..", "1 - Microbits - Blocks to Python");
const LINKS = path.join(__dirname, "share_links.json");
const hash = (t) => crypto.createHash("sha256").update(t).digest("hex").slice(0, 16);

const STRIP = `strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
strip.set_brightness(40)
`;
const GROUP = `# Change 1 to your pair's radio group number
radio.set_group(1)
`;

// Each: the week, its name in MakeCode, a line for the page, where it's from, and its MakeCode Python.
const PROJECTS = [
  // ---------------- Week 1 ----------------
  { week: 1, name: "Flashing heart", what: "a heart that flashes on and off.", from: "Start here", code:
`def on_forever():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.clear_screen()
    basic.pause(500)
basic.forever(on_forever)
` },
  { week: 1, name: "Name tag", what: "a name that scrolls across the lights (change Sam to your first name).", from: "The tour, step 1", code:
`def on_forever():
    basic.show_string("Sam")
basic.forever(on_forever)
` },
  { week: 1, name: "Smiley buttons, with sounds", what: "A smiles and giggles, B looks sad and sighs.", from: "The tour, step 2", code:
`def on_button_pressed_a():
    basic.show_icon(IconNames.HAPPY)
    music.play(music.builtin_playable_sound_effect(soundExpression.giggle), music.PlaybackMode.IN_BACKGROUND)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    basic.show_icon(IconNames.SAD)
    music.play(music.builtin_playable_sound_effect(soundExpression.sad), music.PlaybackMode.IN_BACKGROUND)
input.on_button_pressed(Button.B, on_button_pressed_b)
` },
  { week: 1, name: "Dice", what: "shake it for a number from 1 to 6.", from: "The tour, step 3", code:
`def on_gesture_shake():
    basic.show_number(randint(1, 6))
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
` },
  { week: 1, name: "Light level meter", what: "bars that grow as it gets lighter.", from: "The tour, step 4", code:
`def on_forever():
    led.plot_bar_graph(input.light_level(), 255)
basic.forever(on_forever)
` },
  { week: 1, name: "Clap", what: "a clap shows a heart.", from: "The tour, step 4", code:
`def on_sound_loud():
    basic.show_icon(IconNames.HEART)
    basic.pause(500)
    basic.clear_screen()
input.on_sound(DetectedSound.LOUD, on_sound_loud)
` },
  { week: 1, name: "Sound meter", what: "bars that grow as it gets louder.", from: "The tour, step 4", code:
`def on_forever():
    led.plot_bar_graph(input.sound_level(), 255)
basic.forever(on_forever)
` },
  { week: 1, name: "Tickle me", what: "touch the gold logo, and it giggles.", from: "The tour, step 4", code:
`def on_logo_pressed():
    music.play(music.builtin_playable_sound_effect(soundExpression.giggle), music.PlaybackMode.IN_BACKGROUND)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
` },
  { week: 1, name: "Micro chat, with a sound", what: 'A sends "hi" to a friend\'s micro:bit, which plays a sound as it shows it. Put it on both.', from: "The tour, steps 5 and 6", code:
`def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    music.play(music.builtin_playable_sound_effect(soundExpression.hello), music.PlaybackMode.IN_BACKGROUND)
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)

${GROUP}` },
  { week: 1, name: "Night light", what: "when it's dark, the lights come on.", from: "Invent a machine", code:
`def on_forever():
    if input.light_level() < 50:
        basic.show_icon(IconNames.HEART)
    else:
        basic.clear_screen()
basic.forever(on_forever)
` },
  { week: 1, name: "Grumpy thermometer", what: "A shows the temperature; too hot, and it's sad.", from: "Invent a machine", code:
`def on_button_pressed_a():
    basic.show_number(input.temperature())
    if input.temperature() > 25:
        basic.show_icon(IconNames.SAD)
        music.play(music.builtin_playable_sound_effect(soundExpression.sad), music.PlaybackMode.IN_BACKGROUND)
input.on_button_pressed(Button.A, on_button_pressed_a)
` },
  { week: 1, name: "Clap counter", what: "each clap adds 1, A shows how many, shake starts again.", from: "Invent a machine", code:
`def on_sound_loud():
    global claps
    claps += 1
input.on_sound(DetectedSound.LOUD, on_sound_loud)

def on_button_pressed_a():
    basic.show_number(claps)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_gesture_shake():
    global claps
    claps = 0
    basic.show_icon(IconNames.YES)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

claps = 0
` },
  { week: 1, name: "Mood dice", what: "shake it for a random face, each with its own sound.", from: "Invent a machine", code:
`def on_gesture_shake():
    mood = randint(1, 3)
    if mood == 1:
        basic.show_icon(IconNames.HAPPY)
        music.play(music.builtin_playable_sound_effect(soundExpression.happy), music.PlaybackMode.IN_BACKGROUND)
    elif mood == 2:
        basic.show_icon(IconNames.SAD)
        music.play(music.builtin_playable_sound_effect(soundExpression.sad), music.PlaybackMode.IN_BACKGROUND)
    else:
        basic.show_icon(IconNames.SURPRISED)
        music.play(music.builtin_playable_sound_effect(soundExpression.mysterious), music.PlaybackMode.IN_BACKGROUND)
input.on_gesture(Gesture.SHAKE, on_gesture_shake)
` },

  // ---------------- Week 2 ----------------
  { week: 2, name: "Send a message", what: 'A sends "hi", B sends a number, and the other micro:bit shows a picture for each number. Put it on both.', from: "Start here", code:
`def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(1)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)

def on_received_number(receivedNumber):
    if receivedNumber == 1:
        basic.show_icon(IconNames.HEART)
    else:
        basic.show_icon(IconNames.HAPPY)
radio.on_received_number(on_received_number)

${GROUP}` },
  { week: 2, name: "Fruit piano", what: "to try at home, with fruit: a banana on pin 1, an orange on pin 2, and the logo, each play a note (hold the GND orange). Its first note is Step 1's touch sensor.", from: "Today, step 1", code:
`def on_pin_pressed_p1():
    music.play_tone(262, music.beat(BeatFraction.WHOLE))
input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)

def on_pin_pressed_p2():
    music.play_tone(330, music.beat(BeatFraction.WHOLE))
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)

def on_logo_pressed():
    music.play_tone(392, music.beat(BeatFraction.WHOLE))
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)
` },
  { week: 2, name: "Light strip: red", what: "the whole strip red: the light strip guide's Step 1.", from: "Today, step 3", extension: "neopixel", code:
`${STRIP}strip.show_color(neopixel.colors(NeoPixelColors.RED))
` },
  { week: 2, name: "Light strip: rainbow chase", what: "a rainbow that moves along the strip: the light strip guide's Step 2.", from: "More", extension: "neopixel", code:
`${STRIP}strip.show_rainbow(1, 360)

def on_forever():
    strip.rotate(1)
    strip.show()
    basic.pause(100)
basic.forever(on_forever)
` },
  { week: 2, name: "Light strip: twinkle", what: "a green tree with white sparkles: Step 3.", from: "More", extension: "neopixel", code:
`${STRIP}strip.show_color(neopixel.colors(NeoPixelColors.GREEN))

def on_forever():
    spot = randint(0, strip.length() - 1)
    strip.set_pixel_color(spot, neopixel.colors(NeoPixelColors.WHITE))
    strip.show()
    basic.pause(100)
    strip.set_pixel_color(spot, neopixel.colors(NeoPixelColors.GREEN))
    strip.show()
basic.forever(on_forever)
` },
  { week: 2, name: "Light strip: candy cane", what: "red and white stripes that march along: Step 3.", from: "More", extension: "neopixel", code:
`${STRIP}for index in range(strip.length()):
    if index % 2 == 0:
        strip.set_pixel_color(index, neopixel.colors(NeoPixelColors.RED))
    else:
        strip.set_pixel_color(index, neopixel.colors(NeoPixelColors.WHITE))

def on_forever():
    strip.rotate(1)
    strip.show()
    basic.pause(300)
basic.forever(on_forever)
` },
  { week: 2, name: "Light strip: fill up", what: "gold lights come on one at a time, then all go off: Step 3.", from: "More", extension: "neopixel", code:
`${STRIP}
def on_forever():
    for index in range(strip.length()):
        strip.set_pixel_color(index, neopixel.rgb(255, 180, 0))
        strip.show()
        basic.pause(80)
    basic.pause(1000)
    strip.clear()
    strip.show()
basic.forever(on_forever)
` },
  { week: 2, name: "Light strip: buttons and shake", what: "A switches between rainbow, twinkle and calm red, B dims it, and a shake sparkles: Step 4.", from: "More", extension: "neopixel", code:
`def start_pattern():
    if mode == 0:
        strip.show_rainbow(1, 360)
    elif mode == 1:
        strip.show_color(neopixel.colors(NeoPixelColors.GREEN))
    else:
        strip.show_color(neopixel.colors(NeoPixelColors.RED))

def on_button_pressed_a():
    global mode
    mode += 1
    if mode > 2:
        mode = 0
    basic.show_number(mode)
    start_pattern()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global bright
    if bright == 40:
        bright = 10
    else:
        bright = 40
    strip.set_brightness(bright)
    strip.show()
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_gesture_shake():
    for index in range(3):
        strip.set_pixel_color(randint(0, strip.length() - 1), neopixel.colors(NeoPixelColors.WHITE))
    strip.show()
    basic.pause(300)
    start_pattern()
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def on_forever():
    if mode == 0:
        strip.rotate(1)
        strip.show()
        basic.pause(100)
    elif mode == 1:
        spot = randint(0, strip.length() - 1)
        strip.set_pixel_color(spot, neopixel.colors(NeoPixelColors.WHITE))
        strip.show()
        basic.pause(100)
        strip.set_pixel_color(spot, neopixel.colors(NeoPixelColors.GREEN))
        strip.show()
    else:
        basic.pause(100)
basic.forever(on_forever)

mode = 0
bright = 40
strip = neopixel.create(DigitalPin.P1, 30, NeoPixelMode.RGB)
strip.set_brightness(bright)
start_pattern()
` },
  { week: 2, name: "A remote alarm", what: "the door sensor on pin 2 and GND: a tick when it's shut, a cross when it opens, and ALARM by radio sets off a skull, a siren and red flashes on the micro:bit with the light strip. Put it on both.", from: "Today, step 4", extension: "neopixel", code:
`def on_pin_pressed_p2():
    basic.show_icon(IconNames.YES)
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)

def on_pin_released_p2():
    basic.show_icon(IconNames.NO)
    radio.send_string("ALARM")
input.on_pin_released(TouchPin.P2, on_pin_released_p2)

def on_received_string(receivedString):
    basic.show_icon(IconNames.SKULL)
    for index in range(4):
        strip.show_color(neopixel.colors(NeoPixelColors.RED))
        music.play_tone(880, music.beat(BeatFraction.HALF))
        strip.clear()
        strip.show()
        music.play_tone(440, music.beat(BeatFraction.HALF))
radio.on_received_string(on_received_string)

${GROUP}${STRIP}` },
  { week: 2, name: "A door alarm", what: "the remote alarm without the light strip: the door sensor on pin 2 and GND, and OPEN by radio sets off a skull and a siren on your partner's micro:bit. Put it on both.", from: "Today, step 4", code:
`def on_pin_pressed_p2():
    basic.show_icon(IconNames.YES)
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)

def on_pin_released_p2():
    basic.show_icon(IconNames.NO)
    radio.send_string("OPEN")
input.on_pin_released(TouchPin.P2, on_pin_released_p2)

def on_received_string(receivedString):
    basic.show_icon(IconNames.SKULL)
    for index in range(4):
        music.play_tone(880, music.beat(BeatFraction.HALF))
        music.play_tone(440, music.beat(BeatFraction.HALF))
radio.on_received_string(on_received_string)

${GROUP}` },
  { week: 2, name: "Pressure pad: a doormat alarm", what: "press the card and foil pad (pin 1 and GND) and it shows a face and plays a sound, then tells your partner's micro:bit by radio. Put it on both.", from: "More", code:
`def on_pin_pressed_p1():
    basic.show_icon(IconNames.SURPRISED)
    music.play(music.builtin_playable_sound_effect(soundExpression.hello), music.PlaybackMode.IN_BACKGROUND)
    radio.send_string("Someone's here!")
input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)

def on_received_string(receivedString):
    basic.show_string(receivedString)
radio.on_received_string(on_received_string)

${GROUP}` },
  { week: 2, name: "Remote control", what: "A sends 1 and B sends 2, and the micro:bit with the strip turns it red or green. Put it on both.", from: "More", extension: "neopixel", code:
`def on_button_pressed_a():
    radio.send_number(1)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    radio.send_number(2)
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_received_number(receivedNumber):
    if receivedNumber == 1:
        strip.show_color(neopixel.colors(NeoPixelColors.RED))
    elif receivedNumber == 2:
        strip.show_color(neopixel.colors(NeoPixelColors.GREEN))
radio.on_received_number(on_received_number)

${GROUP}${STRIP}` },
  { week: 2, name: "Lights that hear a message", what: "A sends a message, and the strip flashes when one arrives. Put it on both.", from: "More", extension: "neopixel", code:
`def on_button_pressed_a():
    radio.send_string("hi")
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_received_string(receivedString):
    for index in range(3):
        strip.show_color(neopixel.colors(NeoPixelColors.WHITE))
        basic.pause(400)
        strip.clear()
        strip.show()
        basic.pause(400)
radio.on_received_string(on_received_string)

${GROUP}${STRIP}` },
  { week: 2, name: "Long-distance piano", what: "touch pin 1 or pin 2 (or tap a fruit clipped to it), and your partner's micro:bit plays the note (Middle C is 262, E 330, G 392). Put it on both.", from: "More", code:
`def on_pin_pressed_p1():
    radio.send_number(262)
input.on_pin_pressed(TouchPin.P1, on_pin_pressed_p1)

def on_pin_pressed_p2():
    radio.send_number(330)
input.on_pin_pressed(TouchPin.P2, on_pin_pressed_p2)

def on_logo_pressed():
    radio.send_number(392)
input.on_logo_event(TouchButtonEvent.PRESSED, on_logo_pressed)

def on_received_number(receivedNumber):
    music.play_tone(receivedNumber, music.beat(BeatFraction.WHOLE))
radio.on_received_number(on_received_number)

${GROUP}` },
];

// A new project with its name, switched to Python (as MakeCode.newProject does, but named).
async function namedProject(mc, name) {
  const p = mc.page;
  await p.goto("https://makecode.microbit.org/", { waitUntil: "domcontentloaded", timeout: 120000 });
  await p.waitForSelector(".newprojectcard", { timeout: 120000 });
  await sleep(500);
  await p.click(".newprojectcard");
  await sleep(800);
  await p.keyboard.press("Control+A");
  await p.keyboard.type(name);
  await p.keyboard.press("Enter");
  await p.waitForSelector(".blocklySvg", { timeout: 120000 });
  await sleep(1500);
  await p.keyboard.press("Escape");
  await sleep(800);
  await p.locator("i.icon.chevron.down").filter({ visible: true }).first().click();
  await sleep(700);
  await p.getByText("Python", { exact: true }).filter({ visible: true }).last().click();
  await p.waitForSelector(".monaco-editor .view-lines", { state: "attached", timeout: 60000 });
  await sleep(2000);
  await p.evaluate(() => {
    window.__checks = 0;
    monaco.editor.onDidChangeMarkers((uris) => { if (uris.some((u) => String(u).endsWith("main.py"))) window.__checks++; });
  });
}

// Share: publishes the project and gives back its link.
// The code goes in again first: MakeCode's flip back to Python can spoil it (strip.length() comes back as len(strip)(), which won't turn into blocks).
async function share(mc, code) {
  const p = mc.page;
  await mc.setCode(code);
  await p.getByText("Blocks", { exact: true }).filter({ visible: true }).first().click();
  await p.waitForSelector(".blocklyBlockCanvas", { state: "attached", timeout: 60000 });
  await sleep(2500);
  await p.locator(".shareproject").filter({ visible: true }).first().click();
  await sleep(2000);
  await p.locator("[role=dialog] button").filter({ hasText: "Share Project" }).filter({ visible: true }).last().click();
  await p.waitForSelector("img.qrcode-image", { timeout: 60000 });
  await sleep(1000);
  return p.locator("input[aria-label='Your shareable project link']").inputValue();
}

function writePages(links, linkedOnly = false) {
  for (const week of [1, 2]) {
    // Grouped in the order of the week's page: Start here, then Today's steps in order, then More, then the rest.
    const rank = (f) => f === "Start here" ? 0 : /^Today, step (\d+)/.test(f) ? Number(f.match(/^Today, step (\d+)/)[1]) : f === "More" ? 100 : 50;
    const items = PROJECTS.map((x, i) => [x, i]).filter(([x]) => x.week === week && (!linkedOnly || links[x.name]))
      .sort(([a, i], [b, j]) => rank(a.from) - rank(b.from) || i - j).map(([x]) => x);
    const lines = [
      `# Week ${week} · micro:bits: Blocks to Python`,
      `## The finished projects`,
      `Missed this class, or want to carry on at home? Every project from [Week ${week}'s page](../week_${week}.md), finished. Each link opens it in MakeCode, in Blocks: click **Edit** to change it, then try it in the simulator or [download it](../../connecting.md). Try building it yourself first: the fun's in making it.`,
      "",
      `*Made by \`Microbit/tools/code_tests/make_share_links.js\`: change the programs there, and rerun it. Don't edit this page by hand.*`,
      "",
    ];
    if (week === 1) lines.push("MakeCode's own tutorials under **More** (Coin Flipper, Hot Potato and the rest) aren't here: each one shows its blocks as you go.", "");
    if (week === 2) lines.push("The radio ones need the same program on both micro:bits, with your pair's radio group number in place of 1. The light strip ones need the strip clipped on: see [the light strip guide](../christmas_lights.md#wiring-it-up).", "");
    let from = null;
    for (const x of items) {
      if (x.from !== from) { from = x.from; lines.push(`### ${from}`); }
      const url = links[x.name] && links[x.name].url;
      lines.push(`- **${url ? `[${x.name}](${url})` : x.name}:** ${x.what}`);
    }
    lines.push("", "---", "", `Back to [Week ${week}'s page](../week_${week}.md).`, "");
    fs.writeFileSync(path.join(COURSE, "tutorials", `w${week}_finished_projects.md`), lines.join("\n"));
    console.log(`wrote tutorials/w${week}_finished_projects.md`);
  }
}

(async () => {
  const checkOnly = process.argv.includes("--check");
  const links = fs.existsSync(LINKS) ? JSON.parse(fs.readFileSync(LINKS, "utf8")) : {};
  if (process.argv.includes("--pages")) { writePages(links, true); return; }
  const browser = await launch();
  const problems = [];
  try {
    const only = process.argv.includes("--only") ? process.argv[process.argv.indexOf("--only") + 1] : null;
    for (const x of PROJECTS) {
      if (only && x.name !== only) continue;
      const h = hash(x.name + "\n" + x.code);
      if (!checkOnly && links[x.name] && links[x.name].hash === h) { console.log(`same  ${x.name}`); continue; }
      const page = await newPage(browser);
      const mc = new MakeCode(page);
      try {
        await namedProject(mc, x.name);
        if (x.extension) await mc.addExtension(x.extension);
        await mc.setCode(x.code);
        const errors = await mc.errors();
        const { grey } = await mc.flip(x.code);
        if (errors.length || grey) { problems.push(`${x.name}: ${errors.join("; ")}${grey ? " grey blocks" : ""}`); console.log(`FAIL  ${x.name}`); continue; }
        if (checkOnly) { console.log(`ok    ${x.name}`); continue; }
        const url = await share(mc, x.code);
        if (!/^https:\/\/makecode\.microbit\.org\/_/.test(url)) { problems.push(`${x.name}: odd link ${url}`); continue; }
        links[x.name] = { hash: h, url };
        fs.writeFileSync(LINKS, JSON.stringify(links, null, 2) + "\n");
        console.log(`made  ${x.name}  ${url}`);
      } catch (e) {
        if (process.env.SHOT) await page.screenshot({ path: process.env.SHOT }).catch(() => {});
        problems.push(`${x.name}: ${e.message.split("\n")[0]}`);
        console.log(`FAIL  ${x.name}`);
      } finally { await page.context().close(); }
    }
  } finally { await browser.close(); }
  if (!checkOnly) writePages(links);
  if (problems.length) { console.log(`\n${problems.length} problem(s):\n- ${problems.join("\n- ")}`); process.exit(1); }
  console.log("\nOK");
})();
