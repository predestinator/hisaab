# Builds the demo video from testnet screenshots: scenes -> clips -> one mp4.
import subprocess, os, textwrap
from PIL import Image, ImageDraw, ImageFont

W, H, CAP = 1280, 720, 92
VIEW = H - CAP
SANS = "/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf"
MONO = "/usr/share/fonts/truetype/sand-box/google/JetBrains Mono/JetBrainsMono-VariableFont_wght.ttf"
os.makedirs("frames", exist_ok=True)
INK, BG, ACC = (24, 24, 27), (250, 248, 243), (34, 110, 84)

def font(path, size, bold=False):
    f = ImageFont.truetype(path, size)
    try:
        f.set_variation_by_name("Bold" if bold else "Regular")
    except Exception:
        pass
    return f

def caption(text, out):
    im = Image.new("RGB", (W, CAP), INK)
    d = ImageDraw.Draw(im)
    f = font(SANS, 25)
    lines = textwrap.wrap(text, 88)
    y = (CAP - len(lines) * 34) // 2
    for ln in lines:
        d.text((40, y), ln, font=f, fill=(245, 245, 240))
        y += 34
    d.rectangle([0, 0, 8, CAP], fill=ACC)
    im.save(out)

def card(title, body, out, mono=None):
    im = Image.new("RGB", (W, VIEW), BG)
    d = ImageDraw.Draw(im)
    d.text((80, 70), title, font=font(SANS, 52, True), fill=INK)
    y = 160
    for para in body:
        for ln in textwrap.wrap(para, 58):
            d.text((80, y), ln, font=font(SANS, 30), fill=(60, 60, 66))
            y += 44
        y += 18
    if mono:
        box = [80, y, W - 80, VIEW - 40]
        d.rounded_rectangle(box, 14, fill=(30, 32, 36))
        fm = font(MONO, 19)
        rows = (box[3] - box[1] - 30) // 27
        cols = [mono] if len(mono) <= rows else [mono[:rows], mono[rows:]]
        for ci, col_lines in enumerate(cols):
            yy = y + 22
            for ln in col_lines:
                col = (130, 220, 160) if ln.startswith(("OK", "ok", "PASS")) else (225, 225, 225)
                d.text((104 + ci * 560, yy), ln, font=fm, fill=col)
                yy += 27
    im.save(out)

def page(src, out, top_crop=0, bottom_crop=215):
    im = Image.open(src).convert("RGB")
    im = im.crop((0, top_crop, im.width, im.height - bottom_crop))
    if im.height < VIEW:
        bg = Image.new("RGB", (W, VIEW), (255, 255, 255))
        bg.paste(im, (0, 0))
        im = bg
    im.save(out)
    return im.height

R = "raw/"
scenes = [
    ("card", ("Hisaab", ["A shared udhaar khata on gno.land.",
                          "Record who owes whom, let the other side confirm, log repayments until it is settled.",
                          "Built for the Gnome Tavern Hackathon. Running live on the onyx-1 testnet."]),
     "Hisaab: an IOU ledger realm. It records money owed between people and never holds any coins.", 7),
    ("card", ("The problem", ["Friends and family lend each other money all the time.",
                               "One person forgets, the other remembers a different number, and the awkward chat starts.",
                               "Hisaab keeps one record that both sides have agreed to, on a public chain."]),
     "Why: one shared record instead of two memories.", 7),
    ("page", R + "home_before.png", "The realm home on onyx-1: totals, how it works, and the latest entries with their status.", 11),
    ("page", R + "help_record_before.png", "Record is a plain realm function. gnoweb gives it a form and a ready gnokey command: debtor, amount, note.", 9),
    ("page", R + "addr_p_before.png", "Priya's page. Ravi says she owes ₹2,500 for concert tickets. It is pending until she confirms or disputes.", 10),
    ("page", R + "entry2_before.png", "Entry #2: Ravi says he paid Amit ₹450. A debtor's payment is only a claim until the creditor accepts it.", 9),
    ("card", ("Two real testnet transactions", ["Priya confirms entry #4. Amit accepts Ravi's ₹450 payment on entry #2."],
              open(R + "live_tx.txt").read().strip().splitlines()),
     "Live on onyx-1, signed with gnokey. The caller is taken from the realm context, so nobody can act for someone else.", 11),
    ("page", R + "entry2_after.png", "Entry #2 is now settled. Every step is kept in the entry history.", 8),
    ("page", R + "addr_p_after.png", "Priya confirmed, so the ₹2,500 now counts. She owes Ravi ₹3,200 in total.", 8),
    ("page", R + "addr_h_after.png", "Ravi's page nets everything per person: what he is owed, what he owes, and the net.", 9),
    ("page", R + "pair_after.png", "The pair page shows only what is between two people.", 7),
    ("page", R + "entry3_before.png", "A disputed entry keeps the reason on record and never touches anyone's balance.", 7),
    ("card", ("Tested", ["14 tests: amount parsing, who may call what, partial payments, claims, netting, every page."],
              open(R + "tests.txt").read().strip().splitlines()),
     "gno test: all green. Amounts are integer paise, so there is no rounding anywhere.", 9),
    ("card", ("Try it", ["onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1",
                         "Your page: add :addr/<your g1 address> to that path.",
                         "Code, README and tests are in the repo."]),
     "Hisaab. Small, honest bookkeeping for the people you lend to.", 8),
]

clips = []
for i, (kind, src, cap, dur) in enumerate(scenes):
    cimg, capimg, out = f"frames/c{i:02}.png", f"frames/cap{i:02}.png", f"frames/s{i:02}.mp4"
    caption(cap, capimg)
    if kind == "card":
        title, body, *rest = src
        card(title, body, cimg, rest[0] if rest else None)
        h = VIEW
    else:
        h = page(src, cimg)
    travel = max(0, h - VIEW)
    if travel:
        speed = travel / max(1.0, dur - 3.5)
        y = f"min({travel},max(0,(t-1.5)*{speed:.2f}))"
    else:
        y = "0"
    vf = (f"[0:v]crop={W}:{VIEW}:0:'{y}',pad={W}:{H}:0:0:white[v];"
          f"[v][1:v]overlay=0:{VIEW},fade=t=in:st=0:d=0.4,fade=t=out:st={dur-0.4}:d=0.4,format=yuv420p[o]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-t", str(dur), "-i", cimg,
                    "-loop", "1", "-framerate", "30", "-t", str(dur), "-i", capimg,
                    "-filter_complex", vf, "-map", "[o]", "-r", "30", "-c:v", "libx264", "-crf", "20", "-preset", "medium", out], check=True)
    clips.append(out)

with open("frames/list.txt", "w") as f:
    for c in clips:
        f.write(f"file '{os.path.basename(c)}'\n")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "frames/list.txt",
                "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                "-c:v", "copy", "-c:a", "aac", "-movflags", "+faststart", "hisaab-demo.mp4"], check=True)
print("done", sum(s[3] for s in scenes), "s")
