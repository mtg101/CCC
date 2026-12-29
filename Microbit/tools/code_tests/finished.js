// The finished code pages (tutorials/wN_finished_code.md): each tutorial's finished program, for students who
// missed a class or want to play at home. Each entry names a case in cases.js, so the code on those pages is
// exactly the code the tests run. make_finished_code.js writes the pages from this list; test_code.js checks
// they still match (rerun make_finished_code.js after changing a tutorial or this list).
//
// Only the tutorials' own programs, plus one answer to each week's Your turn (its page gives no code, so anyone who
// missed it still has one): no challenge answers (they stay challenges), no bug hunts or
// "read the code" puzzles (the code's already on their pages, and the point is working it out).
//   [case name, title on the page, the tutorial it comes from, and a note if it needs one]

module.exports = {
  3: { editor: "makecode", entries: [
    ["Week 3 Start here: the dice", "Start here: the dice", "week_3.md"],
    ["Week 3 Type one yourself", "Type one yourself", "week_3.md"],
    ["Week 3 A hungry pet: button B, and if", "A hungry pet (with button B)", "tutorials/w3_hungry_pet.md"],
    ["Week 3 Pet project: step 5", "A pet to look after (all five steps)", "tutorials/w3_pet_project.md"],
    ["Week 3 Your turn: shake it", "Your turn: shake it (one answer: yours can be different)", "tutorials/w3_pet_project.md"],
  ] },
  4: { editor: "makecode", entries: [
    ["Week 4 Start here: codebook[1]", "Part 1: what's a list?", "week_4.md"],
    ["Week 4 A codebook", "A codebook, two ways (the Python one)", "tutorials/w4_codebook.md"],
    ["Week 4 A whole message", "A whole message", "tutorials/w4_secret_message.md"],
    ["Week 4 Spy radio: a cipher with a key", "Spy radio: the double cipher", "tutorials/w4_spy_radio.md"],
    ["Week 4 Spy radio: the listeners", "Spy radio: the listeners' micro:bit", "tutorials/w4_spy_radio.md"],
    ["Week 4 Caesar's cipher, with letters", "Caesar's own cipher, with letters", "tutorials/w4_caesar.md"],
    ["Week 4 A magic 8-ball", "A magic 8-ball", "tutorials/w4_magic_8ball.md"],
    ["Week 4 Race 1: everything twice as fast", "Two races: everything twice as fast", "tutorials/w4_two_races.md"],
    ["Week 4 Race 2: the 7 times table", "Two races: the 7 times table", "tutorials/w4_two_races.md"],
    ["Week 4 Loops and lists: a loop", "Loops and lists: a loop", "tutorials/w4_loops_and_lists.md"],
    ["Week 4 Loops and lists: a tune from a list", "Loops and lists: a tune from a list", "tutorials/w4_loops_and_lists.md"],
    ["Week 4 Loops and lists: a loop inside a loop", "Loops and lists: a loop inside a loop", "tutorials/w4_loops_and_lists.md"],
    ["Week 4 Loops and lists: a list of pictures (IconNames.DUCK)", "Loops and lists: a list of pictures", "tutorials/w4_loops_and_lists.md"],
    ["Week 4 Your turn: a list of names", "Your turn: a list of names (one answer: yours can be different)", "tutorials/w4_loops_and_lists.md"],
    ["Week 4 Copy me: step 4", "Copy me: a memory game (all four steps)", "tutorials/w4_copy_me.md"],
    ["Week 4 More jobs: a waving stick person", "More jobs: a waving stick person", "tutorials/w4_more_jobs.md"],
    ["Week 4 More jobs: a combo score", "More jobs: a combo score", "tutorials/w4_more_jobs.md"],
    ["Week 4 More jobs: sparkle (led.toggle)", "More jobs: sparkles", "tutorials/w4_more_jobs.md"],
  ] },
  5: { editor: "micropython", entries: [
    ["Week 5 Start here: make it talk", "Start here: make it talk", "week_5.md"],
    ["Week 5 What's different: the button loop", "What's different: the button loop", "tutorials/w5_whats_different.md"],
    ["Week 5 A talking magic 8-ball", "A talking magic 8-ball", "tutorials/w5_talking_8ball.md"],
    ["Week 5 Your turn: press A to ask", "Your turn: press A to ask (one answer: yours can be different)", "tutorials/w5_talking_8ball.md"],
    ["Week 5 When it goes wrong: print", "When it goes wrong: the 8-ball with print", "tutorials/w5_when_it_goes_wrong.md"],
    ["Week 5 The light strip, in Python", "The light strip, in Python", "tutorials/w5_light_strip.md", "Needs the light strip clipped on, as its tutorial shows."],
    ["Week 5 Talking adventure: step 4", "A talking adventure (Steps 1 to 4)", "tutorials/w5_story.md"],
    ["Week 5 Real Python: ready-made animations", "Real Python: ready-made animations", "tutorials/w5_real_python_tricks.md"],
    ["Week 5 Real Python: pictures with brightness", "Real Python: pictures with brightness", "tutorials/w5_real_python_tricks.md"],
    ["Week 5 Real Python: enormous numbers", "Real Python: enormous numbers", "tutorials/w5_real_python_tricks.md"],
    ["Week 5 Real Python: word tricks", "Real Python: word tricks", "tutorials/w5_real_python_tricks.md"],
    ["Week 5 Real Python: a dictionary", "Real Python: a dictionary", "tutorials/w5_real_python_tricks.md"],
    ["Week 5 Make it sing", "Make it sing", "tutorials/w5_sing.md"],
    ["Week 5 Log data like a scientist", "Log data like a scientist", "tutorials/w5_data_log.md"],
  ] },
  6: { editor: "micropython", entries: [
    ["Week 6 The beacon", "The beacon", "tutorials/w6_beacon.md"],
    ["Week 6 The beacon: your own animation (built-in images)", "Your turn: your own animation (one answer: yours can be different)", "tutorials/w6_beacon.md"],
    ["Week 6 Detector steps 1 to 6, put together as the tutorial says", "Your detector, finished (Steps 1 to 6)", "tutorials/w6_detector.md", "Needs a beacon (The beacon, above) on another micro:bit, with the same group number. Change NEAR and FAR to your own measurements."],
    ["Week 6 Tests: they pass", "Tests that check your code for you", "tutorials/w6_tests.md"],
  ] },
};
