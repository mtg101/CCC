"""Fetch a picture of what each week's Raspberry Pi project makes, for handout.md.

The pictures are the Raspberry Pi Foundation's, from each project's GitHub repo
(raspberrypilearning/<project>), shared under CC BY-SA 4.0: the handout credits them
under each picture. Rerun this to fetch them again (say, after a project's picture
changes, or to swap a project); change the list below, never the pictures by hand.

    python "Intro Scratch Course/tools/fetch_project_pictures.py"
"""
import pathlib
import urllib.request

# week: (repo, picture in the repo's en/images folder)
PICTURES = {
    1: ("ghostbusters", "showcase-static.png"),
    2: ("lost-in-space", "showcase_static.png"),
    3: ("editor-boat-race", "boat_race_demo.png"),
    4: ("beat-the-goalie", "goalie-final.png"),
    5: ("chatbot", "banner.png"),
}

OUT = pathlib.Path(__file__).resolve().parent.parent / "images"


def main():
    OUT.mkdir(exist_ok=True)
    for week, (repo, name) in PICTURES.items():
        url = f"https://raw.githubusercontent.com/raspberrypilearning/{repo}/master/en/images/{name}"
        data = urllib.request.urlopen(url, timeout=60).read()
        if not data.startswith(b"\x89PNG"):
            raise SystemExit(f"{url} isn't a PNG")
        file = OUT / f"week_{week}_{repo}.png"
        file.write_bytes(data)
        print(f"wrote {file.name} ({len(data) // 1024} KB)")


if __name__ == "__main__":
    main()
