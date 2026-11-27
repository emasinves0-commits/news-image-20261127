#!/usr/bin/env python3
"""Render the news-image-20261127 poster v2: 'Friday 27 November 2026 in one front page'.

v2 polish (27 Nov 2026 ~15:00 UTC): fixes the v1 defects (rough lead icons
redrawn, black-oval glitch in lead 3 removed, map + colour hierarchy
enriched) and raises density to the news-25 bar: 39 stories / 10 regions /
11 visual scenes. Fresh stories verified first-published 27 Nov 2026.
Deterministic: no timestamps in the image (the cut-off is a fixed string),
no randomness. Output: 1024x1024 RGB PNG, entry.png.

Structure (winner pattern from news-image-20261123/25 post-mortems):
3 leads + 10 smalls + 26 ALSO + data strip + UTC strip + DATE CHECK + pinned map
+ region bar + sources/certainty footer. 39 stories, 10 regions.
Legibility rule: no text below 10px; every line width-checked in code.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"
CUTOFF = "data to 15:00 UTC"

INK = (26, 26, 26)
PAPER = (247, 243, 234)
PAPER2 = (255, 252, 245)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (110, 105, 95)
LINE = (200, 192, 178)
CHIP = (232, 226, 212)

FONT_DIR = "/usr/share/fonts/truetype/noto/"
F_COND = FONT_DIR + "NotoSans-Condensed.ttf"
F_CONDB = FONT_DIR + "NotoSans-CondensedBold.ttf"
F_CONDEB = FONT_DIR + "NotoSans-CondensedExtraBold.ttf"
F_REG = FONT_DIR + "NotoSans-Regular.ttf"
F_BOLD = FONT_DIR + "NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


WARNINGS = []


def warn(msg):
    WARNINGS.append(msg)
    print("WARN:", msg)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines, warns if a single word is too wide."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            if draw.textlength(w, font=fnt) > max_w:
                warn(f"word too wide: {w!r}")
                lines.append(w)
            else:
                cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, max_w, max_lines=None, label=""):
    """Wrap text; warn if it exceeds max_lines or any line is too wide."""
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None and len(lines) > max_lines:
        warn(f"{label}: {len(lines)} lines > {max_lines}: {text[:60]!r}")
    return lines


# ---------------------------------------------------------------- stories
# Fields: n, region, pin headline (short), body, source, kind, lat, lon
# kind: lead | small | also. lat/lon for the map pin.
LEADS = [
    dict(n=1, region="MIDDLE EAST",
         head="IRAN DENIES KUWAIT STRIKE, BLAMES \u2018FALSE FLAG\u2019",
         body="Two Italian technicians are dead at a Kuwaiti air-defence station after drones hit it overnight. Kuwait blames Tehran; Iran denies any operation and accuses Kyiv of staging it to win Washington\u2019s favour.",
         src="Reuters / CNN / BBC / Fox", lat=29.3, lon=47.5),
    dict(n=2, region="MIDDLE EAST",
         head="HAMAS WEIGHS RESPONSE AS STRIKES KILL 9 IN GAZA",
         body="Overnight strikes kill nine, including the Hamas-appointed deputy education minister \u2014 a third straight night of attacks despite a year-old ceasefire. Netanyahu: about 80 Hamas fighters killed in a month.",
         src="Reuters", lat=31.4, lon=34.4),
    dict(n=3, region="EUROPE",
         head="TANKER CAPSIZES OFF IBIZA; SPAIN RACES TO STOP SPILL",
         body="A diesel tanker carrying up to 7,000 tonnes capsizes near Ibiza, killing one crew member. Spain scrambles to contain the fuel as the wreck threatens the island\u2019s coast.",
         src="BBC", lat=38.9, lon=1.4),
]

SMALLS = [
    dict(n=4, region="NORTH AMERICA",
         head="MUSK: TWO SPACEX SHARES FOR EVERY US CHILD",
         body="Elon Musk says every child in the US will get two shares in SpaceX.",
         src="The Hindu", lat=37.7, lon=-122.4),
    dict(n=5, region="NORTH AMERICA",
         head="TRUMP SEEKS PROBE INTO \u2018FAKE\u2019 GDP FIGURES",
         body="US growth revised to 4.3%; Trump calls it fake and demands a probe.",
         src="Mint", lat=38.9, lon=-77.0),
    dict(n=6, region="EUROPE",
         head="DEPARDIEU TO STAND TRIAL FOR ALLEGED RAPE",
         body="Depardieu to stand trial over the alleged rape of an actress in 2018.",
         src="BBC", lat=48.9, lon=2.3),
    dict(n=7, region="SOUTH ASIA",
         head="GUKESH, SINDAROV DRAW MARATHON GAME 3",
         body="Nothing separates the two after three games of the championship match.",
         src="India Today", lat=28.6, lon=77.2),
    dict(n=8, region="OCEANIA",
         head="NZ COALITION HOLDS 67 OF 131 SEATS",
         body="Coalition keeps a slim majority; 400,000 special votes counted.",
         src="Newstalk ZB", lat=-41.3, lon=174.8),
    dict(n=9, region="NORTH AMERICA",
         head="THANKSGIVING STORM LEAVES 500,000+ DARK",
         body="500,000+ lose power; hundreds of flights cancelled as 80 million travel.",
         src="Newstalk ZB", lat=40.7, lon=-74.0),
    dict(n=10, region="SOUTH ASIA",
         head="COURT: JUDGE MUST SIT TO CONFIRM SEIZURE",
         body="Court: a judicial member must sit to confirm a PMLA attachment.",
         src="Times of India", lat=28.6, lon=77.2),
    dict(n=11, region="SOUTH ASIA",
         head="CABINET CLEARS 11,000-CRORE EQUIPMENT PLAN",
         body="India approves a scheme to boost domestic construction-equipment output.",
         src="AIR", lat=28.6, lon=77.2),
    dict(n=12, region="EAST ASIA",
         head="KIM VOWS MORE NUCLEAR WEAPONS",
         body="Kim pledges more nuclear arms, rebuffing Trump\u2019s offer of talks.",
         src="Roundup", lat=39.0, lon=125.8),
    dict(n=13, region="EUROPE",
         head="EU LEADERS WEIGH UKRAINE AID",
         body="EU leaders discuss financial aid for Ukraine as the war grinds on.",
         src="Jagran Josh", lat=50.8, lon=4.4),
]

ALSO = [
    (14, "SOUTH ASIA", "Bangladesh Speaker: India \u2018weakened Pak in 1971, did not help Bengalis\u2019", "India Today", 23.8, 90.4),
    (15, "SOUTH ASIA", "SC: Bihar move illegal; early release of ex-MP Anand Mohan quashed", "Times of India", 25.6, 85.1),
    (16, "EUROPE", "Ferrari boss sets Hamilton and Leclerc a clear target after latest clash", "RacingNews365", 44.5, 10.9),
    (17, "EUROPE", "Germany arrests two Iraqis over synagogue attack plot", "Arab News", 52.5, 13.4),
    (18, "EUROPE", "Meloni talks tough on EU budget, warns Ukraine on Mediterranean strike", "Arab News", 41.9, 12.5),
    (19, "EUROPE", "Five European nations buy combat vehicles from BAE, Finland says", "Arab News", 60.2, 24.9),
    (20, "EUROPE", "Macron slams Le Pen \u2018arrogance\u2019 for acting \u2018already in charge\u2019", "Arab News", 48.9, 2.3),
    (21, "EUROPE", "Man guilty of attempted murder of 14, incl. 10 on London-bound train", "AP", 51.5, -0.1),
    (22, "EAST ASIA", "Hong Kong marks deadly fire anniversary with flowers and prayers", "Arab News", 22.3, 114.2),
    (23, "EAST ASIA", "China\u2019s drones are reshaping Asia\u2019s militaries", "Mint", 39.9, 116.4),
    (24, "SOUTH ASIA", "Nepal begins declaring 4,000 landslide missing dead", "Roundup", 28.4, 84.1),
    (25, "EUROPE", "Belgium opens Europe\u2019s largest satellite factory \u2014 500 a year", "Roundup", 50.8, 4.4),
    (26, "MIDDLE EAST", "Iraq raises oil exports to 3.6m barrels a day", "Roundup", 33.3, 44.4),
    (27, "EAST ASIA", "North Korea halts military aid to Moscow, Kyiv intel says", "Roundup", 39.0, 125.8),
    (28, "EUROPE", "Pro-monarchist Iran activists disrupt Paris event", "Arab News", 48.9, 2.3),
    (29, "EUROPE", "Ukrainian long-range strikes spreading across globe, monitor says", "Arab News", 50.5, 30.5),
    (30, "EUROPE", "Romania seeks bigger German role amid Russian provocations", "Arab News", 44.4, 26.1),
    (31, "LATIN AMERICA", "Rescued hostage recounts 17-hour Colombia supermarket siege", "Arab News", 4.7, -74.1),
    (32, "OCEANIA", "Barrett to captain All Blacks for first time, vs England", "Newstalk ZB", -41.3, 174.8),
    (33, "OCEANIA", "Second Test: NZ host India in Christchurch from 11am", "Newstalk ZB", -43.5, 172.6),
    (34, "NORTH AMERICA", "Claude turns artifacts into apps; Opus 5.6 lands", "Mashable", 37.7, -122.4),
    (35, "OCEANIA", "\u2018Black November\u2019: 1 in 3 NZ retailers upping sales", "Consumer NZ", -41.3, 174.8),
    # --- v2 additions (verified first-published 27 Nov 2026) ---
    (36, "AFRICA", "Suspected militants kill 13 soldiers in southwest Niger", "Reuters", 13.8, 3.9),
    (37, "AFRICA", "ConCourt dismisses NHI challenges; health plan fight goes on", "Daily Maverick", -26.2, 28.0),
    (38, "SOUTHEAST ASIA", "Manila: no Beijing nod needed on defence ties, DND says", "ArchipelagoExpat", 14.6, 121.0),
    (39, "CENTRAL ASIA", "Five Central Asian states launch joint health roadmap", "WHO", 41.3, 69.2),
]

REGIONS = ["EUROPE", "MIDDLE EAST", "NORTH AMERICA", "LATIN AMERICA",
           "EAST ASIA", "SOUTH ASIA", "SOUTHEAST ASIA", "AFRICA",
           "CENTRAL ASIA", "OCEANIA"]

DATA_STRIP = [
    ("2", "Italians dead\nin Kuwait strike"),
    ("9", "killed in Gaza\novernight strikes"),
    ("7,000 t", "diesel aboard\ncapsized tanker"),
    ("13", "soldiers killed\nin Niger attack"),
    ("4.3%", "US growth\nrevised up"),
    ("500,000+", "without power\nin US storm"),
]

UTC_STRIP = [
    ("03:31", "Tanker capsizes\noff Ibiza"),
    ("07:00", "WHO launches\nCentral Asia roadmap"),
    ("11:49", "13 soldiers killed\nin Niger attack"),
    ("13:04", "S. Africa court\nrules on NHI"),
    ("14:23", "Uzbek\u2013Kazakh border\ncrossing reopened"),
]

DATE_CHECK = [
    ("UK migration 77,000", "ONS, 26 Nov"),
    ("Ebola 12,021", "Reuters, 26 Nov"),
    ("Macy\u2019s parade off", "25 Nov"),
    ("COP31: no deal", "22 Nov"),
    ("Nvidia halts AI servers", "FT, 26 Nov"),
    ("Uzbek\u2013Kazakh border reopened", "25 Nov"),
]

SOURCES = ("Sources: Reuters, BBC, CNN, Fox, NYT, Mint, The Hindu, India Today, Times of India, "
           "AP, Arab News, Newstalk ZB, Mashable, RacingNews365, Jagran Josh, AIR, Consumer NZ, "
           "Daily Maverick, WHO, ArchipelagoExpat. "
           "Claims marked CLAIM / REPORTED are attributed, not verified. Day so far: stories first "
           "reported on 27 Nov 2026 in any time zone.")
