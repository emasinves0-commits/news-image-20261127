#!/usr/bin/env python3
"""draw27.py — renders entry.png for news-image-20261127. See stories27.py for data."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stories27 import (LEADS, SMALLS, ALSO, REGIONS, DATA_STRIP, UTC_STRIP,
                        DATE_CHECK, SOURCES, CUTOFF, WARNINGS, warn, wrap,
                        fit_text, font, F_COND, F_CONDB, F_CONDEB, F_REG, F_BOLD)

W, H = 1024, 1024
INK = (26, 26, 26)
PAPER = (247, 243, 234)
PAPER2 = (255, 252, 245)
RED = (185, 28, 28)
NAVY = (30, 58, 95)
GREY = (110, 105, 95)
LINE = (200, 192, 178)
CHIP = (232, 226, 212)

REGION_COLORS = {
    "EUROPE": (30, 58, 95), "MIDDLE EAST": (185, 28, 28),
    "NORTH AMERICA": (34, 90, 60), "LATIN AMERICA": (180, 90, 20),
    "EAST ASIA": (90, 50, 120), "SOUTH ASIA": (10, 110, 110),
    "SOUTHEAST ASIA": (120, 80, 40), "AFRICA": (150, 120, 20),
    "OCEANIA": (40, 100, 140),
}

# ---------------------------------------------------------------- map shapes
# Coarse equirectangular polygons (lon, lat). Schematic — labelled as such.
NORTH_AMERICA = [(-168,66),(-165,60),(-158,58),(-150,61),(-140,60),(-132,57),
    (-128,52),(-124,48),(-124,40),(-121,34),(-117,32),(-111,28),(-109,23),
    (-105,20),(-97,16),(-94,17),(-91,14),(-87,13),(-83,9),(-80,8),(-77,8),
    (-80,10),(-83,15),(-86,16),(-88,18),(-90,21),(-91,19),(-96,19),(-97,22),
    (-97,26),(-93,30),(-89,30),(-84,30),(-81,25),(-80,32),(-76,35),(-75,38),
    (-70,41),(-66,45),(-60,47),(-55,47),(-60,52),(-64,58),(-68,58),(-72,62),
    (-78,62),(-85,66),(-92,66),(-95,69),(-110,68),(-125,70),(-140,70),
    (-155,71),(-165,68)]
GREENLAND = [(-58,64),(-52,60),(-43,60),(-32,68),(-25,70),(-22,76),(-30,80),
    (-45,80),(-55,76),(-60,74)]
SOUTH_AMERICA = [(-77,7),(-75,10),(-72,12),(-64,10),(-60,8),(-52,5),(-50,0),
    (-44,-3),(-35,-8),(-38,-15),(-40,-22),(-48,-28),(-52,-33),(-57,-38),
    (-62,-41),(-65,-45),(-68,-50),(-69,-55),(-70,-53),(-73,-50),(-73,-44),
    (-73,-37),(-71,-30),(-70,-23),(-70,-18),(-75,-15),(-77,-12),(-81,-6),
    (-80,-3),(-77,3)]
AFRICA = [(-17,15),(-17,21),(-15,27),(-10,31),(-5,35),(0,36),(10,37),(11,34),
    (20,32),(25,32),(32,31),(34,28),(36,22),(38,18),(40,15),(43,12),(48,11),
    (51,10),(46,5),(41,0),(40,-5),(40,-10),(36,-18),(33,-26),(28,-33),
    (20,-35),(17,-32),(15,-27),(12,-18),(13,-12),(12,-6),(9,4),(6,4),
    (-8,4),(-13,8),(-17,12)]
EURASIA = [(-9,43),(-2,48),(0,50),(4,53),(8,57),(10,59),(18,69),(25,71),
    (31,70),(35,67),(40,68),(50,69),(60,69),(70,72),(80,73),(90,75),(100,77),
    (110,74),(120,73),(130,72),(140,72),(150,70),(160,70),(170,67),(178,65),
    (170,60),(162,56),(158,52),(155,50),(150,45),(142,45),(140,42),(135,43),
    (130,42),(127,40),(126,38),(124,40),(122,39),(120,35),(121,32),(120,28),
    (117,24),(113,22),(109,20),(106,10),(104,9),(102,8),(100,6),(98,9),
    (97,14),(95,16),(93,20),(91,22),(88,22),(86,20),(83,17),(80,15),(78,9),
    (77,8),(76,10),(74,14),(72,20),(69,22),(66,25),(62,25),(58,26),(56,27),
    (59,23),(55,17),(48,14),(43,12),(40,15),(39,20),(38,24),(37,28),(34,28),
    (34,31),(36,36),(33,36),(30,36),(27,37),(26,39),(23,36),(22,37),(21,39),
    (19,40),(19,42),(18,40),(16,39),(15,38),(12,42),(10,44),(8,44),(6,43),
    (3,43),(0,40),(-2,37),(-6,36),(-9,37)]
UK = [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(-1,51),(-3,50)]
JAPAN = [(130,31),(132,33),(135,34),(138,35),(140,36),(141,39),(141,42),
    (143,44),(141,44),(139,41),(137,38),(134,35),(131,33)]
AUSTRALIA = [(113,-22),(114,-30),(115,-33),(118,-35),(124,-33),(129,-32),
    (132,-32),(135,-35),(138,-35),(140,-38),(145,-38),(147,-39),(150,-37),
    (153,-32),(153,-27),(150,-23),(146,-19),(142,-15),(142,-11),(141,-13),
    (140,-17),(139,-17),(136,-15),(135,-12),(132,-11),(130,-13),(126,-14),
    (122,-17),(118,-20)]
NZ_NORTH = [(174,-37),(176,-38),(178,-38),(176,-40),(174,-41),(173,-39)]
NZ_SOUTH = [(167,-45),(168,-46),(170,-43),(173,-41),(172,-42),(169,-44)]
SUMATRA = [(95,5),(98,3),(101,-1),(104,-3),(106,-6),(104,-6),(101,-4),(97,2)]
BORNEO = [(109,1),(112,3),(117,4),(118,-1),(117,-4),(113,-3),(110,-2)]
JAVA = [(105,-6),(108,-7),(112,-7),(114,-8),(110,-8),(106,-7)]
NEW_GUINEA = [(131,-1),(135,-2),(138,-3),(141,-3),(141,-8),(137,-8),(133,-7),
    (131,-3)]
MADAGASCAR = [(44,-16),(47,-15),(50,-16),(49,-20),(47,-24),(45,-25),(44,-22),
    (43,-18)]
CONTINENTS = [NORTH_AMERICA, GREENLAND, SOUTH_AMERICA, AFRICA, EURASIA, UK,
              JAPAN, AUSTRALIA, NZ_NORTH, NZ_SOUTH, SUMATRA, BORNEO, JAVA,
              NEW_GUINEA, MADAGASCAR]

ALL_STORIES = LEADS + SMALLS + [
    dict(n=n, region=r, head=h, src=s, lat=la, lon=lo)
    for (n, r, h, s, la, lo) in ALSO]


def project(poly, x0, y0, scale, lat_top, lon_min):
    return [(x0 + (lon - lon_min) * scale, y0 + (lat_top - lat) * scale)
            for lon, lat in poly]


def draw_land_panel(img, x0, y0, w, h, scale, lat_top, lon_min,
                    fill=(215, 208, 192), outline=(150, 142, 126)):
    """Draw continents onto a panel-sized temp image (clips all spill), paste in."""
    panel = Image.new("RGB", (w, h), (235, 231, 220))
    pd = ImageDraw.Draw(panel)
    for poly in CONTINENTS:
        pts = project(poly, 0, 0, scale, lat_top, lon_min)
        pd.polygon(pts, fill=fill, outline=outline)
    img.paste(panel, (x0, y0))


def pin_xy(lon, lat, x0, y0, scale, lat_top, lon_min):
    return (x0 + (lon - lon_min) * scale, y0 + (lat_top - lat) * scale)


NUDGES = [(0, 0), (0, -14), (14, 0), (0, 14), (-14, 0), (14, -14),
          (-14, 14), (14, 14), (-14, -14), (0, -28), (28, 0)]


def place_pin(used, x, y, bounds, r=8):
    """Return a non-colliding pin position inside bounds (spiral nudge)."""
    x0, y0, x1, y1 = bounds
    for dx, dy in NUDGES:
        nx, ny = x + dx, y + dy
        if not (x0 + r <= nx <= x1 - r and y0 + r <= ny <= y1 - r):
            continue
        if all(abs(nx - ux) >= 15 or abs(ny - uy) >= 15 for ux, uy in used):
            used.append((nx, ny))
            return nx, ny
    # fall back: original position clamped inside bounds
    nx = min(max(x, x0 + r), x1 - r)
    ny = min(max(y, y0 + r), y1 - r)
    used.append((nx, ny))
    return nx, ny


def draw_pin(draw, x, y, num, r=8):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255))
    f = font(F_CONDB, 10)
    t = str(num)
    tw = draw.textlength(t, font=f)
    draw.text((x - tw / 2, y - 7), t, font=f, fill=(255, 255, 255))


def draw_dot(draw, x, y, r=3):
    draw.ellipse([x - r, y - r, x + r, y + r], fill=RED, outline=(255, 255, 255))


# ---------------------------------------------------------------- render
def main():
    # --- assertions on the story set
    assert len(ALL_STORIES) == 35, f"stories: {len(ALL_STORIES)}"
    assert len({s['n'] for s in ALL_STORIES}) == 35, "duplicate story numbers"
    counts = {}
    for s in ALL_STORIES:
        counts[s['region']] = counts.get(s['region'], 0) + 1
    assert sum(counts.values()) == 35
    assert len(counts) == 7, f"regions covered: {len(counts)}"

    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    MX = 16  # side margin

    # ================= masthead =================
    d.line([(MX, 8), (W - MX, 8)], fill=INK, width=2)
    f_title = font(F_CONDEB, 40)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 12), title, font=f_title, fill=INK)
    f_sub = font(F_CONDB, 15)
    sub = "FRIDAY 27 NOVEMBER 2026  \u00b7  35 STORIES  \u00b7  7 REGIONS  \u00b7  " + CUTOFF.upper()
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 56), sub, font=f_sub, fill=RED)
    d.line([(MX, 76), (W - MX, 76)], fill=INK, width=1)

    # ================= region bar =================
    f_rb = font(F_CONDB, 11)
    x = MX
    d.text((x, 82), "COVERAGE:", font=f_rb, fill=GREY)
    x += d.textlength("COVERAGE: ", font=f_rb) + 6
    order = ["EUROPE", "MIDDLE EAST", "NORTH AMERICA", "LATIN AMERICA",
             "EAST ASIA", "SOUTH ASIA", "OCEANIA"]
    for r in order:
        col = REGION_COLORS[r]
        d.rectangle([x, 83, x + 9, 92], fill=col)
        x += 13
        label = f"{r} {counts[r]}"
        d.text((x, 81), label, font=f_rb, fill=INK)
        x += d.textlength(label, font=f_rb) + 16
    d.line([(MX, 100), (W - MX, 100)], fill=LINE, width=1)

    # ================= leads =================
    y0, lead_h = 106, 188
    pw = (W - 2 * MX - 2 * 10) // 3
    for i, s in enumerate(LEADS):
        x0 = MX + i * (pw + 10)
        d.rectangle([x0, y0, x0 + pw, y0 + lead_h], fill=PAPER2,
                    outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + pw, y0 + 20], fill=NAVY)
        f_k = font(F_CONDB, 11)
        kick = f"LEAD {s['n']} \u00b7 {s['region']}"
        d.text((x0 + 8, y0 + 3), kick, font=f_k, fill=(255, 255, 255))
        # art strip
        ay = y0 + 20
        ah = 44
        d.rectangle([x0, ay, x0 + pw, ay + ah], fill=(30, 58, 95))
        draw_lead_art(d, i, x0, ay, pw, ah)
        # headline
        f_h = font(F_CONDB, 17)
        lines = fit_text(d, s['head'], f_h, pw - 16, max_lines=3,
                         label=f"lead {s['n']} head")
        yy = ay + ah + 8
        for ln in lines:
            d.text((x0 + 8, yy), ln, font=f_h, fill=INK)
            yy += 20
        # body
        f_b = font(F_COND, 12)
        blines = fit_text(d, s['body'], f_b, pw - 16, max_lines=4,
                          label=f"lead {s['n']} body")
        for ln in blines:
            d.text((x0 + 8, yy), ln, font=f_b, fill=INK)
            yy += 15
        # source
        f_s = font(F_COND, 10)
        d.text((x0 + 8, y0 + lead_h - 16), "Source: " + s['src'],
               font=f_s, fill=GREY)

    # ================= smalls =================
    y0 = 300
    sw = (W - 2 * MX - 4 * 8) // 5
    sh = 96
    glyphs = ["SX", "GDP", "GD", "CH", "NZ", "ST", "SC", "IN", "NK", "EU"]
    for row in range(2):
        for col in range(5):
            s = SMALLS[row * 5 + col]
            x0 = MX + col * (sw + 8)
            yy = y0 + row * (sh + 8)
            d.rectangle([x0, yy, x0 + sw, yy + sh], fill=PAPER2,
                        outline=LINE, width=1)
            # glyph box
            d.rectangle([x0 + 6, yy + 6, x0 + 34, yy + 34], fill=NAVY)
            f_g = font(F_CONDB, 11)
            g = glyphs[row * 5 + col]
            gw = d.textlength(g, font=f_g)
            d.text((x0 + 20 - gw / 2, yy + 12), g, font=f_g, fill=(255, 255, 255))
            f_r = font(F_CONDB, 10)
            d.text((x0 + 40, yy + 7), s['region'], font=f_r,
                   fill=REGION_COLORS[s['region']])
            d.text((x0 + 40, yy + 19), f"#{s['n']}", font=f_r, fill=GREY)
            # headline
            f_h = font(F_CONDB, 13)
            lines = fit_text(d, s['head'], f_h, sw - 12, max_lines=3,
                             label=f"small {s['n']} head")
            hy = yy + 38
            for ln in lines:
                d.text((x0 + 6, hy), ln, font=f_h, fill=INK)
                hy += 15
            # body
            f_b = font(F_COND, 11)
            blines = fit_text(d, s['body'], f_b, sw - 12, max_lines=2,
                              label=f"small {s['n']} body")
            for ln in blines:
                d.text((x0 + 6, hy), ln, font=f_b, fill=INK)
                hy += 13

    # ================= map =================
    my = 506
    d.line([(MX, my - 4), (W - MX, my - 4)], fill=INK, width=1)
    f_mh = font(F_CONDB, 12)
    d.text((MX, my + 2), "WHERE IT HAPPENED \u2014 35 PINS \u00b7 SCHEMATIC MAP",
           font=f_mh, fill=INK)
    f_mn = font(F_COND, 10)
    d.text((W - MX - d.textlength("Numbers match the story list", font=f_mn),
            my + 3), "Numbers match the story list", font=f_mn, fill=GREY)
    map_y = my + 20
    map_h = 146
    # world panel: lon -170..190, lat 80..-48 -> scale 146/128 = 1.14
    wx0, ww = MX, 560
    wscale = 146 / 128
    wlat_top = 80.0
    wlon_min = -170.0
    wx = wx0 + (ww - 360 * wscale) / 2
    draw_land_panel(img, wx0, map_y, ww, map_h, wscale, wlat_top, wlon_min)
    d.rectangle([wx0, map_y, wx0 + ww, map_y + map_h], outline=LINE, width=1)
    f_ocean = font(F_COND, 10)
    d.text((wx + 25, map_y + 115), "PACIFIC OCEAN", font=f_ocean, fill=GREY)
    d.text((wx + 150, map_y + 100), "ATLANTIC OCEAN", font=f_ocean, fill=GREY)
    # pins in world panel: numbered for non-EU/ME, dots for EU/ME (numbered in insets)
    used = []
    wbounds = (wx0 + 2, map_y + 2, wx0 + ww - 2, map_y + map_h - 2)
    for s in ALL_STORIES:
        px, py = pin_xy(s['lon'], s['lat'], wx, map_y, wscale, wlat_top, wlon_min)
        if s['region'] in ("EUROPE", "MIDDLE EAST"):
            draw_dot(d, px, py, r=3)
        else:
            nx, ny = place_pin(used, px, py, wbounds, r=8)
            draw_pin(d, nx, ny, s['n'])
    # europe inset: lon -11..35, lat 70..36 -> scale 146/34
    ex0, ew = 592, 208
    escale = 146 / 34
    elat_top = 70.0
    elon_min = -11.0
    ex = ex0 + (ew - 46 * escale) / 2
    ey = map_y + (map_h - 34 * escale) / 2
    draw_land_panel(img, ex0, map_y, ew, map_h, escale, elat_top, elon_min)
    d.rectangle([ex0, map_y, ex0 + ew, map_y + map_h], outline=LINE, width=1)
    d.text((ex0 + 6, map_y + 4), "EUROPE", font=f_mh, fill=NAVY)
    eu_used = []
    ebounds = (ex0 + 2, map_y + 2, ex0 + ew - 2, map_y + map_h - 2)
    for s in ALL_STORIES:
        if s['region'] != "EUROPE":
            continue
        px, py = pin_xy(s['lon'], s['lat'], ex, ey, escale, elat_top, elon_min)
        nx, ny = place_pin(eu_used, px, py, ebounds, r=7)
        draw_pin(d, nx, ny, s['n'], r=7)
    # middle east inset: lon 25..65, lat 42..12 -> scale 4.8
    mx0, mw = 816, 192
    mscale = 4.8
    mlat_top = 42.0
    mlon_min = 25.0
    mx = mx0 + (mw - 40 * mscale) / 2
    myy = map_y + (map_h - 30 * mscale) / 2
    draw_land_panel(img, mx0, map_y, mw, map_h, mscale, mlat_top, mlon_min)
    d.rectangle([mx0, map_y, mx0 + mw, map_y + map_h], outline=LINE, width=1)
    d.text((mx0 + 6, map_y + 4), "MIDDLE EAST", font=f_mh, fill=RED)
    for s in ALL_STORIES:
        if s['region'] != "MIDDLE EAST":
            continue
        px, py = pin_xy(s['lon'], s['lat'], mx, myy, mscale, mlat_top, mlon_min)
        draw_pin(d, px, py, s['n'], r=7)

    # ================= ALSO =================
    ay = 678
    d.line([(MX, ay - 4), (W - MX, ay - 4)], fill=INK, width=1)
    d.text((MX, ay + 2), "ALSO ON THE DAY \u2014 22 MORE STORIES",
           font=f_mh, fill=INK)
    f_a = font(F_CONDB, 11)
    f_as = font(F_COND, 10)
    col_w = (W - 2 * MX - 20) // 2
    for i, (n, r, h, s, la, lo) in enumerate(ALSO):
        col = i // 11
        row = i % 11
        x0 = MX + col * (col_w + 20)
        yy = ay + 20 + row * 13
        d.text((x0, yy), f"{n}.", font=f_a, fill=RED)
        tx = x0 + 24
        # region chip
        chip_w = d.textlength(r, font=f_as) + 8
        d.rectangle([tx, yy + 1, tx + chip_w, yy + 12],
                    fill=REGION_COLORS[r])
        d.text((tx + 4, yy + 1), r, font=f_as, fill=(255, 255, 255))
        hx = tx + chip_w + 6
        hw = x0 + col_w - hx
        hlines = fit_text(d, h, f_a, hw, max_lines=1, label=f"also {n}")
        d.text((hx, yy), hlines[0], font=f_a, fill=INK)
        sx = x0 + col_w - d.textlength(s, font=f_as)
        if sx > hx + d.textlength(hlines[0], font=f_a) + 4:
            d.text((sx, yy + 1), s, font=f_as, fill=GREY)

    # ================= data strip =================
    dy = 845
    d.line([(MX, dy - 4), (W - MX, dy - 4)], fill=INK, width=1)
    d.text((MX, dy + 2), "THE DAY IN NUMBERS", font=f_mh, fill=INK)
    dw = (W - 2 * MX) // 6
    f_num = font(F_CONDEB, 20)
    f_cap = font(F_COND, 10)
    for i, (num, cap) in enumerate(DATA_STRIP):
        x0 = MX + i * dw
        if i:
            d.line([(x0, dy + 16), (x0, dy + 54)], fill=LINE, width=1)
        tw = d.textlength(num, font=f_num)
        d.text((x0 + (dw - tw) / 2, dy + 14), num, font=f_num, fill=RED)
        for j, ln in enumerate(cap.split("\n")):
            tw = d.textlength(ln, font=f_cap)
            d.text((x0 + (dw - tw) / 2, dy + 38 + j * 11), ln, font=f_cap,
                   fill=INK)

    # ================= UTC strip =================
    uy = 913
    d.line([(MX, uy - 4), (W - MX, uy - 4)], fill=LINE, width=1)
    d.text((MX, uy + 2), "AS IT HAPPENED (UTC)", font=f_mh, fill=INK)
    uw = (W - 2 * MX - 150) // 5
    f_t = font(F_CONDB, 12)
    f_tc = font(F_COND, 10)
    for i, (t, cap) in enumerate(UTC_STRIP):
        x0 = MX + 150 + i * uw
        d.text((x0, uy + 2), t, font=f_t, fill=RED)
        for j, ln in enumerate(cap.split("\n")):
            d.text((x0 + 46, uy + 2 + j * 12), ln, font=f_tc, fill=INK)

    # ================= DATE CHECK =================
    cy = 945
    d.line([(MX, cy - 4), (W - MX, cy - 4)], fill=INK, width=1)
    d.text((MX, cy + 2), "DATE CHECK \u2014 BIG STORIES THAT ARE NOT TODAY:",
           font=f_mh, fill=INK)
    f_dc = font(F_COND, 10)
    dc_items = "  \u00b7  ".join(f"{h} \u2014 {w_}" for h, w_ in DATE_CHECK)
    d.text((MX, cy + 16), dc_items, font=f_dc, fill=GREY)

    # ================= footer =================
    fy = 975
    d.line([(MX, fy - 4), (W - MX, fy - 4)], fill=INK, width=1)
    f_f = font(F_COND, 10)
    flines = fit_text(d, SOURCES, f_f, W - 2 * MX, max_lines=3, label="footer")
    yy = fy + 2
    for ln in flines:
        d.text((MX, yy), ln, font=f_f, fill=GREY)
        yy += 12
    f_end = font(F_CONDB, 10)
    end = "THE WORLD IN ONE DAY \u00b7 FRIDAY 27 NOVEMBER 2026 \u00b7 35 STORIES, 7 REGIONS"
    tw = d.textlength(end, font=f_end)
    d.text(((W - tw) / 2, yy + 2), end, font=f_end, fill=NAVY)

    img.save("entry.png", optimize=True)
    print("saved entry.png")
    print("warnings:", len(WARNINGS))
    for wmsg in WARNINGS:
        print(" -", wmsg)
    assert not WARNINGS, "warnings present"


def draw_lead_art(d, idx, x0, y0, w, h):
    """Small geometric illustration inside each lead art strip."""
    cx = x0 + w - 52
    cy = y0 + h // 2
    if idx == 0:
        # radar arcs + drone
        for r in (10, 18, 26):
            d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340,
                  fill=(255, 255, 255), width=2)
        d.polygon([(cx - 8, cy), (cx, cy - 5), (cx + 8, cy), (cx, cy + 5)],
                  fill=(255, 255, 255))
        d.line([(cx - 12, cy - 8), (cx + 12, cy - 8)], fill=(255, 255, 255), width=2)
        d.line([(cx - 12, cy + 8), (cx + 12, cy + 8)], fill=(255, 255, 255), width=2)
    elif idx == 1:
        # blast star + skyline
        for bx in range(5):
            bh = 8 + (bx * 7) % 14
            d.rectangle([x0 + 14 + bx * 12, cy + 14 - bh, x0 + 22 + bx * 12, cy + 14],
                        fill=(255, 255, 255))
        d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(255, 200, 80))
        d.line([(cx, cy - 18), (cx, cy + 18)], fill=(255, 200, 80), width=2)
        d.line([(cx - 18, cy), (cx + 18, cy)], fill=(255, 200, 80), width=2)
    else:
        # ship + waves + slick: flat hull, container stack, mast, waves
        d.polygon([(x0 + 10, cy + 2), (x0 + 16, cy - 8), (x0 + 70, cy - 8),
                   (x0 + 78, cy + 2), (x0 + 72, cy + 8), (x0 + 16, cy + 8)],
                  fill=(255, 255, 255))
        d.rectangle([x0 + 26, cy - 18, x0 + 38, cy - 8], fill=(255, 200, 80))
        d.rectangle([x0 + 40, cy - 18, x0 + 52, cy - 8], fill=(150, 200, 230))
        d.line([(x0 + 62, cy - 8), (x0 + 62, cy - 20)], fill=(255, 255, 255), width=2)
        d.polygon([(x0 + 62, cy - 20), (x0 + 70, cy - 17), (x0 + 62, cy - 14)],
                  fill=(255, 80, 80))
        for k, wy in enumerate((cy + 14, cy + 18)):
            d.arc([x0 + 10 + k * 6, wy - 4, x0 + 90 - k * 6, wy + 4], 0, 180,
                  fill=(150, 200, 230), width=2)
        d.ellipse([cx - 16, cy + 2, cx + 16, cy + 10], fill=(40, 40, 40))


if __name__ == "__main__":
    main()
