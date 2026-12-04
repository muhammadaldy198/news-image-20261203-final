#!/usr/bin/env python3
"""The World in One Day — Thursday 3 December 2026.
64 dated stories on one 1024x1024 page: 3 heroes + 10 scene cards + 51 briefs.
Deterministic Pillow drawing; scenes are flat drawings, not photographs.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor; final image is 1024x1024
W = H = 1024

PAPER = (250, 247, 238)
INK = (24, 24, 28)
NAVY = (10, 42, 74)
RED = (178, 34, 34)
GREEN = (18, 122, 62)
BLUE = (16, 84, 180)
ORANGE = (214, 104, 12)
PURPLE = (118, 62, 168)
GREY = (96, 96, 100)
LINE = (196, 188, 168)
SAGE = (176, 196, 158)
SAGE_D = (132, 158, 112)
SKY = (214, 230, 240)
CREAM = (255, 252, 244)

STATUS = {"CONFIRMED": GREEN, "OFFICIAL": BLUE, "REPORTED": ORANGE, "CLAIM": PURPLE}

FONT_DIRS = ["/usr/share/fonts/truetype/noto", "/usr/share/fonts/truetype/dejavu",
             "/usr/share/fonts/truetype/liberation"]
FONT_FILES = {
    "serif_b": ["NotoSerif-Bold.ttf", "DejaVuSerif-Bold.ttf", "LiberationSerif-Bold.ttf"],
    "serif": ["NotoSerif-Regular.ttf", "DejaVuSerif.ttf", "LiberationSerif-Regular.ttf"],
    "sans_b": ["NotoSans-Bold.ttf", "DejaVuSans-Bold.ttf", "LiberationSans-Bold.ttf"],
    "sans": ["NotoSans-Regular.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf"],
    "cond_b": ["NotoSans-CondensedBold.ttf", "LiberationSans-Bold.ttf", "DejaVuSans-Bold.ttf"],
    "cond_sb": ["NotoSans-CondensedSemiBold.ttf", "LiberationSans-Regular.ttf", "DejaVuSans.ttf"],
    "cond": ["NotoSans-CondensedRegular.ttf", "NotoSans-Regular.ttf", "DejaVuSans.ttf"],
}
_cache = {}


def font(kind, size):
    key = (kind, round(size * S))
    if key not in _cache:
        path = None
        for name in FONT_FILES[kind]:
            for d in FONT_DIRS:
                p = os.path.join(d, name)
                if os.path.exists(p):
                    path = p
                    break
            if path:
                break
        _cache[key] = ImageFont.truetype(path, int(round(size * S)))
    return _cache[key]


img = Image.new("RGB", (W * S, H * S), PAPER)
dr = ImageDraw.Draw(img)


def X(v):
    return v * S


def rect(x0, y0, x1, y1, fill=None, outline=None, width=1):
    dr.rectangle([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline,
                 width=max(1, int(width * S)))


def line(x0, y0, x1, y1, fill=INK, width=1):
    dr.line([X(x0), X(y0), X(x1), X(y1)], fill=fill, width=max(1, int(width * S)))


def poly(pts, fill=None, outline=None, width=1):
    dr.polygon([(X(x), X(y)) for x, y in pts], fill=fill, outline=outline,
               width=max(1, int(width * S)))


def ellipse(x0, y0, x1, y1, fill=None, outline=None, width=1):
    dr.ellipse([X(x0), X(y0), X(x1), X(y1)], fill=fill, outline=outline,
               width=max(1, int(width * S)))


def text(x, y, s, kind, size, fill=INK, anchor="la"):
    dr.text((X(x), X(y)), s, font=font(kind, size), fill=fill, anchor=anchor)


def tw(s, kind, size):
    return dr.textlength(s, font=font(kind, size)) / S


def fit(s, kind, size, max_w, min_size=8.0):
    while size > min_size and tw(s, kind, size) > max_w:
        size -= 0.25
    return size


def wrap(s, kind, size, max_w):
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(trial, kind, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def pin(cx, cy, n, r=10):
    ellipse(cx - r, cy - r, cx + r, cy + r, fill=RED, outline=CREAM, width=1.4)
    text(cx, cy + 0.5, str(n), "sans_b", 11 if n < 10 else 9.5, CREAM, anchor="mm")


def pill(x_right, y, label, color, size=9.5):
    w = tw(label, "sans_b", size) + 14
    rect(x_right - w, y, x_right, y + 16, fill=color)
    text(x_right - w / 2, y + 8.5, label, "sans_b", size, CREAM, anchor="mm")
    return w


def chip(x_right, y, label):
    size = 10.5
    w = tw(label, "cond_b", size) + 12
    rect(x_right - w, y, x_right, y + 17, fill=(20, 20, 24))
    text(x_right - w / 2, y + 9, label, "cond_b", size, (255, 214, 64), anchor="mm")


# ---------------------------------------------------------------- scenes
def scene(n, x, y, w, h):
    """Flat drawn scene strip for card n inside box (x, y, w, h)."""
    rect(x, y, x + w, y + h, fill=SKY)
    gy = y + h  # ground line
    if n == 1:  # Kyiv mall + drone strike
        rect(x, gy - 6, x + w, gy, fill=(120, 120, 118))
        for i, bh in enumerate([20, 30, 24, 34, 22]):
            bx = x + 14 + i * (w - 90) / 5
            rect(bx, gy - 6 - bh, bx + 26, gy - 6, fill=(150, 152, 158))
            for r in range(3):
                for c in range(3):
                    rect(bx + 4 + c * 8, gy - 12 - r * 8, bx + 8 + c * 8, gy - 8 - r * 8,
                         fill=(240, 226, 170))
        mx = x + w - 96  # mall block
        rect(mx, gy - 26, mx + 58, gy - 6, fill=(196, 120, 84))
        rect(mx + 6, gy - 21, mx + 52, gy - 13, fill=(240, 226, 170))
        cx, cy = mx + 12, gy - 27  # burst
        for a in range(0, 360, 30):
            rad = math.radians(a)
            line(cx, cy, cx + 15 * math.cos(rad), cy + 15 * math.sin(rad),
                 fill=(240, 140, 20), width=2.4)
        ellipse(cx - 7, cy - 7, cx + 7, cy + 7, fill=(255, 190, 40))
        ellipse(cx - 3.5, cy - 3.5, cx + 3.5, cy + 3.5, fill=RED)
        dx, dyy = x + w - 118, y + 10  # drone
        line(dx - 9, dyy, dx + 9, dyy, fill=INK, width=2)
        ellipse(dx - 4, dyy - 3, dx + 4, dyy + 3, fill=INK)
        line(dx, dyy + 3, cx - 6, cy - 8, fill=GREY, width=1)
    elif n == 2:  # warming bars
        rect(x, y, x + w, y + h, fill=(252, 244, 226))
        base = gy - 7
        line(x + 12, base, x + w - 12, base, fill=GREY, width=1)
        cols = [(70, 130, 200), (90, 160, 210), (240, 200, 90), (244, 160, 60),
                (238, 110, 40), (214, 60, 30), (178, 34, 34)]
        bw = (w - 40) / 14
        for i in range(14):
            bh = 6 + i * (h - 22) / 13
            c = cols[min(6, i * 7 // 14)]
            rect(x + 16 + i * bw, base - bh, x + 16 + (i + 1) * bw - 2, base, fill=c)
        line(x + 12, y + 13, x + w - 12, y + 13, fill=RED, width=1.4)
        text(x + 36, y + 1, "2°C LINE", "cond_b", 8.5, RED)
    elif n == 3:  # parliament + seat dots
        rect(x, gy - 5, x + w, gy, fill=(150, 160, 140))
        cx = x + 62
        poly([(cx - 52, y + 14), (cx, y + 3), (cx + 52, y + 14)], fill=(196, 120, 84))
        for i in range(6):
            px = cx - 46 + i * 17
            rect(px, y + 16, px + 7, gy - 8, fill=CREAM, outline=LINE, width=0.7)
        rect(cx - 52, gy - 9, cx + 52, gy - 5, fill=(196, 120, 84))
        for r in range(4):  # seat dots growing right
            for c in range(4 + r * 3):
                ellipse(x + 132 + c * 11, y + 8 + r * 10, x + 138 + c * 11,
                        y + 14 + r * 10, fill=GREEN if c % 3 else ORANGE)
    elif n == 4:  # Riyadh tower + falling debris
        rect(x, gy - 5, x + w, gy, fill=(216, 196, 150))
        tx = x + w / 2 - 13
        poly([(tx, gy - 5), (tx + 6, y + 4), (tx + 20, y + 4), (tx + 26, gy - 5)],
             fill=(120, 140, 160))
        ellipse(tx + 7, y + 8, tx + 19, y + 16, fill=SKY)
        for i, (dx, dyy) in enumerate([(28, 8), (44, 18), (w - 46, 12), (w - 30, 24)]):
            line(x + dx, y + dyy, x + dx - 8, y + dyy + 9, fill=ORANGE, width=2.2)
            ellipse(x + dx - 3, y + dyy - 3, x + dx + 3, y + dyy + 3, fill=RED)
    elif n == 5:  # armoured train
        rect(x, gy - 8, x + w, gy, fill=(110, 110, 108))
        line(x + 6, gy - 8, x + w - 6, gy - 8, fill=INK, width=1.6)
        for i in range(3):
            bx = x + 16 + i * 56
            rect(bx, gy - 30, bx + 50, gy - 10, fill=(44, 84, 52))
            rect(bx, gy - 30, bx + 50, gy - 25, fill=(30, 60, 38))
            for c in range(4):
                rect(bx + 5 + c * 12, gy - 23, bx + 12 + c * 12, gy - 16,
                     fill=(240, 226, 170))
            ellipse(bx + 6, gy - 12, bx + 14, gy - 4, fill=INK)
            ellipse(bx + 36, gy - 12, bx + 44, gy - 4, fill=INK)
        ellipse(x + 24, y + 4, x + 44, y + 14, fill=CREAM)
        ellipse(x + 38, y + 1, x + 62, y + 13, fill=CREAM)
    elif n == 6:  # flood waves
        rect(x, y, x + w, y + h, fill=(196, 220, 236))
        for r in range(3):
            wy = y + 12 + r * 11
            pts = [(x + 4 + i * 8, wy + 3.5 * math.sin(i * 1.1 + r)) for i in range(int(w / 8))]
            dr.line([(X(px), X(py)) for px, py in pts], fill=BLUE, width=int(2.2 * S))
        hx = x + w / 2 - 24  # half-submerged house
        poly([(hx - 4, y + 16), (hx + 24, y + 4), (hx + 52, y + 16)], fill=(150, 84, 52))
        rect(hx, y + 16, hx + 48, y + 30, fill=CREAM)
        rect(hx + 19, y + 20, hx + 29, y + 30, fill=(120, 84, 52))
    elif n == 7:  # Gaza tents + rain
        rect(x, gy - 6, x + w, gy, fill=(150, 170, 190))
        for i in range(4):
            tx = x + 12 + i * (w - 24) / 4
            poly([(tx, gy - 6), (tx + 20, gy - 26), (tx + 40, gy - 6)],
                 fill=CREAM, outline=GREY, width=1)
            poly([(tx + 15, gy - 6), (tx + 20, gy - 17), (tx + 25, gy - 6)], fill=NAVY)
        for i in range(16):
            rx = x + 8 + i * (w - 16) / 15
            line(rx, y + 3 + (i % 3) * 4, rx - 4, y + 12 + (i % 3) * 4, fill=BLUE, width=1.4)
    elif n == 8:  # new system: columns + flag
        rect(x, gy - 5, x + w, gy, fill=SAGE)
        for i in range(5):
            px = x + 26 + i * 26
            rect(px, y + 16, px + 9, gy - 8, fill=CREAM, outline=LINE, width=0.7)
        poly([(x + 16, y + 15), (x + w / 2, y + 4), (x + w - 16, y + 15)],
             fill=(44, 122, 72))
        fx = x + 84
        line(fx, y + 4, fx, gy - 6, fill=INK, width=1.6)
        rect(fx, y + 4, fx + 22, y + 10, fill=GREEN)
        rect(fx, y + 10, fx + 22, y + 15, fill=(244, 200, 40))
        rect(fx, y + 15, fx + 22, y + 20, fill=RED)
    elif n == 9:  # claims chart falling
        rect(x, y, x + w, y + h, fill=(252, 244, 226))
        base = gy - 7
        line(x + 12, base, x + w - 10, base, fill=GREY, width=1)
        pts = []
        for i in range(9):
            px = x + 18 + i * (w - 40) / 8
            py = y + 15 + i * (h - 29) / 8 + (4 if i % 2 else -2)
            pts.append((px, py))
            ellipse(px - 3, py - 3, px + 3, py + 3, fill=BLUE)
        dr.line([(X(px), X(py)) for px, py in pts], fill=BLUE, width=int(2.4 * S))
        text(x + 36, y + 1, "1969 LOW", "cond_b", 8.5, BLUE)
    elif n == 10:  # visa steps / passport
        rect(x, y, x + w, y + h, fill=(232, 236, 244))
        for i in range(8):
            sx = x + 14 + i * (w - 28) / 8
            rect(sx, gy - 6 - (i + 1) * 3.4, sx + (w - 28) / 8 - 3, gy - 6,
                 fill=BLUE if i < 6 else (170, 180, 196))
        rect(x + 14, y + 4, x + 50, y + 22, fill=NAVY)
        ellipse(x + 25, y + 7, x + 39, y + 19, outline=(244, 200, 40), width=1.4)
    elif n == 11:  # AI chip
        rect(x, y, x + w, y + h, fill=(24, 30, 44))
        cx, cy = x + w / 2, y + h / 2
        rect(cx - 26, cy - 15, cx + 26, cy + 15, fill=(16, 84, 180), outline=CREAM, width=1.2)
        text(cx, cy + 0.5, "AI", "sans_b", 17, CREAM, anchor="mm")
        for i in range(5):
            px = cx - 20 + i * 10
            line(px, cy - 15, px, cy - 21, fill=(244, 200, 40), width=2)
            line(px, cy + 15, px, cy + 21, fill=(244, 200, 40), width=2)
        for i in range(3):
            py = cy - 10 + i * 10
            line(cx - 26, py, cx - 34, py, fill=(244, 200, 40), width=2)
            line(cx + 26, py, cx + 34, py, fill=(244, 200, 40), width=2)
    elif n == 12:  # nuclear pact atom
        rect(x, y, x + w, y + h, fill=(232, 240, 250))
        cx, cy = x + w / 2 - 12, y + h / 2
        for a in (0, 60, 120):
            rad = math.radians(a)
            pts = []
            for t in range(0, 361, 10):
                tr = math.radians(t)
                ex, ey = 25 * math.cos(tr), 11 * math.sin(tr)
                pts.append((cx + ex * math.cos(rad) - ey * math.sin(rad),
                            cy + ex * math.sin(rad) + ey * math.cos(rad)))
            dr.line([(X(px), X(py)) for px, py in pts], fill=BLUE, width=int(1.8 * S))
        ellipse(cx - 6, cy - 6, cx + 6, cy + 6, fill=RED)
        for fx, fc in [(x + 16, BLUE), (x + w - 38, RED)]:
            line(fx, y + 5, fx, gy - 5, fill=INK, width=1.5)
            rect(fx, y + 5, fx + 20, y + 15, fill=fc)
    elif n == 13:  # Europa Clipper flyby
        rect(x, y, x + w, y + h, fill=(14, 20, 40))
        for i in range(22):
            sx = x + 6 + (i * 37) % int(w - 12)
            sy = y + 4 + (i * 23) % int(h - 10)
            ellipse(sx, sy, sx + 2, sy + 2, fill=CREAM)
        ellipse(x + 18, gy - 30, x + 66, gy + 18, fill=(70, 140, 200))  # Earth limb
        ellipse(x + 30, gy - 24, x + 48, gy - 12, fill=(90, 170, 110))
        cx, cy = x + w - 58, y + 16  # spacecraft
        rect(cx - 7, cy - 5, cx + 7, cy + 5, fill=(220, 220, 224))
        rect(cx - 30, cy - 3, cx - 9, cy + 3, fill=(70, 120, 200))
        rect(cx + 9, cy - 3, cx + 30, cy + 3, fill=(70, 120, 200))
        line(cx - 6, cy + 6, x + 52, gy - 16, fill=(244, 200, 40), width=1.4)


# ---------------------------------------------------------------- data
# (n, kicker, headline, body, why-or-None, source line, status, scene chip)
HEROES = [
    (1, "UKRAINE · WAR · KYIV", "Russian strike hits Kyiv mall, at least 4 dead",
     "Daytime drone hit Obolon's Oasis mall after an all-clear; 31+ hurt, metro shut.",
     "WHY IT MATTERS: 3rd straight daylight-strike day.",
     "3 Dec · AP · Kyiv Post", "REPORTED", "AT LEAST 4 DEAD"),
    (2, "GLOBAL · CLIMATE", "November first month past 2°C of warming",
     "Preliminary Copernicus data: November 2.05°C above pre-industrial, a monthly record.",
     "WHY IT MATTERS: One month is not the Paris average.",
     "3 Dec · AP · Copernicus", "OFFICIAL", "+2.05°C"),
    (3, "INDIA · PARLIAMENT · NEW DELHI", "India votes to grow lower house to 850 seats",
     "Upper house passed it 177–65; Lok Sabha may rise 543 to 850, a third for women.",
     "WHY IT MATTERS: States must ratify the new map.",
     "3 Dec · BBC · The Hindu", "CONFIRMED", "177–65"),
]
CARDS = [
    (4, "SAUDI · WAR · RIYADH", "Houthi missile debris hits Riyadh tower",
     "Debris from an intercepted missile fell at 01:59, hurting four.",
     None, "3 Dec · AFP · Civil Defence", "OFFICIAL", "4 HURT"),
    (5, "CHINA · NORTH KOREA", "Kim Jong Un wraps three-day China visit",
     "Tours Tianjin port and a factory, then boards his armoured train.",
     None, "3 Dec · AP · Yonhap", "CONFIRMED", "VISIT ENDS"),
    (6, "NEPAL · DISASTER", "Nepal declares 3,915 flood missing dead",
     "3,292 Nepalis, 623 foreigners from August floods; families can claim aid.",
     None, "3 Dec · AP · CNN", "OFFICIAL", "3,915 DEAD"),
    (7, "GAZA · HUMANITARIAN", "Winter storm floods 67 Gaza tent camps",
     "Rain hit 4,902 displaced families; a boy of five drowned.",
     None, "3 Dec · Anadolu · Reuters", "REPORTED", "4,902 FAMILIES"),
    (8, "ETHIOPIA · POLITICS · ADDIS ABABA", "Ethiopia votes to turn presidential",
     "Both houses back executive presidency; Abiy set for April 2027.",
     None, "3 Dec · Reuters · AP", "CONFIRMED", "NEW SYSTEM"),
    (9, "US · ECONOMY · WASHINGTON", "US jobless claims fall to lowest since 1969",
     "Weekly filings fell to 181,000 in a tight labour market.",
     None, "3 Dec · US Labor Dept", "OFFICIAL", "181,000"),
    (10, "EUROPE · DIPLOMACY · BRUSSELS", "EU ministers agree to curb Russian visas",
     "Eight-step plan cuts non-essential Russian travel to a minimum.",
     None, "3 Dec · EU Council", "OFFICIAL", "8 STEPS"),
    (11, "US · TECH · WASHINGTON", "US Senate questions Nvidia chief on chips",
     "Huang vows probe into China chip diversion; warns bans aid rivals.",
     None, "3 Dec · US Senate · AP", "OFFICIAL", "AI CHIP PROBE"),
    (12, "EUROPE · DEFENCE · PARIS", "Denmark joins France's nuclear pact",
     "Pact signed with Macron; no warheads hosted.",
     None, "3 Dec · Reuters", "CONFIRMED", "NUCLEAR PACT"),
    (13, "SPACE · SCIENCE", "Europa Clipper completes Earth flyby",
     "3,200 km off Africa at 20:14 UTC, Jupiter-bound.",
     None, "3 Dec", "OFFICIAL", "20:14 UTC"),
]
# (n, headline with its number, source, status) — 51 briefs, 14..64
BRIEFS = [
    (14, "Serbia: arrests two Russians in $294m crypto case", "REUTERS", "CONFIRMED"),
    (15, "Global: WMO: El Niño strongest on record since 1950", "WMO", "OFFICIAL"),
    (16, "Markets: Bitcoin -14% at worst, near $50,800", "BLOOMBERG", "CONFIRMED"),
    (17, "Seoul: Kim Keon Hee five-year jail term made final", "AP", "CONFIRMED"),
    (18, "DR Congo: rebels force 1,725 to flee to Burundi", "IRC", "OFFICIAL"),
    (19, "Brazil: Congress enacts sweeping security law", "WASH. POST", "CONFIRMED"),
    (20, "Australia: M5.3 quake shakes Mackay coast", "GEOSCI. AUST.", "OFFICIAL"),
    (21, "Venezuela: González flies home from exile", "REPORTS", "REPORTED"),
    (22, "Saudi base: Syria navy chief among 4 officers killed", "AP", "CONFIRMED"),
    (23, "Papua: mob violence kills at least 17 people", "REPORTS", "REPORTED"),
    (24, "Pakistan: roadside bomb kills four in northwest", "REPORTS", "REPORTED"),
    (25, "Washington: Trump clears Syria for US military aid", "GUARDIAN", "CONFIRMED"),
    (26, "Gaza force: 500 troops could deploy within 60 days", "AP", "OFFICIAL"),
    (27, "Israel: Eisenkot gains six lawmakers", "GUARDIAN", "CONFIRMED"),
    (28, "Lebanon: Hezbollah supporters clash in Beirut", "AP", "CONFIRMED"),
    (29, "Iran: mine alleged at Hormuz; US doubts claim", "CBS", "REPORTED"),
    (30, "Haiti: forces retake Carrefour power plant", "WASH. POST", "CONFIRMED"),
    (31, "EU–Meta: Commission faults Meta over AI scam ads", "EU COMM.", "OFFICIAL"),
    (32, "Markets: Nasdaq +0.3%, Dow -0.2% at close", "NASDAQ", "OFFICIAL"),
    (33, "Japan: yen breaches 161 per dollar; FX talks held", "TREASURY", "OFFICIAL"),
    (34, "Oil: Brent falls 2.5% to $92.94 on US supply", "RIGZONE", "CONFIRMED"),
    (35, "Chess: Game 8 drawn; Sindarov leads 5–3", "FIDE", "OFFICIAL"),
    (36, "Argentina: BHP, Lundin OK $8.7bn copper mine", "BHP", "OFFICIAL"),
    (37, "Malaysia: court acquits ex-PM Muhyiddin of sedition", "THE STAR", "CONFIRMED"),
    (38, "Sudan: 19m acutely hungry, UN warns", "UN", "OFFICIAL"),
    (39, "Yemen: drone kills four children in Lahij tent", "AL JAZEERA", "REPORTED"),
    (40, "Tatarstan: Ukraine drones hit Taneco refinery", "KYIV INDEP.", "REPORTED"),
    (41, "Russia: claims 918 Ukrainian drones downed", "CLAIM", "CLAIM"),
    (42, "Berlin: Germany summons Russian envoy", "REUTERS", "CONFIRMED"),
    (43, "Vatican: panel: many nuns, friars abused", "GUARDIAN", "CONFIRMED"),
    (44, "US policy: Trump signs permitting overhaul", "GUARDIAN", "CONFIRMED"),
    (45, "Paris: Le Pen vows to revoke Palestine move", "REPORTS", "REPORTED"),
    (46, "Lugano: OSCE ministers meet, split on Ukraine", "REUTERS", "CONFIRMED"),
    (47, "Belgrade: two Russians held in crypto-laundering raid", "REPORTS", "REPORTED"),
    (48, "Plesetsk: Soyuz lofts Russia's Rassvet satellites", "TASS", "OFFICIAL"),
    (49, "Jerusalem: Bennett MPs split to court Eisenkot", "AL JAZEERA", "CONFIRMED"),
    (50, "Tel Aviv: Flydubai flights to Israel resume", "REPORTS", "REPORTED"),
    (51, "Khartoum: Sudan hails UAE exit from the Quad", "ALLAFRICA", "CONFIRMED"),
    (52, "Pretoria: Ramaphosa: coalition fate up to DA", "NEWS24", "CONFIRMED"),
    (53, "Dhaka: Hasina to return; arrest warned", "TBS NEWS", "REPORTED"),
    (54, "Sylhet: mall fire kills one, injures about 15", "DAILY STAR", "REPORTED"),
    (55, "UNESCO: N. Korea taekwondo on heritage list", "AFP", "OFFICIAL"),
    (56, "Jakarta: Prabowo claims $200bn rare-earth find", "REPORTS", "CLAIM"),
    (57, "Sydney: record December heat passes 41°C", "REPORTS", "REPORTED"),
    (58, "Canberra: ASIO warns of copycat threat at Hanukkah", "ABC", "OFFICIAL"),
    (59, "Mexico: four mayors held in extortion sweep", "BLOOMBERG", "CONFIRMED"),
    (60, "Ottawa: Canada will miss 2030 climate target", "CBC", "OFFICIAL"),
    (61, "IUCN: Arabian oryx recover on Red List", "IUCN", "OFFICIAL"),
    (62, "Ohio: recount starts after 2,567 ballots missed", "AP", "OFFICIAL"),
    (63, "Bahamas: Tiger Woods back with a 77", "REUTERS", "CONFIRMED"),
    (64, "Lima: 7,000-year-old Chancay burials unearthed", "AFP", "CONFIRMED"),
]
NUMBERS = [
    ("4+", "killed in Kyiv strikes Thu"),
    ("+2.05°C", "November above pre-industrial"),
    ("543>850", "India seat cap backed 177–65"),
    ("181,000", "US jobless filings, 1969 low"),
    ("4,902", "Gaza families hit by flooding"),
    ("3,915", "Nepal missing declared dead"),
]
# map pin positions (x, y) inside the map box, stories 1..13
PINS = [(168, 17), (126, 12), (220, 44), (196, 42), (254, 26), (236, 30),
        (181, 33), (184, 56), (62, 34), (148, 15), (42, 28), (141, 27), (98, 60)]


# ---------------------------------------------------------------- layout
M = 10               # page margin
CW = W - 2 * M       # content width 1004


def card(x, y, w, h, item, hero=False):
    n, kicker, head, body, why, src, status, chip_label = item
    rect(x, y, x + w, y + h, fill=CREAM, outline=LINE, width=1)
    sh = 42 if hero else 38
    scene(n, x + 1, y + 1, w - 2, sh)
    pin(x + 15, y + 15, n, r=11)
    chip(x + w - 6, y + 5, chip_label)
    tx, twd = x + 9, w - 18
    cy = y + sh + 6
    ks = fit(kicker, "cond_b", 10.5 if hero else 9.5, twd, 8)
    text(tx, cy, kicker, "cond_b", ks, RED)
    cy += 14 if hero else 12
    hs = 20.5 if hero else 15.5
    while hs > 12.5 and len(wrap(head, "serif_b", hs, twd)) > 2:
        hs -= 0.5
    for ln in wrap(head, "serif_b", hs, twd)[:2]:
        text(tx, cy, ln, "serif_b", hs, INK)
        cy += hs + 2
    cy += 1
    bs = 12.5 if hero else 11.5
    while bs > 9.5 and len(wrap(body, "cond_sb", bs, twd)) > 2:
        bs -= 0.5
    for ln in wrap(body, "cond_sb", bs, twd)[:2]:
        text(tx, cy, ln, "cond_sb", bs, (52, 52, 56))
        cy += bs + 2
    if why:
        cy += 2
        ws = fit(why, "cond_b", 11.5, twd, 9)
        text(tx, cy, why, "cond_b", ws, NAVY)
        cy += 14
    pill(x + w - 8, y + h - 23, status, STATUS[status])
    text(tx, y + h - 21, src, "cond_sb", 11, GREY)


def world_map(x, y, w, h):
    rect(x, y, x + w, y + h, fill=(226, 236, 218), outline=LINE, width=1)
    text(x + 7, y + 3, "WHERE IT HAPPENED", "cond_b", 9, NAVY)
    text(x + w - 7, y + 3, "PINS 1–13", "cond_b", 9, NAVY, anchor="ra")
    # simplified continents (relative points, box is ~332x72)
    lands = [
        [(14, 26), (34, 16), (62, 14), (78, 24), (70, 38), (54, 44), (40, 40), (24, 38)],   # N America
        [(52, 48), (66, 48), (70, 60), (60, 70), (52, 62)],                                # S America
        [(140, 20), (160, 14), (172, 20), (166, 32), (148, 34), (140, 28)],                # Europe
        [(146, 38), (172, 36), (186, 46), (178, 66), (162, 68), (148, 54)],                # Africa
        [(172, 16), (230, 12), (272, 18), (262, 34), (232, 44), (214, 56), (200, 42),
         (182, 34)],                                                                       # Asia
        [(262, 54), (292, 52), (300, 62), (278, 68), (264, 64)],                           # Australia
    ]
    for pts in lands:
        poly([(x + px * w / 332, y + py * h / 72) for px, py in pts],
             fill=SAGE, outline=SAGE_D, width=0.8)
    for i, (px, py) in enumerate(PINS, 1):
        pin(x + px * w / 332, y + py * h / 72, i, r=8.5)


def main():
    # top bar
    rect(0, 0, W, 21, fill=NAVY)
    text(M, 4, "THE WORLD IN ONE DAY", "cond_b", 12, CREAM)
    text(W - M, 4, "64 DATED STORIES · 14 REGIONS · 13 DRAWN SCENES + MAP · SOURCED · TIMES UTC",
         "cond_b", 11, (255, 214, 64), anchor="ra")

    # masthead (compressed vs incumbent to give briefs more height)
    title = "Thursday 3 December 2026"
    ts = fit(title, "serif_b", 47, 648)
    text(M, 26, title, "serif_b", ts, INK)
    world_map(676, 25, 338, 66)
    sub = "Kyiv mall strike kills at least four · November past 2°C · India backs 850-seat house"
    text(M, 78, sub, "serif", fit(sub, "serif", 16.5, 660), RED)

    # numbers strip
    ny, nh = 100, 42
    line(M, ny, W - M, ny, fill=INK, width=1.6)
    text(M, ny + 6, "THURSDAY", "cond_b", 12, RED)
    text(M, ny + 21, "IN NUMBERS", "cond_b", 12, RED)
    col_w = (CW - 92) / 6
    for i, (num, cap) in enumerate(NUMBERS):
        cx = M + 92 + i * col_w
        if i:
            line(cx - 7, ny + 5, cx - 7, ny + nh - 4, fill=LINE, width=1)
        text(cx, ny + 3, num, "serif_b", fit(num, "serif_b", 27, col_w - 12), NAVY)
        cs = fit(cap, "cond_sb", 10.5, col_w - 10, 8)
        text(cx, ny + 30, cap, "cond_sb", cs, GREY)
    line(M, ny + nh, W - M, ny + nh, fill=INK, width=1.6)

    # timeline
    ty = ny + nh + 5
    rect(M, ty, W - M, ty + 21, fill=NAVY)
    text(M + 9, ty + 4, "THURSDAY IN UTC", "cond_b", 12, (255, 214, 64))
    tl = "01:59 Riyadh debris · 02:21 Mackay quake · morning Kyiv mall hit · India vote 177–65 · 15:00 Huang at Senate · 20:14 Clipper flyby"
    text(M + 118, ty + 4, tl, "cond_sb", fit(tl, "cond_sb", 12.5, CW - 128), CREAM)

    # heroes
    hy, hh = ty + 26, 178
    hw = (CW - 16) / 3
    for i, item in enumerate(HEROES):
        card(M + i * (hw + 8), hy, hw, hh, item, hero=True)

    # 10 scene cards, 5 + 5
    cy0, chh = hy + hh + 8, 146
    cw5 = (CW - 32) / 5
    for row in range(2):
        for i in range(5):
            card(M + i * (cw5 + 8), cy0 + row * (chh + 8), cw5, chh,
                 CARDS[row * 5 + i])

    # briefs header
    by = cy0 + 2 * chh + 16
    rect(M, by, W - M, by + 23, fill=NAVY)
    text(M + 9, by + 4, "ALSO ON THURSDAY 3 DECEMBER", "cond_b", 13.5, CREAM)
    text(W - M - 9, by + 4, "51 MORE STORIES · EACH SOURCED · SQUARE = HOW SURE",
         "cond_b", 13.5, (255, 214, 64), anchor="ra")

    # 51 briefs, 3 columns x 17 rows — font as large as each line allows
    fy = H - 52                      # date-check footer top
    top = by + 27
    row_h = (fy - 4 - top) / 17
    col_w = (CW - 24) / 3
    for idx, (n, head, src, status) in enumerate(BRIEFS):
        col, row = divmod(idx, 17)
        x = M + col * (col_w + 12)
        y = top + row * row_h
        if col:
            line(x - 6, top, x - 6, fy - 6, fill=LINE, width=0.8)
        text(x + 20, y + row_h / 2, str(n), "cond_b", 13, RED, anchor="rm")
        rect(x + 25, y + row_h / 2 - 6, x + 37, y + row_h / 2 + 6,
             fill=STATUS[status])
        src_w = tw(src, "cond_b", 9.5)
        text(x + col_w, y + row_h / 2, src, "cond_b", 9.5, GREY, anchor="rm")
        avail = col_w - 42 - src_w - 7
        fs = fit(head, "cond_sb", 14.5, avail, 10.5)
        text(x + 42, y + row_h / 2, head, "cond_sb", fs, INK, anchor="lm")

    # date-check footer: high-contrast navy band, two lines
    rect(M, fy, W - M, H - 8, fill=NAVY)
    l1 = ("DATE CHECK — NOT 3 DEC:  29 Nov Spain vote · 30 Nov Duterte trial · "
          "1 Dec Buffett dies, Mauritania boat, Estonia crossings shut · "
          "2 Dec Kyiv 24 dead, MLB lockout")
    text(M + 10, fy + 5, l1, "cond_b", fit(l1, "cond_b", 12.5, CW - 20), (255, 214, 64))
    lx = M + 10
    for label in ("CONFIRMED", "OFFICIAL", "REPORTED", "CLAIM"):
        rect(lx, fy + 27, lx + 11, fy + 38, fill=STATUS[label])
        text(lx + 15, fy + 26, label, "cond_b", 11, CREAM)
        lx += 15 + tw(label, "cond_b", 11) + 16
    note = ("November 2.05°C is a monthly figure released 3 Dec. Every numbered story "
            "happened or first broke Thu 3 Dec 2026. Scenes are drawings, not photographs.")
    text(W - M - 10, fy + 26, note, "cond_sb", fit(note, "cond_sb", 11, CW - (lx - M) - 24),
         CREAM, anchor="ra")

    out = img.resize((W, H), Image.LANCZOS).quantize(
        colors=256, method=Image.FASTOCTREE, dither=Image.NONE)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out.save(path, optimize=True)
    print(path, out.size, os.path.getsize(path), "bytes,",
          len(HEROES) + len(CARDS) + len(BRIEFS), "stories")


if __name__ == "__main__":
    main()
