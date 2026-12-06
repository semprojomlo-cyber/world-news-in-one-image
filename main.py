"""Sum up 5 December's world news in one image — make.fun entry.

Running this program draws a newspaper front page that sums up the
world news of Saturday 5 December 2026 and saves it to
/output/entry.png (1024x1024, under the 1 MiB gate).
"""

import os

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
ACCENT = (164, 32, 40)
GREY = (90, 86, 78)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(d, text, fnt, width):
    # Pixel-accurate greedy wrapping against the real font metrics.
    out = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    out.append(cur)
                cur = w
        if cur:
            out.append(cur)
    return out


def story(d, x, y, w, kicker, headline, body, hsize=27, bsize=19):
    d.text((x, y), kicker.upper(), font=font(SANS_B, 15), fill=ACCENT)
    y += 22
    for ln in wrap(d, headline, font(SERIF_B, hsize), w):
        d.text((x, y), ln, font=font(SERIF_B, hsize), fill=INK)
        y += hsize + 4
    y += 2
    for ln in wrap(d, body, font(SERIF, bsize), w):
        d.text((x, y), ln, font=font(SERIF, bsize), fill=(45, 43, 38))
        y += bsize + 5
    return y


def draw_front_page():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)
    M = 46  # margin

    # Masthead.
    title = "THE WORLD IN ONE PAGE"
    f = font(SERIF_B, 57)
    d.text(((SIZE - d.textlength(title, font=f)) / 2, 30), title, font=f, fill=INK)
    sub = "Saturday · 5 December 2026 · The day's world news, summed up in a single image"
    f = font(SANS, 20)
    d.text(((SIZE - d.textlength(sub, font=f)) / 2, 104), sub, font=f, fill=GREY)
    d.rectangle([M, 140, SIZE - M, 146], fill=INK)
    d.rectangle([M, 150, SIZE - M, 152], fill=INK)

    # Lead story, full width.
    y = 168
    d.text((M, y), "LEAD STORY · EUROPE", font=font(SANS_B, 16), fill=ACCENT)
    y += 26
    for ln in wrap(d, "Russia's overnight barrage on Ukraine kills at least 12",
                   font(SERIF_B, 44), SIZE - 2 * M):
        d.text((M, y), ln, font=font(SERIF_B, 44), fill=INK)
        y += 52
    y += 4
    lead = ("Some 123 drones and 25 cruise missiles rained down overnight; ballistic missiles "
            "killed four in Kyiv and Kaniv and damaged a key Dnipro dam near Kharkiv, as the EU "
            "said Russia's attacks on civilians could amount to war crimes.")
    for ln in wrap(d, lead, font(SERIF, 22), SIZE - 2 * M):
        d.text((M, y), ln, font=font(SERIF, 22), fill=(45, 43, 38))
        y += 29
    y += 14
    d.rectangle([M, y, SIZE - M, y + 2], fill=GREY)
    y += 18

    # Three columns of the rest of the day.
    colw = (SIZE - 2 * M - 2 * 26) // 3
    xs = [M, M + colw + 26, M + 2 * (colw + 26)]
    y1 = story(d, xs[0], y, colw, "Pakistan", "Mine siege ends at Reko Diq",
               "The siege at the Balochistan copper-gold mine is over: eight hostages and all "
               "seven gunmen are dead, one soldier was killed, and 1,000 staff were evacuated.")
    y1 = story(d, xs[0], y1 + 14, colw, "China", "Tunnel fire kills 26",
               "A truck blaze inside the Jikeng tunnel on the Shenyang–Haikou expressway in "
               "Fujian trapped and killed at least 26 people.")
    y2 = story(d, xs[1], y, colw, "United States", "First military execution in six decades",
               "The US military executed Fort Hood shooter Nidal Hasan by firing squad after "
               "the Supreme Court refused a stay — its first execution in over 60 years.")
    y2 = story(d, xs[1], y2 + 14, colw, "Sport", "Chelsea stun Liverpool 3–0",
               "Chelsea beat Liverpool 3–0, Manchester United ended their winless run, and "
               "England's women sealed a World Cup spot.")
    y3 = story(d, xs[2], y, colw, "Middle East", "F-16 down near Hormuz, pilot safe",
               "A US F-16 crashed near the Strait of Hormuz and its pilot was rescued, as Iran "
               "claimed five tankers were hit — a claim not yet verified.")
    y3 = story(d, xs[2], y3 + 14, colw, "Russia", "Blast at Sarov nuclear centre",
               "Five people died in an explosion at Russia's Sarov nuclear centre; officials "
               "indicated no radiation was released.")

    # Footer briefs.
    fy = max(y1, y2, y3) + 16
    d.rectangle([M, fy, SIZE - M, fy + 2], fill=GREY)
    fy += 14
    briefs = ("IN BRIEF — Gambia votes, with Isatou Touray the first woman candidate · Seoul court cuts "
              "ex-president Yoon's sentence to 23 years · MI6 chief calls for an AI crisis hotline with "
              "China · Trump names Mike Waltz press secretary · Eurovision legend Ralph Siegel dies at 81 · "
              "Leaflets calling for elections rain over Havana")
    for ln in wrap(d, briefs, font(SANS, 18), SIZE - 2 * M):
        d.text((M, fy), ln, font=font(SANS, 18), fill=GREY)
        fy += 25
    return img


def main() -> None:
    img = draw_front_page()
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png", optimize=True)


if __name__ == "__main__":
    main()
