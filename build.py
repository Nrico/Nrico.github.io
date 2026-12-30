#!/usr/bin/env python3
"""Writes index.html. Edit the lists below, then run: python3 build.py"""
import html
import pathlib

GH = "https://github.com/Nrico/"
PAGES = "https://nrico.github.io/"


def item(name, picture, text, repo, action="Open", url=None, alt=""):
    return dict(name=name, picture=picture, text=text, url=url or PAGES + repo + "/", repo=repo, action=action, alt=alt)


SECTIONS = [
    ("browser", "Open in your browser", "Nothing to buy or install.", [
        item("Ukulele Buddy", "ukulele-buddy", "Hear a song, strum along, or let it listen while you play.", "ukulele-buddy", "Play", alt="The songbook page with a drawing of a ukulele"),
        item("Ridgeline", "ridgeline", "Pick a landscape and a band starts playing. Play or hum over it, and keep the bits you like.", "ridgeline", "Play", alt="A night desert drawn from the music, above two loops and the play controls"),
        item("MIDI Instruments", "midi-instruments", "Two synths, two grooveboxes and a light show. Plug in a MIDI keyboard or use your computer keys.", "midi-instruments", "Play", alt="A groovebox with lit pads, knobs and piano keys"),
        item("Soniquete", "soniquete", "Pick a flamenco style and sing over it, with the count, a guide voice and Spanish verses to follow.", "soniquete", "Sing", alt="A red and cream polka-dot dress drawn from the music, above a row of twelve counts and a Spanish verse"),
        item("Compás", "compas", "A flamenco band you direct. Move palmas, cajón, guitar and bass through a song without losing the compás.", "compas", "Play", alt="A grid of glowing palmas, guitar and bass clips"),
        item("Singing Tools", "singing-tools", "Loop your voice, hum a ukulele song, or see your pitch. Five tools, and nothing is uploaded.", "singing-tools", "Sing", alt="Loops of a recorded voice playing in glowing tiles"),
        item("Workday Seven", "workday-seven", "A seven-minute movement break you can do in your office with the door shut.", "workday-seven", "Start", alt="An illustrated office worker doing jumping jacks beside a closed door"),
        item("Computer Confidence", "computer-confidence", "Five short games that teach the mouse, files, typing and staying safe.", "computer-confidence", "Play", alt="A list of beginner computer games"),
        item("Analog Instruments", "analog-instruments", "A working slide rule, abacus, sextant and more, with the mechanisms showing.", "analog-instruments", "Explore", alt="An index of historical instruments"),
        item("Linocut Cutter", "linocut", "Turns a black and white drawing into a cutting file for a desktop CNC.", "linocut-cutter", "Open", alt="A simulated carved block beside the print it makes"),
        item("TinyTask", "tinytask", "Simple browser tools for everyday tasks: clean up text, fix spreadsheets and make documents.", "tinytask", "Open", "https://tinytask.tech/", alt="A cardboard desk illustration for TinyTask with a folder, clipboard and lamp"),
    ]),
    ("s3", "Put on a LOLIN S3 Mini Pro", "One small board with a tiny screen, three buttons and a motion sensor. Each project installs from its web page with a USB cable.", [
        item("Neon games", "neon-installer", "Seventeen games in three collections: arcade, Miami and space.", "neon-games", "Install", alt="Three neon game collections side by side"),
        item("Forest Friends", "forest-friends", "A meadow of little animals that carry on without you.", "forest-friends", "Install", alt="Drawings of woodland animals in a meadow"),
        item("Curls", "curls", "A character with springy hair who reacts when you move the board.", "curls", "Install", alt="A curly-haired character on the board's screen"),
        item("Pocket Explorer", "pocket-explorer", "Travel tools and a radio creature game, with a bigger view on your phone.", "pocket-explorer", "Install", alt="The board beside its phone page"),
        item("FM Worlds", "fm-worlds", "Music that writes itself. Tilt the board to steer it and listen on your phone.", "fm-worlds", "Install", alt="The board beside its glowing phone page"),
        item("Motion Garden", "motion-garden", "An instrument you play by moving it, with your phone as the speaker.", "motion-garden", "Install", alt="The board beside its phone page"),
        item("Molecule Sim", "molecule-sim", "Eleven little simulations of molecules, waves and patterns.", "molecule-sim", "Install", alt="Six colorful simulation screens"),
        item("Spell Wand", "spell-wand", "An odd-shaped wand with an infrared tip for tracing spells at the parks, and lessons to train at home.", "spell-wand", "Install", alt="A LOLIN S3 Mini Pro board diagram showing its infrared tip and a Wingardium Leviosa spell screen"),
    ]),
    ("boards", "Put on other small screens", "Each page says which board to buy.", [
        item("Yellow Board Instruments", "cyd-instruments", "A touch piano, slide pad and drum pad that play through a Bluetooth speaker.", "cyd-instruments", "Install", alt="Three touch instruments on yellow boards"),
        item("Cell Life", "cell-life", "A drop of pond water where cells feed, divide and catch viruses.", "cell-life", "Install", alt="Cells moving on a small dark screen"),
        item("Pico Aquarium", "pico-aquarium", "A fish tank where everything hunts, breeds and dies on its own. Runs in your browser too.", "pico-aquarium", "Watch", alt="A green pixel predator with a red eye chasing a school of small fish"),
        item("Desk Companion", "desk-companion", "A character with big eyes who asks small questions and remembers the answers.", "desk-companion", "See how", GH + "desk-companion", alt="Two square eyes above the question: movie marathon or a quiet read this evening?"),
        item("Screen Hub", "screenhub", "Runs all the little screens around your house from one Mac: weather, news, and notes written to fit.", "screenhub", "See how", GH + "screenhub", alt="Seven small screens showing weather, headlines and a calendar"),
        item("Pico Inky Art Engine", "inky-art", "An e-paper picture that draws itself a new artwork every minute.", "pico-inky-art-engine", "See how", GH + "pico-inky-art-engine", alt="A black and white pattern of looping curves"),
    ]),
    ("robots", "Robots to print and build", "Yeti Buddy is printed and working. An early beetle has been printed too. The rest are designed and simulated.", [
        item("Yeti Buddy", "yeti-buddy", "A white desk yeti with a tiny screen for a face. He turns to look around and his belly glows with his mood.", "yeti-buddy", "Meet him", alt="A printed white yeti on a wooden table, his face lit up and his belly glowing blue-violet"),
        item("Four-Servo Dog", "four-servo-dog", "A small dog you drive from your phone. No app to install.", "four-servo-dog", "See how", GH + "four-servo-dog"),
        item("One-Motor Dog", "one-motor-dog", "Press the button on its back and it trots off. No code, soldering or screws.", "one-motor-dog", "See how", GH + "one-motor-dog"),
        item("One-Motor Beetle", "one-motor-beetle", "Flip a switch and a single motor walks all four legs.", "one-motor-beetle", "See how", GH + "one-motor-beetle"),
        item("Two-Servo Walker", "two-servo-walker", "Four long legs and only two servos. Steer it from your keyboard.", "two-servo-walker", "See how", GH + "two-servo-walker"),
        item("Self-Charging Rover", "charging-rover", "A camera rover and the dock it charges at. The driving program is still to be written.", "charging-rover", "See how", GH + "charging-rover"),
        item("Snap-Together Arm", "snap-arm-esp32", "Picks up a cork and drops it in a saucer. Ordinary hobby servos, a tiny screen, and your phone to drive it.", "snap-arm-esp32", "See how", GH + "snap-arm-esp32"),
        item("Snap-Together Arm, CyberBrick version", "snap-arm-cyberbrick", "Two fingers close from the sides. Built on Bambu Lab's CyberBrick parts, with no soldering.", "snap-arm-cyberbrick", "See how", GH + "snap-arm-cyberbrick"),
    ]),
    ("print", "More to print and build", "", [
        item("Crank Toys", "crank-toys", "Four hand-cranked toys to 3D print and snap together: a jackalope, a Santa, a hippogriff and a snowy owl. New designs, tested in simulation so far.", "crank-toys", "Get the files", alt="Four crank toys on turned bases"),
        item("Robot Arm Teacher", "robot-arm", "Move a four-servo arm with your keyboard, record the poses, and watch it repeat them. Bring your own arm. Tested on a pretend board so far.", "RobotArm", "See how", GH + "RobotArm", alt="A red robot arm picking up a green block"),
    ]),
]


def card(p):
    e = html.escape
    code = "" if p["url"].startswith(GH) else f'<a class="code" href="{GH}{p["repo"]}" aria-label="Code for {e(p["name"])}">Code</a>'
    return f"""<li>
<a class="pic" href="{p['url']}" tabindex="-1" aria-hidden="true"><img src="images/{p['picture']}.jpg" width="960" height="600" alt="" loading="lazy"></a>
<h3>{e(p['name'])}</h3>
<p>{e(p['text'])}</p>
<p class="go"><a href="{p['url']}" aria-label="{e(p['action'])}: {e(p['name'])}">{e(p['action'])}</a>{code}</p>
</li>"""


def section(key, title, lead, items):
    lead = f"<p>{html.escape(lead)}</p>" if lead else ""
    return f"""<section class="{key}" id="{key}" aria-labelledby="{key}-h">
<div class="head"><h2 id="{key}-h">{html.escape(title)}</h2>{lead}</div>
<ul class="n{len(items)}">
{chr(10).join(card(i) for i in items)}
</ul>
</section>"""


root = pathlib.Path(__file__).resolve().parent
page = (root / "template.html").read_text().replace("<!-- SECTIONS -->", "\n".join(section(*s) for s in SECTIONS))
(root / "index.html").write_text(page)
print("index.html written,", sum(len(s[3]) for s in SECTIONS), "projects")
