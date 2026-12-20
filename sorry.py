import math as m
import os
import random as r
import turtle as t
import tkinter.font as tkf
import unicodedata

# Pillow renders Windows Segoe UI Emoji as full-colour emoji images.
# Install once with: python -m pip install pillow
try:
    from PIL import Image, ImageDraw, ImageFont, ImageTk
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


# ------------------------------------------------------------
# 100 WAYS TO SAY SORRY
# A rotating wheel of 100 apologies.
# Pink & white romantic theme with falling rose petals.
#
# CONTROLS
#   Space ........ show the next apology
#   P / click .... pause / resume
#   Up / Down .... faster / slower
#   B ............ switch English <-> Bangla
#   Click a spoke  show that apology in the centre
# ------------------------------------------------------------

# >>> Change these two names to personalise it <<<
TO_NAME = "My Dear"
FROM_NAME = "Your Bolod"

TICK = 16
INTERVAL = 9
R0 = 182
R_MAX = 342
SERIF = "Georgia"
SANS = "Helvetica"

ROSE = "#d6336c"
ROSE_RGB = (0.84, 0.20, 0.42)
PALE_PINK = (1.0, 0.90, 0.95)

BG_TOP = (0.96, 0.72, 0.72)      # rose gold (top)
BG_BOT = (1.0, 0.95, 0.93)       # warm blush white (bottom)
GOLD = (0.82, 0.55, 0.72)       # rose accent for rings and progress arc

EMOJI_FONT_FILE = r"C:\Windows\Fonts\seguiemj.ttf"
USE_PIL_EMOJI = PIL_AVAILABLE and os.path.exists(EMOJI_FONT_FILE)


PHRASES = [
    "I'm so sorry. 🥺💔",
    "I was wrong. 😔🙏",
    "Please forgive me. 🥹❤️",
    "I take full responsibility. 🙏",
    "That was my mistake. 😞",
    "I should have listened. 🥺👂",
    "I owe you an apology. 🙏❤️",
    "I didn't mean to hurt you. 💔🥺",
    "I'm sorry I let you down. 😔",
    "I messed up. 😞💔",
    "I'm truly sorry. 🥹❤️",
    "I regret my words. 😔",
    "I was selfish. 🥺",
    "I should have been there. 🤗💔",
    "I'm sorry for yelling. 😞🙏",
    "I'm sorry I wasn't honest. 🥺",
    "I was not thinking of you. 😔💔",
    "I handled it badly. 😞",
    "I'm ashamed of how I acted. 🥹",
    "You deserved better. ❤️🙏",
    "I'm sorry I broke my promise. 💔",
    "I'm sorry I forgot. 🥺",
    "I put my pride first. 😔",
    "I'm sorry I didn't call. 📱💔",
    "I was unfair to you. 😞",
    "I judged too quickly. 🥺",
    "I'm sorry I dismissed you. 😔❤️",
    "I should have trusted you. 🤝",
    "I'm sorry I interrupted. 🙏",
    "I wasn't fair. 😞💔",
    "I made it about me. 🥺",
    "I'm sorry I was distant. 💔",
    "I'm sorry I was late again. ⏳😔",
    "I ignored what you needed. 🥺",
    "I let my temper win. 😞",
    "I said things I didn't mean. 💔🥹",
    "I'm sorry I made you worry. ❤️😔",
    "I didn't see your side. 🥺",
    "I should have asked first. 🙏",
    "I'm sorry I stayed silent. 🤐💔",
    "I took you for granted. 😔",
    "I'm sorry I was careless. 🥺",
    "My words were unkind. 💔",
    "I'm sorry for the silence. 😞",
    "I was too proud to say it. 🥹",
    "I'm sorry I wasn't listening. 👂😔",
    "I hurt someone I love. ❤️💔",
    "I'm sorry I broke your trust. 🥺",
    "I should have said it sooner. 🙏",
    "I'm sorry it took so long. ⏳🥹",
    "I'm sorry I made excuses. 😔",
    "No excuses, just sorry. 🙏❤️",
    "I want to make it right. 🥹",
    "Let me make it up to you. ❤️🤗",
    "I'm here to listen now. 👂❤️",
    "I'll do better, I promise. 🤞🥺",
    "I'll be more patient. 🌸",
    "I'm learning from this. 🙏",
    "Tell me how to fix it. 🥹❤️",
    "I miss you, and I'm sorry. 🥺💔",
    "You matter more than winning. ❤️",
    "I can't lose you over this. 🥹💔",
    "I'm sorry for the hurt. 😔",
    "I'm sorry for the tears. 😢",
    "I wish I could undo it. 🥺",
    "I'd take it back if I could. 💔",
    "I'm sorry for my harsh words. 😞",
    "I was scared and lashed out. 🥺",
    "I let stress speak for me. 😔",
    "I'm sorry I wasn't kind. ❤️🙏",
    "You didn't deserve that. 🥹",
    "It was never your fault. ❤️",
    "I'm sorry I blamed you. 😔💔",
    "I'm sorry I compared us. 🥺",
    "I'm sorry I overreacted. 😞",
    "I misunderstood you. 🥹",
    "I wasn't there for you. 💔",
    "I should have shown up. 🤗",
    "I'm sorry I missed it. 😔",
    "I forgot what mattered. 🥺",
    "I was busy, not present. ⏳💔",
    "I took it out on you. 😞",
    "I'm sorry for the bad timing. 🥹",
    "I made you feel small. 💔",
    "I'm sorry I wasn't gentle. 🌸",
    "I'm sorry I held a grudge. 😔",
    "I let it go on too long. 🥺",
    "I should have spoken first. 🙏",
    "I'm sorry I lied. 😢",
    "I'm sorry I hid the truth. 💔",
    "You can trust me again. 🤝❤️",
    "Give me another chance. 🥹🙏",
    "I'm ready to talk. ❤️",
    "I'm sorry, and I mean it. 🥺",
    "I'm sorry from my heart. ❤️🙏",
    "Forgive me when you can. 🥹",
    "I'm grateful for you. 🌹❤️",
    "I love you, and I'm sorry. ❤️🥺",
    "Can we start over? 🥹🌸",
    "I'm sorry. Always. ❤️♾️",
]

# Bangla text only. The emoji are taken from the English phrase at the same
# position, so both lists must stay in the same order.
PHRASES_BN = [
    "আমি সত্যিই দুঃখিত।",
    "আমি ভুল ছিলাম।",
    "দয়া করে আমাকে ক্ষমা করো।",
    "আমি পুরো দায়িত্ব নিচ্ছি।",
    "ওটা আমারই ভুল ছিল।",
    "আমার শোনা উচিত ছিল।",
    "তোমার কাছে আমার ক্ষমা চাওয়া উচিত।",
    "তোমাকে কষ্ট দিতে চাইনি।",
    "তোমাকে হতাশ করার জন্য দুঃখিত।",
    "আমি সব গুলিয়ে ফেলেছি।",
    "আমি সত্যিই অনুতপ্ত।",
    "আমার কথাগুলোর জন্য অনুতপ্ত।",
    "আমি স্বার্থপর ছিলাম।",
    "তোমার পাশে থাকা উচিত ছিল।",
    "চিৎকার করার জন্য দুঃখিত।",
    "সৎ ছিলাম না, সেজন্য দুঃখিত।",
    "আমি তোমার কথা ভাবিনি।",
    "আমি ব্যাপারটা খারাপভাবে সামলেছি।",
    "নিজের আচরণে আমি লজ্জিত।",
    "তুমি আরও ভালো কিছু প্রাপ্য ছিলে।",
    "কথা রাখতে পারিনি, দুঃখিত।",
    "ভুলে গিয়েছিলাম, দুঃখিত।",
    "আমি নিজের অহংকারকে আগে রেখেছিলাম।",
    "ফোন করিনি, দুঃখিত।",
    "আমি তোমার প্রতি অবিচার করেছি।",
    "আমি খুব তাড়াতাড়ি বিচার করে ফেলেছি।",
    "তোমাকে অবহেলা করেছি, দুঃখিত।",
    "তোমাকে বিশ্বাস করা উচিত ছিল।",
    "কথা কেটে দিয়েছি, দুঃখিত।",
    "আমি ন্যায্য ছিলাম না।",
    "সবকিছু আমার নিজের করে ফেলেছি।",
    "দূরে সরে গিয়েছিলাম, দুঃখিত।",
    "আবার দেরি করলাম, দুঃখিত।",
    "তোমার প্রয়োজন আমি উপেক্ষা করেছি।",
    "রাগকে জিততে দিয়েছি।",
    "যা বলতে চাইনি, তাই বলে ফেলেছি।",
    "তোমাকে চিন্তায় ফেলেছি, দুঃখিত।",
    "তোমার দিকটা আমি দেখিনি।",
    "আগে তোমাকে জিজ্ঞেস করা উচিত ছিল।",
    "চুপ করে ছিলাম, দুঃখিত।",
    "তোমাকে আমি গুরুত্ব দিইনি।",
    "অসাবধান ছিলাম, দুঃখিত।",
    "আমার কথাগুলো নির্দয় ছিল।",
    "নীরবতার জন্য দুঃখিত।",
    "অহংকারে মুখ ফুটে বলতে পারিনি।",
    "তোমার কথা শুনিনি, দুঃখিত।",
    "যাকে ভালোবাসি, তাকেই কষ্ট দিয়েছি।",
    "তোমার বিশ্বাস ভেঙেছি, দুঃখিত।",
    "আরও আগে বলা উচিত ছিল।",
    "এত দেরি হলো, দুঃখিত।",
    "অজুহাত দিয়েছি, দুঃখিত।",
    "কোনো অজুহাত নয়, শুধু দুঃখিত।",
    "আমি সব ঠিক করে দিতে চাই।",
    "আমাকে সুযোগ দাও, পুষিয়ে দেব।",
    "এখন আমি শুনতে এসেছি।",
    "আরও ভালো হব, কথা দিচ্ছি।",
    "আরও ধৈর্য ধরব।",
    "এ থেকে আমি শিখছি।",
    "বলো, কীভাবে ঠিক করব।",
    "তোমাকে মিস করছি, আর দুঃখিত।",
    "জেতার চেয়ে তুমি অনেক বেশি জরুরি।",
    "এ নিয়ে তোমাকে হারাতে পারব না।",
    "কষ্টের জন্য দুঃখিত।",
    "চোখের জলের জন্য দুঃখিত।",
    "ইচ্ছে করে সব মুছে ফেলতে পারতাম।",
    "পারলে সব ফিরিয়ে নিতাম।",
    "কড়া কথার জন্য দুঃখিত।",
    "ভয় পেয়ে আঘাত করেছিলাম।",
    "চাপের মুখে ভুল কথা বলেছি।",
    "আমি দয়ালু ছিলাম না, দুঃখিত।",
    "তুমি এটা প্রাপ্য ছিলে না।",
    "এটা কখনোই তোমার দোষ ছিল না।",
    "তোমাকে দোষ দিয়েছি, দুঃখিত।",
    "আমাদের তুলনা করেছি, দুঃখিত।",
    "বাড়াবাড়ি করেছি, দুঃখিত।",
    "আমি তোমাকে ভুল বুঝেছিলাম।",
    "তোমার পাশে ছিলাম না।",
    "তোমার জন্য হাজির হওয়া উচিত ছিল।",
    "সেটা মিস করেছি, দুঃখিত।",
    "কোনটা জরুরি, ভুলে গিয়েছিলাম।",
    "ব্যস্ত ছিলাম, কাছে ছিলাম না।",
    "রাগটা তোমার ওপর ঝেড়েছি।",
    "অসময়ের জন্য দুঃখিত।",
    "তোমাকে ছোট করেছি।",
    "কোমল হতে পারিনি, দুঃখিত।",
    "মনে রাগ পুষে রেখেছিলাম, দুঃখিত।",
    "ব্যাপারটা অনেক দূর গড়াতে দিয়েছি।",
    "আগে আমারই কথা বলা উচিত ছিল।",
    "মিথ্যা বলেছি, দুঃখিত।",
    "সত্যি লুকিয়েছি, দুঃখিত।",
    "তুমি আবার আমাকে বিশ্বাস করতে পারো।",
    "আমাকে আরেকটা সুযোগ দাও।",
    "কথা বলতে আমি তৈরি।",
    "দুঃখিত, আর সত্যিই বলছি।",
    "মন থেকে দুঃখিত।",
    "যখন পারো, ক্ষমা করে দিও।",
    "তুমি আছ বলে আমি কৃতজ্ঞ।",
    "তোমাকে ভালোবাসি, আর দুঃখিত।",
    "আবার নতুন করে শুরু করি?",
    "দুঃখিত। সবসময়।",
]

N = len(PHRASES)
assert N == 100, N
assert len(PHRASES_BN) == N, len(PHRASES_BN)


# ---------------- screen setup ----------------

s = t.Screen()
s.setup(800, 800)


def hx(c):
    return "#%02x%02x%02x" % tuple(
        int(max(0, min(1, v)) * 255) for v in c
    )


def mix(a, b, k):
    return tuple(p + (q - p) * k for p, q in zip(a, b))


def clamp(v):
    return max(0.0, min(1.0, v))


def pick_font(candidates, default):
    have = set(tkf.families())
    for name in candidates:
        if name in have:
            return name
    return default


BN_FONT = pick_font(
    ("Nirmala UI", "Vrinda", "Noto Sans Bengali", "Lohit Bengali",
     "Bangla MN"), SANS)
EMOJI_FAMILY = pick_font(
    ("Segoe UI Emoji", "Apple Color Emoji", "Noto Color Emoji"), SANS)
FAMILY = {"en": SANS, "bn": BN_FONT}

s.bgcolor(hx(BG_TOP))
s.title("100 Ways to Say Sorry")
s.tracer(0)

cv = s.getcanvas()
rng = r.Random(7)


# --------------- background: gradient, sparkles, rings ----------------

BANDS = 80

for i in range(BANDS):
    y0 = -420 + 840 * i / BANDS
    c = mix(BG_TOP, BG_BOT, (i / (BANDS - 1)) ** 1.4)

    cv.create_rectangle(
        -430, y0, 430, y0 + 840 / BANDS + 1,
        fill=hx(c), outline=""
    )


def sparkle_colour(b):
    return hx(mix(PALE_PINK, (0.93, 0.35, 0.60), clamp(b)))


# Small rose sparkles in the corners, outside the wheel.
sparkles = []

while len(sparkles) < 30:
    x, y = rng.uniform(-400, 400), rng.uniform(-400, 400)

    if m.hypot(x, y) < 375:
        continue

    b = rng.uniform(0.3, 1.0)
    sparkles.append((
        cv.create_text(
            x, y, text="✦",
            font=(SANS, rng.choice((7, 9, 11))),
            fill=sparkle_colour(b)
        ), b
    ))


for rad, k in ((R0 - 14, 0.35), (R0 - 19, 0.12)):
    cv.create_oval(
        -rad, -rad, rad, rad,
        outline=hx(mix(BG_TOP, GOLD, k)),
        width=1
    )

RING = 366

cv.create_oval(
    -RING, -RING, RING, RING,
    outline=hx(mix(BG_TOP, GOLD, 0.18)),
    width=1
)


# ---------------- falling rose petals and tiny hearts ----------------

PETAL_COUNT = 24
petals = []


def petal_points(x, y, size, angle):
    # A soft, pointed rose-petal shape.
    points = []
    for j in range(10):
        a = 2 * m.pi * j / 10 + angle
        radius = size * (0.72 + 0.28 * m.sin(a))
        points.extend((x + m.cos(a) * radius,
                       y + m.sin(a) * radius * 1.35))
    return points


for i in range(PETAL_COUNT):
    x = rng.uniform(-390, 390)
    y = rng.uniform(-420, 420)
    size = rng.uniform(4.5, 8.5)
    speed = rng.uniform(1.0, 2.5)
    drift = rng.uniform(0.5, 1.5)
    phase = rng.uniform(0, 2 * m.pi)
    angle = rng.uniform(0, 2 * m.pi)

    if i < 18:
        shade = rng.choice((
            (1.0, 0.38, 0.58),
            (1.0, 0.58, 0.70),
            (0.92, 0.25, 0.48),
            (1.0, 0.72, 0.78)
        ))
        item = cv.create_polygon(
            petal_points(x, y, size, angle),
            fill=hx(shade), outline="", smooth=True
        )
        kind = "petal"
    else:
        item = cv.create_text(
            x, y, text="♥",
            font=(SANS, int(size * 2)),
            fill=rng.choice(("#ff6b91", "#ff9ab5", "#f04f78"))
        )
        kind = "heart"

    petals.append({
        "id": item, "x": x, "y": y, "size": size,
        "speed": speed, "drift": drift,
        "phase": phase, "angle": angle, "kind": kind
    })


def animate_petals():
    for p in petals:
        p["y"] -= p["speed"]
        p["phase"] += 0.045
        p["x"] += m.sin(p["phase"]) * p["drift"]

        if p["y"] < -435:
            p["y"] = 435
            p["x"] = rng.uniform(-390, 390)

        if p["kind"] == "petal":
            cv.coords(
                p["id"],
                *petal_points(
                    p["x"], p["y"], p["size"],
                    p["angle"] + m.sin(p["phase"]) * 0.35
                )
            )
        else:
            cv.coords(p["id"], p["x"], p["y"])


# ---------------- emoji helpers ----------------

def split_text_and_emoji(value):
    """Separate trailing emoji so the message text can stay black."""
    for index, char in enumerate(value):
        code = ord(char)
        if (unicodedata.category(char) == "So" or code >= 0x1F000
                or code in (0xFE0E, 0xFE0F, 0x200D)):
            return value[:index].rstrip(), value[index:]
    return value, ""


_emoji_cache = {}


def make_colour_emoji(text, size):
    """Return a cached Tk PhotoImage with full-colour Windows emoji."""
    if not text or not USE_PIL_EMOJI:
        return None

    key = (text, size)
    if key in _emoji_cache:
        return _emoji_cache[key]

    photo = None
    try:
        font = ImageFont.truetype(EMOJI_FONT_FILE, size=size)
        probe = Image.new("RGBA", (4, 4), (0, 0, 0, 0))
        draw = ImageDraw.Draw(probe)
        bbox = draw.textbbox((0, 0), text, font=font, embedded_color=True)
        pad = 5
        image = Image.new("RGBA", (max(1, bbox[2] - bbox[0] + pad * 2),
                                    max(1, bbox[3] - bbox[1] + pad * 2)),
                          (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        draw.text((pad - bbox[0], pad - bbox[1]), text, font=font,
                  embedded_color=True)
        photo = ImageTk.PhotoImage(image)
    except Exception:
        photo = None

    _emoji_cache[key] = photo
    return photo


# ---------------- state ----------------

lang = "en"
tick = 0
rot = 0.0
shown = 0
cur = None
cur_t = 0
done_t = None
finale_shown = False
finale_on = False
paused = False
speed_mul = 1.0
reveal_clock = 0.0

fs = 9
spoke_font = None
spoke_font_b = None


def parts(i):
    """Return (plain text, emoji) for apology i in the current language."""
    plain_en, emoji = split_text_and_emoji(PHRASES[i])
    if lang == "bn":
        return PHRASES_BN[i], emoji
    return plain_en, emoji


def fit_font_size(language):
    size = 12
    while size > 9:
        f = tkf.Font(root=cv, family=FAMILY[language], size=size)
        longest = 0
        for i in range(N):
            plain, emoji = (PHRASES_BN[i], split_text_and_emoji(PHRASES[i])[1]) \
                if language == "bn" else split_text_and_emoji(PHRASES[i])
            longest = max(longest, f.measure(plain + "  " + emoji))
        if longest <= R_MAX - R0:
            break
        size -= 1
    return size


# ---------------- spokes ----------------

spokes = []

for i in range(N):
    th = m.pi / 2 - 2 * m.pi * i / N

    sid = cv.create_text(
        0, 0, text="", font=(SANS, 9), fill="#000000",
        anchor="w", state="hidden"
    )
    eimg = cv.create_image(0, 0, anchor="center", state="hidden")
    etxt = cv.create_text(0, 0, text="", anchor="w", state="hidden")

    spokes.append(dict(
        id=sid, eimg=eimg, etxt=etxt,
        photo=None, emode=None, ew=0, tw=0, tw_b=0,
        th=th, born=None, fill="#000000", bold=False
    ))


def set_spoke_content(i):
    """(Re)build the text and emoji of one spoke for the current language."""
    p = spokes[i]
    plain, emoji = parts(i)
    fam = FAMILY[lang]
    vis = "normal" if p["born"] is not None else "hidden"

    cv.itemconfig(p["id"], text=plain, font=(fam, fs),
                  fill="#000000", state=vis)
    p["tw"] = spoke_font.measure(plain)
    p["tw_b"] = spoke_font_b.measure(plain)
    p["fill"] = "#000000"
    p["bold"] = False

    photo = make_colour_emoji(emoji, fs + 3)
    p["photo"] = photo

    if photo is not None:
        cv.itemconfig(p["eimg"], image=photo, state=vis)
        cv.itemconfig(p["etxt"], state="hidden")
        p["emode"] = "img"
        p["ew"] = photo.width()
    elif emoji:
        cv.itemconfig(p["etxt"], text=emoji, font=(EMOJI_FAMILY, fs),
                      state=vis)
        cv.itemconfig(p["eimg"], state="hidden")
        p["emode"] = "txt"
        p["ew"] = tkf.Font(root=cv, family=EMOJI_FAMILY,
                           size=fs).measure(emoji)
    else:
        cv.itemconfig(p["eimg"], state="hidden")
        cv.itemconfig(p["etxt"], state="hidden")
        p["emode"] = None
        p["ew"] = 0


# ---------------- centre clear zone ----------------
# An opaque pastel disc hides spoke text that would pass behind the centre.
# It also pulses softly. Centre labels are created afterwards, so they stay
# above it.
CENTER_CLEAR_RADIUS = 151
center_clear = cv.create_oval(
    -CENTER_CLEAR_RADIUS, -CENTER_CLEAR_RADIUS,
    CENTER_CLEAR_RADIUS, CENTER_CLEAR_RADIUS,
    fill="#ffe6e3", outline="#f0bdb8", width=1
)

# ---------------- centre ----------------

title = cv.create_text(
    0, -72, text="", font=(SANS, 8, "bold"), fill="#000000"
)

title2 = cv.create_text(
    0, -56, text="", font=(SANS, 8, "bold"), fill="#000000"
)

phrase = cv.create_text(
    0, -12,
    text="",
    font=(SERIF, 13, "italic"),
    fill="#000000",
    width=240,
    justify="center",
    anchor="center"
)
# Emoji, divider and counter are positioned from the real text bounds.
phrase_emoji = cv.create_image(0, 0, anchor="center")
center_emoji_photo = None
center_emoji_fallback = None

rule = cv.create_line(-26, 60, 26, 60, fill="#000000", width=1)

counter = cv.create_text(
    0, 82, text="", font=(SANS, 9, "bold"), fill="#000000"
)

arc = cv.create_arc(
    -RING, -RING, RING, RING,
    start=90, extent=-0.01, style="arc",
    outline=hx(GOLD), width=2
)

# Personal labels in the corners.
to_label = cv.create_text(
    -390, -390, anchor="nw", text="To: ♥ " + TO_NAME,
    font=(SANS, 10, "bold"), fill=ROSE
)
from_label = cv.create_text(
    390, 390, anchor="se", text="From: " + FROM_NAME,
    font=(SANS, 10, "bold"), fill=ROSE
)


def center_font(finale=False):
    if lang == "bn":
        return (BN_FONT, 17 if finale else 13, "bold" if finale else "normal")
    if finale:
        return (SERIF, 18, "bold italic")
    return (SERIF, 13, "italic")


def show_center_text(plain, emoji_text, counter_text, font):
    global center_emoji_photo, center_emoji_fallback

    cv.itemconfig(phrase, text=plain, font=font)

    if center_emoji_fallback is not None:
        cv.delete(center_emoji_fallback)
        center_emoji_fallback = None

    # Measure the rendered message, then place emoji / divider / counter
    # beneath its real bottom edge so nothing overlaps.
    cv.coords(phrase, 0, -12)
    cv.update_idletasks()
    text_box = cv.bbox(phrase)
    text_bottom = text_box[3] if text_box else 12

    center_emoji_photo = make_colour_emoji(emoji_text, 22)
    if center_emoji_photo is not None:
        cv.itemconfig(phrase_emoji, image=center_emoji_photo)
        emoji_y = text_bottom + 17 + center_emoji_photo.height() / 2
        cv.coords(phrase_emoji, 0, emoji_y)
        emoji_bottom = emoji_y + center_emoji_photo.height() / 2
    elif emoji_text:
        cv.itemconfig(phrase_emoji, image="")
        center_emoji_fallback = cv.create_text(
            0, text_bottom + 19, text=emoji_text,
            font=(EMOJI_FAMILY, 18), anchor="center"
        )
        emoji_box = cv.bbox(center_emoji_fallback)
        emoji_bottom = emoji_box[3] if emoji_box else text_bottom + 32
    else:
        cv.itemconfig(phrase_emoji, image="")
        cv.coords(phrase_emoji, 0, text_bottom + 17)
        emoji_bottom = text_bottom

    divider_y = emoji_bottom + 15
    cv.coords(rule, -26, divider_y, 26, divider_y)
    cv.coords(counter, 0, divider_y + 22)
    cv.itemconfig(counter, text=counter_text)


# ---------------- heart burst ----------------

hearts = []


def burst(n):
    for _ in range(n):
        a = rng.uniform(0, 2 * m.pi)
        sp = rng.uniform(1.2, 3.2)
        x, y = 157 * m.cos(a), 157 * m.sin(a)

        hid = cv.create_text(
            x, y, text="♥",
            font=(SANS, rng.choice((9, 11, 13, 15))),
            fill=ROSE
        )
        hearts.append({
            "id": hid, "x": x, "y": y,
            "vx": m.cos(a) * sp, "vy": m.sin(a) * sp,
            "life": 1.0, "decay": rng.uniform(0.012, 0.022)
        })

    while len(hearts) > 80:
        cv.delete(hearts.pop(0)["id"])


def animate_hearts():
    for h in hearts[:]:
        h["x"] += h["vx"]
        h["y"] += h["vy"]
        h["life"] -= h["decay"]

        if h["life"] <= 0:
            cv.delete(h["id"])
            hearts.remove(h)
            continue

        cv.coords(h["id"], h["x"], h["y"])
        cv.itemconfig(h["id"], fill=hx(mix(PALE_PINK, ROSE_RGB, h["life"])))


# ---------------- centre content ----------------

def show_center(i):
    global cur, cur_t, finale_on

    cur, cur_t, finale_on = i, tick, False

    plain, emoji = parts(i)
    show_center_text(plain, emoji, "№ %03d" % (i + 1), center_font())
    burst(6)


def show_finale():
    global cur, cur_t, finale_on

    cur, cur_t, finale_on = None, tick, True

    if lang == "bn":
        text = "দুঃখিত, %s" % TO_NAME
    else:
        text = "Sorry, %s" % TO_NAME

    show_center_text(text, "❤️🌹", "♥   ♥   ♥", center_font(True))
    burst(22)


def show_random():
    show_center(rng.choice([k for k in range(N) if k != cur]))


# ---------------- language ----------------

def apply_language():
    global fs, spoke_font, spoke_font_b

    fam = FAMILY[lang]
    fs = fit_font_size(lang)
    spoke_font = tkf.Font(root=cv, family=fam, size=fs)
    spoke_font_b = tkf.Font(root=cv, family=fam, size=fs, weight="bold")

    for i in range(N):
        set_spoke_content(i)

    if lang == "bn":
        cv.itemconfig(title, text="ক্ষমা চাওয়ার", font=(BN_FONT, 10, "bold"))
        cv.itemconfig(title2, text="১০০টি উপায়", font=(BN_FONT, 10, "bold"))
    else:
        cv.itemconfig(title, text="1 0 0   W A Y S   T O   S A Y",
                      font=(SANS, 8, "bold"))
        cv.itemconfig(title2, text="S O R R Y", font=(SANS, 8, "bold"))

    if finale_on:
        show_finale()
    elif cur is not None:
        show_center(cur)


# ---------------- placing spokes ----------------

def place(p, slide, bold):
    a = (p["th"] + rot) % (2 * m.pi)
    rr = R0 + slide

    ca, sa = m.cos(a), -m.sin(a)
    x, y = rr * ca, rr * sa

    if m.pi / 2 < a < 3 * m.pi / 2:
        ang, anc = (m.degrees(a) + 180) % 360, "e"
    else:
        ang, anc = m.degrees(a) % 360, "w"

    cv.coords(p["id"], x, y)
    cv.itemconfig(p["id"], angle=ang, anchor=anc)

    # The emoji sits at the outer end of the text, in its original colour.
    tw = p["tw_b"] if bold else p["tw"]
    re_ = rr + tw + 3

    if p["emode"] == "img":
        c = re_ + p["ew"] / 2
        cv.coords(p["eimg"], c * ca, c * sa)
    elif p["emode"] == "txt":
        cv.coords(p["etxt"], re_ * ca, re_ * sa)
        cv.itemconfig(p["etxt"], angle=ang, anchor=anc)


# ---------------- reveal logic ----------------

def reveal_next():
    global shown, done_t

    if shown >= N:
        show_random()
        return

    i = shown
    spokes[i]["born"] = tick
    set_spoke_content(i)
    show_center(i)

    shown += 1
    cv.itemconfig(arc, extent=-max(0.01, min(359.9, 360 * shown / N)))

    if shown == N:
        done_t = tick


# ---------------- controls ----------------

def toggle_pause(event=None):
    global paused
    paused = not paused


def faster(event=None):
    global speed_mul
    speed_mul = min(4.0, speed_mul + 0.5)


def slower(event=None):
    global speed_mul
    speed_mul = max(0.0, speed_mul - 0.5)


def toggle_language(event=None):
    global lang
    lang = "bn" if lang == "en" else "en"
    apply_language()


def on_click(event):
    w = event.widget
    x, y = w.canvasx(event.x), w.canvasy(event.y)
    radius = m.hypot(x, y)

    if R0 - 10 < radius < RING:
        a = m.atan2(-y, x) % (2 * m.pi)
        best, best_d = None, 1e9

        for i, p in enumerate(spokes):
            if p["born"] is None:
                continue
            d = abs((p["th"] + rot) % (2 * m.pi) - a)
            d = min(d, 2 * m.pi - d)
            if d < best_d:
                best, best_d = i, d

        if best is not None and best_d < 1.2 * m.pi / N:
            show_center(best)
            return

    toggle_pause()


cv.bind("<Button-1>", on_click)

for key in ("space",):
    s.onkey(reveal_next, key)
for key in ("p", "P"):
    s.onkey(toggle_pause, key)
for key in ("b", "B"):
    s.onkey(toggle_language, key)
s.onkey(faster, "Up")
s.onkey(slower, "Down")
s.listen()


# ---------------- main loop ----------------

def step():
    global tick, rot, reveal_clock, finale_shown

    if paused:
        cv.after(TICK, step)
        return

    tick += 1
    rot -= (0.0006 + (0.0006 if shown >= N else 0)) * speed_mul

    # reveal the next apology
    reveal_clock += speed_mul
    if shown < N and reveal_clock >= INTERVAL:
        reveal_clock = 0
        reveal_next()

    # when finished: finale message first, then keep the centre alive
    if done_t:
        if not finale_shown and (tick - done_t) >= 60:
            finale_shown = True
            show_finale()
        elif (finale_shown and (tick - done_t) > 150
              and (tick - cur_t) > 170):
            show_random()

    # spokes: slide out, highlight the current one, sweep when complete
    sweep = (tick * 0.22) % N

    for i, p in enumerate(spokes):
        if p["born"] is None:
            continue

        u = clamp((tick - p["born"]) / 10)
        e = 1 - (1 - u) ** 3
        is_cur = (i == cur)

        place(p, (1 - e) * 18, is_cur)

        glow = 0.0
        if done_t and not is_cur:
            d = abs(i - sweep)
            d = min(d, N - d)
            glow = m.exp(-(d / 3.0) ** 2)

        if is_cur:
            fill = ROSE
        elif glow > 0.02:
            fill = hx(mix((0, 0, 0), ROSE_RGB, glow * 0.9))
        else:
            fill = "#000000"

        if fill != p["fill"]:
            cv.itemconfig(p["id"], fill=fill)
            p["fill"] = fill

        if is_cur != p["bold"]:
            fam = FAMILY[lang]
            cv.itemconfig(
                p["id"],
                font=(fam, fs, "bold") if is_cur else (fam, fs)
            )
            p["bold"] = is_cur

    # soft pulse of the centre disc
    k = 0.5 + 0.5 * m.sin(tick * 0.07)
    rad = CENTER_CLEAR_RADIUS + 3 * m.sin(tick * 0.05)
    cv.coords(center_clear, -rad, -rad, rad, rad)
    cv.itemconfig(
        center_clear,
        outline=hx(mix((0.94, 0.74, 0.72), (0.90, 0.42, 0.50), k)),
        width=1 + k * 1.5
    )

    animate_petals()
    animate_hearts()

    # twinkle
    for _ in range(2):
        sid, b = rng.choice(sparkles)
        cv.itemconfig(sid, fill=sparkle_colour(b * rng.uniform(0.3, 1.3)))

    cv.after(TICK, step)


# ---------------- run animation ----------------

apply_language()

try:
    cv.after(300, step)
    t.done()

except (t.Terminator, Exception):
    pass
