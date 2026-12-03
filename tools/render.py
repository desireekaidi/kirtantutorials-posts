"""Render Kirtan Tutorials slides (1080x1350), reel frames (1080x1920) and reel videos.

A slide is a dict: {"bg": palette name, "label": str, "blocks": [...], "center": bool}
Blocks: ("deva", text) ("head", text) ("translit", text) ("body", text) ("rule",) ("table", [(left, right), ...]) ("gap", px)
"""
import os, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "fonts")

PALETTE = {
    "bordeaux": (123, 46, 42),
    "dark": (69, 25, 23),
    "darkest": (46, 11, 15),
    "cream": (253, 241, 207),
    "sand": (243, 226, 180),
}
DARK_BACKGROUNDS = {"bordeaux", "dark", "darkest"}
GOLD = (192, 155, 88)
CREAM = (253, 241, 207)
INK = (74, 36, 32)
WINE = (123, 46, 42)

def font(name, size, variation=None):
    files = {
        "sansita": "Sansita-Bold.ttf",
        "lora": "Lora[wght].ttf",
        "cormorant": "CormorantGaramond-Italic[wght].ttf",
        "jost": "Jost[wght].ttf",
        "deva": "TiroDevanagariHindi-Regular.ttf",
    }
    loaded = ImageFont.truetype(os.path.join(FONT_DIR, files[name]), size, layout_engine=ImageFont.Layout.RAQM)
    if variation:
        loaded.set_variation_by_name(variation)
    return loaded

W, H = 1080, 1350
FRAME_INSET = 94
LEFT, RIGHT = 158, 922
TEXT_WIDTH = RIGHT - LEFT
CONTENT_TOP = 400

# Vignette look (Dec 2026): centre slightly lighter, edges darker, like the "Our new website is live" post.
# 0 = flat colour (old look). "soft" is the approved subtle look, "strong" is close to the website post.
VIGNETTE = {
    "off": None,
    "soft": dict(dark_lift=0.10, dark_edge=0.30, light_lift=0.0, light_edge=0.065),
    "strong": dict(dark_lift=0.18, dark_edge=0.48, light_lift=0.0, light_edge=0.11),
    "mixed": "per background",
    "glow": "per background",
}
LOOK = "off"

def background(bg, w, h, look=None):
    """Background canvas: flat colour, or a soft radial vignette with a little grain (prevents banding in video)."""
    look = look or LOOK
    if look == "mixed":  # Desiree 3.12.: dark backgrounds strong, light backgrounds flat as before
        look = "strong" if bg in DARK_BACKGROUNDS else "off"
    if look == "glow":  # Desiree 3.12. abends: dark strong, light ones get a white glow in the centre (no grey edges)
        look = "strong" if bg in DARK_BACKGROUNDS else "whiteglow"
    if look == "whiteglow":
        return _white_glow(bg, w, h)
    cfg = VIGNETTE[look]
    base = np.array(PALETTE[bg], dtype=np.float32)
    if not cfg:
        return Image.new("RGB", (w, h), PALETTE[bg])
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w / 2, h * 0.44
    r = np.sqrt(((xx - cx) / (w * 0.62)) ** 2 + ((yy - cy) / (h * 0.62)) ** 2)
    t = np.clip(r, 0, 1.4) / 1.4
    t = t * t * (3 - 2 * t)  # smoothstep: calm centre, gentle falloff
    dark = bg in DARK_BACKGROUNDS
    lift, edge = (cfg["dark_lift"], cfg["dark_edge"]) if dark else (cfg["light_lift"], cfg["light_edge"])
    centre = base * (1 + lift) if dark else base
    if dark:  # warm the lighter centre a touch towards red, like the website post
        centre = centre + np.array([10, 0, 2], dtype=np.float32) * lift / 0.18
    edge_col = base * (1 - edge) if dark else base * np.array([1 - edge * 0.8, 1 - edge, 1 - edge * 1.25])
    img = centre[None, None, :] * (1 - t[..., None]) + edge_col[None, None, :] * t[..., None]
    rng = np.random.default_rng(7)
    img = img + rng.normal(0, 1.6, img.shape[:2])[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

def _white_glow(bg, w, h, glow=0.55):
    """Light backgrounds: centre washes towards white, edges keep the full cream/sand colour (never darker, so no grey)."""
    base = np.array(PALETTE[bg], dtype=np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / (w * 0.62)) ** 2 + ((yy - h * 0.44) / (h * 0.55)) ** 2)
    t = np.clip(r, 0, 1.25) / 1.25
    t = t * t * (3 - 2 * t)
    white = np.array([255, 252, 244], dtype=np.float32)
    centre = base + (white - base) * glow
    img = centre[None, None, :] * (1 - t[..., None]) + base[None, None, :] * t[..., None]
    img = img + np.random.default_rng(7).normal(0, 1.2, img.shape[:2])[..., None]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

def colors(bg):
    if bg in DARK_BACKGROUNDS:
        return dict(label=CREAM, head=CREAM, body=(240, 222, 196), deva=(214, 178, 110), translit=(214, 178, 110), table_left=(240, 222, 196), table_right=(240, 222, 196), rule=GOLD, footer=(220, 200, 170))
    return dict(label=(110, 62, 50), head=WINE, body=INK, deva=WINE, translit=(150, 96, 70), table_left=INK, table_right=INK, rule=GOLD, footer=(110, 62, 50))

def spaced(draw, xy, text, fnt, fill, spacing_em=0.22, anchor_right=False):
    x, y = xy
    widths = [draw.textlength(ch, font=fnt) + fnt.size * spacing_em for ch in text]
    total = sum(widths) - fnt.size * spacing_em
    if anchor_right:
        x = x - total
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w
    return total

def wrap(draw, text, fnt, width):
    lines = []
    for paragraph in text.split("\n"):
        words, line = paragraph.split(), ""
        for word in words:
            candidate = (line + " " + word).strip()
            if draw.textlength(candidate, font=fnt) <= width:
                line = candidate
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines

STYLES = {
    # name: (font, size, variation, line height)
    "deva": ("deva", 112, None, 140),
    "deva_small": ("deva", 68, None, 92),
    "head": ("sansita", 76, None, 86),
    "head_small": ("sansita", 66, None, 76),
    "translit": ("cormorant", 54, "Italic", 64),
    "body": ("lora", 43, "Regular", 69),
}

def table_right_lines(draw, left, right):
    """Wrap the right column of a table row. If the left word leaves too little room, put it on its own line below."""
    left_font, right_font = font("cormorant", 60, "Italic"), font("lora", 39, "Regular")
    room = TEXT_WIDTH - draw.textlength(left, font=left_font) - 40
    if room >= 300 or room >= draw.textlength(right, font=right_font):
        return wrap(draw, right, right_font, room), False
    return wrap(draw, right, right_font, TEXT_WIDTH), True

def render_slide(slide, page=None, pages=None, canvas=None):
    bg = slide["bg"]
    c = colors(bg)
    if bg == "bordeaux":
        c["deva"] = (247, 222, 184)
        c["translit"] = (232, 200, 160)
    image = canvas.copy() if canvas is not None else background(bg, W, H)
    draw = ImageDraw.Draw(image)
    draw.rectangle([FRAME_INSET, FRAME_INSET, W - FRAME_INSET - 1, H - FRAME_INSET - 1], outline=GOLD, width=3)
    spaced(draw, (LEFT, 160), slide["label"].upper(), font("jost", 32, "Medium"), c["label"], 0.25)
    footer_font = font("jost", 30, "Regular")
    spaced(draw, (LEFT, 1176), "kirtantutorials.com", footer_font, c["footer"], 0.06)
    if page:
        spaced(draw, (RIGHT, 1176), f"{page} / {pages}", footer_font, c["footer"], 0.06, anchor_right=True)
    center = slide.get("center", False)

    # measure layout first so centered slides can be vertically centered
    ops, y = [], 0
    for block in slide["blocks"]:
        kind = block[0]
        if kind == "gap":
            y += block[1]; continue
        if kind == "rule":
            y += 14; ops.append(("rule", y)); y += 34; continue
        if kind == "table":
            for left, right in block[1]:
                lines, below = table_right_lines(draw, left, right)
                ops.append(("row", y, left, lines, below))
                y += 96 + 44 * (len(lines) - 1) + (56 if below else 0)
            continue
        style = kind
        if kind == "deva" and len(block[1]) > 14:
            style = "deva_small"
        if kind == "head" and len(block[1]) > 60:
            style = "head_small"
        fname, size, variation, line_height = STYLES[style]
        fnt = font(fname, size, variation)
        color = c["deva" if kind == "deva" else kind]
        for line in wrap(draw, block[1], fnt, TEXT_WIDTH):
            ops.append(("text", y, line, fnt, color))
            y += line_height
        y += {"deva": 26, "head": 30, "translit": 24, "body": 22}[kind]
    top = slide.get("top", CONTENT_TOP) if not center else max(330, (H - y) // 2)
    row_left_font = font("cormorant", 60, "Italic")
    row_right_font = font("lora", 39, "Regular")
    for op in ops:
        if op[0] == "rule":
            draw.line([(LEFT, top + op[1]), (RIGHT, top + op[1])], fill=c["rule"], width=2)
        elif op[0] == "row":
            _, oy, left, right_lines, below = op
            draw.text((LEFT, top + oy), left, font=row_left_font, fill=c["table_left"])
            start = oy + (70 if below else 14)
            for k, rl in enumerate(right_lines):
                draw.text((RIGHT, top + start + k * 44), rl, font=row_right_font, fill=c["table_right"], anchor="ra")
        else:
            _, oy, line, fnt, color = op
            if center:
                if fnt.size == 76:
                    fnt = font("sansita", 66)
                draw.text((W // 2, top + oy), line, font=fnt, fill=color, anchor="ma")
            else:
                draw.text((LEFT, top + oy), line, font=fnt, fill=color)
    return image

def to_reel_frame(slide_image, bg):
    frame = Image.new("RGB", (1080, 1920), PALETTE[bg])
    frame.paste(slide_image, (0, 285))
    return frame

def reel_frame(slide, page=None, pages=None):
    """Full 1080x1920 frame. With a vignette the gradient spans the whole frame, not just the 4:5 slide."""
    if "frame" in slide:  # prebuilt full frame, e.g. the call-to-action slide (cta.py)
        return slide["frame"]
    if LOOK == "off":
        return to_reel_frame(render_slide(slide, page, pages), slide["bg"])
    full = background(slide["bg"], 1080, 1920)
    full.paste(render_slide(slide, page, pages, canvas=full.crop((0, 285, 1080, 285 + H))), (0, 285))
    return full

def slide_words(slide):
    words = 0
    for block in slide["blocks"]:
        if block[0] in ("head", "body", "translit"):
            words += len(block[1].split())
        elif block[0] == "table":
            words += sum(len(l.split()) + len(r.split()) for l, r in block[1])
    return words

def slide_seconds(slide, base=2.5, per_word=0.25, low=5.0, high=10.0):
    """Reading time per slide: longer text stays longer on screen (viewers found 4.6 s per slide too fast)."""
    if "seconds" in slide:
        return slide["seconds"]
    return round(min(high, max(low, base + per_word * slide_words(slide))), 2)

def build_reel(slides, out_mp4, out_cover, seconds_per_slide=None, fade=0.9):
    pages = len(slides)
    durations = [seconds_per_slide or slide_seconds(s) for s in slides]
    with tempfile.TemporaryDirectory() as tmp:
        frames = []
        for i, slide in enumerate(slides, 1):
            frame = reel_frame(slide, i, pages)
            path = os.path.join(tmp, f"f{i}.png"); frame.save(path); frames.append(path)
            if i == 1:
                frame.save(out_cover)
        inputs = []
        for p, d in zip(frames, durations):
            inputs += ["-loop", "1", "-t", str(d), "-i", p]
        chain, last, offset = [], "0:v", 0.0
        for i in range(1, len(frames)):
            offset += durations[i - 1] - fade
            label = f"x{i}"
            chain.append(f"[{last}][{i}:v]xfade=transition=fade:duration={fade}:offset={offset:.2f}[{label}]")
            last = label
        chain.append(f"[{last}]format=yuv420p,fps=30[out]")
        cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(chain), "-map", "[out]",
               "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-movflags", "+faststart", out_mp4]
        subprocess.run(cmd, check=True)
