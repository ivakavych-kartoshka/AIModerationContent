"""Generate polished ICEIR 2026 Presentation Deck (10-min talk + 10-min Q&A) for SensitiveAI.
Every image is placed using its exact aspect ratio to guarantee ZERO overlap or clipping.
"""

from pathlib import Path
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

# Paths
BASE_DIR = Path(r"d:\Year4\FA26\Capstone_Project\AIModerationContent\papers\ICEIR2026")
FIG_DIR = BASE_DIR / "submission" / "figures"
LOGO_PATH = BASE_DIR / "images" / "school_logo.png"
OUT_PATH = BASE_DIR / "ICEIR2026_SensitiveAI_Presentation.pptx"

# Bright High-Contrast Academic Light Palette (Projector-Friendly)
NAVY = RGBColor(0x0F, 0x29, 0x4A)         # Deep crisp navy for headings
TABLE_HDR = RGBColor(0x02, 0x77, 0xBD)    # Bright vibrant ocean blue for table headers
DARK_TEXT = RGBColor(0x0F, 0x17, 0x2A)    # Crisp near-black body text
TEAL = RGBColor(0x02, 0x84, 0xC7)         # Bright azure/teal accent
TEAL_DARK = RGBColor(0x03, 0x69, 0xA1)
TEAL_LIGHT = RGBColor(0xED, 0xF7, 0xFD)   # Very light sky tint
HEADER_BG = RGBColor(0xEB, 0xF5, 0xFB)    # Bright airy ice-blue header
PILL_BG = RGBColor(0xD6, 0xEC, 0xFA)      # Soft sky pill background
MINT = RGBColor(0x0D, 0x94, 0x88)         # Vibrant fresh teal accent
CORAL = RGBColor(0xDC, 0x3E, 0x35)        # Bright coral red
CORAL_LIGHT = RGBColor(0xFF, 0xF1, 0xF0)  # Soft rose tint
AMBER = RGBColor(0xD9, 0x77, 0x06)        # Bright amber
AMBER_LIGHT = RGBColor(0xFF, 0xF9, 0xEB)
BG = RGBColor(0xFF, 0xFF, 0xFF)           # Pure bright white slide canvas
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CARD_SOFT = RGBColor(0xF8, 0xFB, 0xFE)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
MUTED = RGBColor(0x47, 0x55, 0x69)
ROW_ALT = RGBColor(0xF4, 0xF9, 0xFD)
ROW_HL = RGBColor(0xDD, 0xF0, 0xFC)

FONT = "Segoe UI"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_logo_badge(slide, left, top, width, height):
    """Place the FPT University logo inside a crisp rounded white badge."""
    if not LOGO_PATH.exists():
        return
    badge = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    badge.adjustments[0] = 0.14
    badge.fill.solid()
    badge.fill.fore_color.rgb = WHITE
    badge.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
    badge.line.width = Pt(1.0)
    pad_x, pad_y = 0.10, 0.07
    add_picture_fitted(slide, LOGO_PATH, left + pad_x, top + pad_y, width - 2 * pad_x, height - 2 * pad_y, frame=False)


def add_header(slide, title, subtitle="", slide_num=None, tag="ICEIR 2026"):
    # Bright ice-blue top header bar
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(1.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = HEADER_BG
    bar.line.fill.background()

    # Vibrant ocean-blue bottom accent line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(1.08), Inches(13.333), Inches(0.06))
    line.fill.solid()
    line.fill.fore_color.rgb = TEAL
    line.line.fill.background()

    # Title + subtitle in crisp dark navy/slate
    tb = slide.shapes.add_textbox(Inches(0.55), Inches(0.10), Inches(9.35), Inches(0.92))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = FONT
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = NAVY

    if subtitle:
        p2 = tf.add_paragraph()
        p2.text = subtitle
        p2.font.name = FONT
        p2.font.size = Pt(13.5)
        p2.font.color.rgb = MUTED
        p2.space_before = Pt(2)

    # Bright tag pill (left of logo)
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.95), Inches(0.32), Inches(1.30), Inches(0.42))
    pill.adjustments[0] = 0.35
    pill.fill.solid()
    pill.fill.fore_color.rgb = PILL_BG
    pill.line.color.rgb = TEAL
    pill.line.width = Pt(1.2)
    pp = pill.text_frame.paragraphs[0]
    pp.text = tag
    pp.alignment = PP_ALIGN.CENTER
    pp.font.name = FONT
    pp.font.size = Pt(11)
    pp.font.bold = True
    pp.font.color.rgb = TEAL_DARK

    # FPT University logo badge on top-right
    add_logo_badge(slide, 11.40, 0.16, 1.55, 0.76)

    # Clean footer at very bottom
    ft = slide.shapes.add_textbox(Inches(0.55), Inches(7.12), Inches(10.5), Inches(0.28))
    ft.text_frame.margin_left = ft.text_frame.margin_top = 0
    fp = ft.text_frame.paragraphs[0]
    fp.text = "SensitiveAI: Ablation Study of Optimization Recipes for Vietnamese HSD  |  Vy & Nga (FPT University)"
    fp.font.name = FONT
    fp.font.size = Pt(10.5)
    fp.font.color.rgb = MUTED

    if slide_num is not None:
        sn = slide.shapes.add_textbox(Inches(11.8), Inches(7.10), Inches(1.0), Inches(0.30))
        sn.text_frame.margin_top = 0
        sp = sn.text_frame.paragraphs[0]
        sp.text = f"{slide_num} / 12"
        sp.alignment = PP_ALIGN.RIGHT
        sp.font.name = FONT
        sp.font.size = Pt(11)
        sp.font.bold = True
        sp.font.color.rgb = NAVY


def add_card(
    slide, left, top, width, height,
    title=None, bullets=None, accent=TEAL, bg=WHITE,
    title_size=18, body_size=15.5, top_bar=False
):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    shape.adjustments[0] = 0.04
    shape.fill.solid()
    shape.fill.fore_color.rgb = bg
    shape.line.color.rgb = BORDER
    shape.line.width = Pt(1.0)

    if top_bar:
        acc = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(left + 0.08), Inches(top), Inches(width - 0.16), Inches(0.08)
        )
        acc.fill.solid()
        acc.fill.fore_color.rgb = accent
        acc.line.fill.background()
        tx_left, tx_top = left + 0.18, top + 0.16
        tx_w, tx_h = width - 0.36, height - 0.24
    else:
        acc = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.10), Inches(0.09), Inches(height - 0.20)
        )
        acc.fill.solid()
        acc.fill.fore_color.rgb = accent
        acc.line.fill.background()
        tx_left, tx_top = left + 0.24, top + 0.14
        tx_w, tx_h = width - 0.36, height - 0.24

    tb = slide.shapes.add_textbox(Inches(tx_left), Inches(tx_top), Inches(tx_w), Inches(tx_h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    first = True
    if title:
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = FONT
        p.font.size = Pt(title_size)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.space_after = Pt(6)
        first = False

    if bullets:
        for b in bullets:
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.text = f"▸  {b}"
            p.font.name = FONT
            p.font.size = Pt(body_size)
            p.font.color.rgb = DARK_TEXT
            p.space_after = Pt(6)


def add_kpi(slide, left, top, width, height, value, label, accent=TEAL):
    box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height)
    )
    box.adjustments[0] = 0.08
    box.fill.solid()
    box.fill.fore_color.rgb = WHITE
    box.line.color.rgb = BORDER
    box.line.width = Pt(1.0)

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(left + 0.12), Inches(top), Inches(width - 0.24), Inches(0.08)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = accent
    bar.line.fill.background()

    tb = slide.shapes.add_textbox(Inches(left + 0.10), Inches(top + 0.16), Inches(width - 0.20), Inches(height - 0.22))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = 0
    p1 = tf.paragraphs[0]
    p1.text = value
    p1.alignment = PP_ALIGN.CENTER
    p1.font.name = FONT
    p1.font.size = Pt(30)
    p1.font.bold = True
    p1.font.color.rgb = accent

    p2 = tf.add_paragraph()
    p2.text = label
    p2.alignment = PP_ALIGN.CENTER
    p2.font.name = FONT
    p2.font.size = Pt(13.5)
    p2.font.color.rgb = DARK_TEXT
    p2.space_before = Pt(2)


def add_picture_fitted(slide, img_path, left, top, max_w, max_h, frame=True):
    """Fit image strictly inside (left, top, max_w, max_h) preserving aspect ratio, centered."""
    im = Image.open(img_path)
    iw, ih = im.size
    aspect = iw / ih

    if max_w / max_h > aspect:
        h = max_h
        w = h * aspect
    else:
        w = max_w
        h = w / aspect

    x = left + (max_w - w) / 2.0
    y = top + (max_h - h) / 2.0

    if frame:
        pad = 0.08
        bg = slide.shapes.add_shape(
            MSO_SHAPE.ROUNDED_RECTANGLE,
            Inches(x - pad), Inches(y - pad), Inches(w + 2 * pad), Inches(h + 2 * pad)
        )
        bg.adjustments[0] = 0.03
        bg.fill.solid()
        bg.fill.fore_color.rgb = WHITE
        bg.line.color.rgb = BORDER
        bg.line.width = Pt(1.0)

    slide.shapes.add_picture(str(img_path), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    return x, y, w, h


def style_table(table, col_widths, headers, rows, highlight_rows=None, font_size=14):
    highlight_rows = set(highlight_rows or [])
    for idx, w in enumerate(col_widths):
        table.columns[idx].width = Inches(w)

    for c, h in enumerate(headers):
        cell = table.cell(0, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = TABLE_HDR
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.10)
        cell.margin_right = Inches(0.10)
        cell.margin_top = Inches(0.06)
        cell.margin_bottom = Inches(0.06)
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.alignment = PP_ALIGN.CENTER if c > 0 else PP_ALIGN.LEFT
        p.font.name = FONT
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE

    for r, row in enumerate(rows, start=1):
        bg = ROW_HL if (r - 1) in highlight_rows else (ROW_ALT if r % 2 == 0 else WHITE)
        for c, val in enumerate(row):
            cell = table.cell(r, c)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.10)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.05)
            cell.margin_bottom = Inches(0.05)
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.alignment = PP_ALIGN.CENTER if c > 0 else PP_ALIGN.LEFT
            p.font.name = FONT
            p.font.size = Pt(font_size)
            p.font.bold = (c == 0) or ((r - 1) in highlight_rows and c in (2, 3))
            p.font.color.rgb = DARK_TEXT


def add_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# =============================================================================
# SLIDE 1: TITLE SLIDE (BRIGHT LIGHT THEME)
# =============================================================================
s1 = prs.slides.add_slide(BLANK)
set_bg(s1, WHITE)

# Soft ice-blue header band + crisp azure accent stripes
top_band = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(2.25))
top_band.fill.solid()
top_band.fill.fore_color.rgb = HEADER_BG
top_band.line.fill.background()

deco1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.28), Inches(7.5))
deco1.fill.solid()
deco1.fill.fore_color.rgb = TEAL
deco1.line.fill.background()

deco_bot = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.28), Inches(7.32), Inches(13.053), Inches(0.18))
deco_bot.fill.solid()
deco_bot.fill.fore_color.rgb = MINT
deco_bot.line.fill.background()

badge = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.95), Inches(0.82), Inches(4.5), Inches(0.54))
badge.adjustments[0] = 0.25
badge.fill.solid()
badge.fill.fore_color.rgb = TEAL
badge.line.fill.background()
bp = badge.text_frame.paragraphs[0]
bp.text = "ICEIR 2026   •   Springer LNNS"
bp.alignment = PP_ALIGN.CENTER
bp.font.name = FONT
bp.font.size = Pt(16)
bp.font.bold = True
bp.font.color.rgb = WHITE

# FPT University logo badge on top-right of Title Slide
add_logo_badge(s1, 9.75, 0.56, 2.75, 1.12)

tb = s1.shapes.add_textbox(Inches(0.95), Inches(2.45), Inches(11.3), Inches(2.25))
tf = tb.text_frame
tf.word_wrap = True
p = tf.paragraphs[0]
p.text = "SensitiveAI: An Ablation Study of Optimization Recipes for Vietnamese Hate Speech Detection"
p.font.name = FONT
p.font.size = Pt(38)
p.font.bold = True
p.font.color.rgb = NAVY

# Thin divider
div = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.95), Inches(4.78), Inches(3.2), Inches(0.06))
div.fill.solid()
div.fill.fore_color.rgb = TEAL
div.line.fill.background()

tb2 = s1.shapes.add_textbox(Inches(0.95), Inches(5.05), Inches(11.0), Inches(1.8))
tf2 = tb2.text_frame
tf2.word_wrap = True
p1 = tf2.paragraphs[0]
p1.text = "Pham Kha Vy¹,   Cao Hong Nga¹*"
p1.font.name = FONT
p1.font.size = Pt(24)
p1.font.bold = True
p1.font.color.rgb = TEAL_DARK

p2 = tf2.add_paragraph()
p2.text = "¹ FPT University, Can Tho Campus, Vietnam   |   * Corresponding Author"
p2.font.name = FONT
p2.font.size = Pt(17)
p2.font.color.rgb = DARK_TEXT
p2.space_before = Pt(8)

p3 = tf2.add_paragraph()
p3.text = "ICEIR 2026 Conference Presentation  •  Q&A Session"
p3.font.name = FONT
p3.font.size = Pt(14)
p3.font.color.rgb = MUTED
p3.space_before = Pt(14)

add_notes(s1, """[Time: 0:00 - 0:30]
Good morning/afternoon everyone. My name is Pham Kha Vy from FPT University, Can Tho, Vietnam.
Today I am presenting our paper: "SensitiveAI: An Ablation Study of Optimization Recipes for Vietnamese Hate Speech Detection."
In the next 10 minutes, I will cover the motivation, our strictly controlled 6-recipe ablation protocol, multi-seed findings, and practical takeaways.""")


# =============================================================================
# SLIDE 2: MOTIVATION & RESEARCH QUESTION (1:00)
# =============================================================================
s2 = prs.slides.add_slide(BLANK)
set_bg(s2, BG)
add_header(s2, "Motivation & Research Question", "Why a strictly controlled ablation is needed for Vietnamese HSD", 2)

add_card(
    s2, 0.55, 1.38, 5.95, 2.85,
    title="1. The Real-World Challenge",
    bullets=[
        "Severe class imbalance on Vietnamese social media: 83.1% CLEAN, 10.3% HATE, only 6.6% OFFENSIVE.",
        "Noisy text: teencode, omitted diacritics, slang, and context-dependent insults.",
        "Multilingual transformers (mDeBERTa-v3) are the standard backbone."
    ],
    accent=TEAL,
    title_size=19,
    body_size=16,
)

add_card(
    s2, 6.83, 1.38, 5.95, 2.85,
    title="2. The Methodological Gap",
    bullets=[
        "Prior works bundle head, LR schedule, loss, class weights, and curriculum into a single score.",
        "Without a shared split and backbone, we cannot tell which decision truly helps.",
        "Single-seed gains often reflect random variance rather than real progress."
    ],
    accent=CORAL,
    title_size=19,
    body_size=16,
)

add_card(
    s2, 0.55, 4.48, 12.23, 2.35,
    title="Core Research Question & Contribution",
    bullets=[
        "RQ: Fixing the split, backbone (mDeBERTa-v3-base), tokenizer, and seeds (42–44), how much do complex optimization recipes improve over a clean baseline on UIT-ViHSD?",
        "Contribution: A 6-system controlled ablation (M1–M6) with 3-seed variance, 10,000× paired bootstrap, exact McNemar tests, and full SHA-256 reproducibility."
    ],
    accent=NAVY,
    bg=TEAL_LIGHT,
    title_size=19,
    body_size=16,
)

add_notes(s2, """[Time: 0:30 - 1:30]
Vietnamese hate speech detection faces severe class imbalance: 83% CLEAN and under 7% OFFENSIVE, plus noisy teencode and omitted diacritics.
Prior papers often change the head, loss, learning rates, and curriculum simultaneously, making it unclear which choice actually drives gains.
Our research question freezes the split, backbone, tokenizer, and three seeds (42–44) so we can isolate the real effect of six optimization recipes.""")


# =============================================================================
# SLIDE 3: DATASET & STRICT PROTOCOL (1:00)
# =============================================================================
s3 = prs.slides.add_slide(BLANK)
set_bg(s3, BG)
add_header(s3, "Dataset & Controlled Experimental Protocol", "UIT-ViHSD fixed split with SHA-256 verification and 3-seed evaluation", 3)

add_kpi(s3, 0.55, 1.35, 2.85, 1.25, "33,398", "Cleaned ViHSD Comments", NAVY)
add_kpi(s3, 3.68, 1.35, 2.85, 1.25, "83.05%", "CLEAN Majority (Test)", CORAL)
add_kpi(s3, 6.80, 1.35, 2.85, 1.25, "18 Runs", "6 Recipes × 3 Seeds (42–44)", TEAL)
add_kpi(s3, 9.93, 1.35, 2.85, 1.25, "10,000×", "Paired Bootstrap Resamples", AMBER)

t3 = s3.shapes.add_table(4, 6, Inches(0.55), Inches(2.85), Inches(7.45), Inches(2.45))
style_table(
    t3.table,
    [1.25, 1.15, 1.10, 1.05, 1.25, 1.65],
    ["Split", "Total", "HATE", "OFF.", "CLEAN", "SHA-256"],
    [
        ["Train", "24,046", "2,556", "1,605", "19,885", "f705ffe94d41"],
        ["Val", "2,672", "270", "212", "2,190", "6aa552aafb92"],
        ["Test", "6,680", "688 (10.3%)", "444 (6.6%)", "5,548 (83.1%)", "d8f9ae7ddd8c"],
    ],
    highlight_rows=[2],
    font_size=13.5,
)

add_card(
    s3, 8.25, 2.85, 4.53, 3.98,
    title="Shared Controlled Setup",
    bullets=[
        "Backbone: mDeBERTa-v3-base (FP32, max length 256).",
        "GPU: Single NVIDIA RTX 4060 Laptop (8 GB).",
        "Primary metric: Macro-F1 (constant CLEAN hits 83.05% acc.).",
        "Tests: Paired bootstrap (Macro-F1) + exact McNemar (Accuracy)."
    ],
    accent=TEAL,
    title_size=18,
    body_size=15,
)

add_card(
    s3, 0.55, 5.50, 7.45, 1.33,
    title="Guaranteed Split Integrity",
    bullets=[
        "Every run re-checks the SHA-256 manifest before training, preventing silent reshuffling or leakage across all 18 runs."
    ],
    accent=NAVY,
    bg=TEAL_LIGHT,
    title_size=16.5,
    body_size=14.5,
)

add_notes(s3, """[Time: 1:30 - 2:30]
We evaluate on UIT-ViHSD (33,398 cleaned comments). Test has 6,680 comments: 83.05% CLEAN, 10.3% HATE, and 6.65% OFFENSIVE.
Every run verifies the SHA-256 split hash before training, shares mDeBERTa-v3-base on a single RTX 4060 GPU, and is evaluated over seeds 42, 43, and 44 with paired bootstrap and McNemar significance tests.""")


# =============================================================================
# SLIDE 4: SIX OPTIMIZATION RECIPES (M1–M6) (1:15)
# =============================================================================
s4 = prs.slides.add_slide(BLANK)
set_bg(s4, BG)
add_header(s4, "The Six Optimization Recipes (M1–M6)", "Controlled progression from standard baseline to curriculum and focal probes", 4)

t4 = s4.shapes.add_table(7, 6, Inches(0.55), Inches(1.38), Inches(12.23), Inches(4.05))
style_table(
    t4.table,
    [1.10, 2.15, 1.45, 0.95, 1.75, 4.83],
    ["Model", "Role", "Head", "DLR", "Stages", "Loss & Schedule"],
    [
        ["M1", "Baseline", "Standard", "No", "1", "Cross-Entropy (CE) with class weights"],
        ["M2", "Custom Head", "Multi-view", "No", "1", "Mean + Max + Attention pooling, CE"],
        ["M3", "DLR 2-Stage", "Multi-view", "Yes", "2", "Enc 2e-5 / Head 5e-4; Stage 1 CE → Stage 2 Focal"],
        ["M4", "Curriculum", "Multi-view", "Yes", "3", "3-stage curriculum (easy → medium → hard, CE)"],
        ["M5", "Ext. Probe", "Multi-view", "Yes", "2 (long)", "Extended 2-stage schedule (CE stage 1)"],
        ["M6", "Focal Probe", "Standard", "No", "1", "Focal-only loss targeting minority HATE / OFF."],
    ],
    highlight_rows=[2, 3, 5],
    font_size=14,
)

add_card(
    s4, 0.55, 5.65, 12.23, 1.22,
    title="Ablation Logic",
    bullets=[
        "M1 → M2 isolates multi-view pooling;  M2 → M3 adds DLR + 2-stage training;  M3 → M4 tests 3-stage curriculum;  M5 & M6 probe training length and focal loss."
    ],
    accent=TEAL,
    bg=TEAL_LIGHT,
    title_size=17,
    body_size=15,
)

add_notes(s4, """[Time: 2:30 - 3:45]
Our ablation chain tests six recipes: M1 is a clean standard baseline; M2 adds a multi-view pooling head; M3 adds discriminative learning rates and two-stage training; M4 tests a three-stage curriculum; M5 probes longer two-stage training; and M6 isolates focal loss alone on the standard head.""")


# =============================================================================
# SLIDE 5: MAIN RESULTS — MULTI-SEED (1:15)
# =============================================================================
s5 = prs.slides.add_slide(BLANK)
set_bg(s5, BG)
add_header(s5, "Main Results: Multi-Seed Stability (Seeds 42–44)", "All six recipes converge inside a narrow 65.7%–66.5% Macro-F1 band", 5)

t5 = s5.shapes.add_table(7, 6, Inches(0.55), Inches(1.38), Inches(12.23), Inches(3.65))
style_table(
    t5.table,
    [2.35, 2.00, 2.15, 2.00, 1.90, 1.83],
    ["Model", "Accuracy (3-seed)", "Macro-F1 (3-seed)", "HATE F1 (3-seed)", "ROC-AUC", "Seed-42 M-F1"],
    [
        ["M1 (Baseline)", "87.41 ± 0.48%", "65.80 ± 0.97%", "60.75 ± 1.24%", "0.9064", "65.45%"],
        ["M2 (Custom Head)", "87.60 ± 0.12%", "66.08 ± 0.37%", "60.70 ± 1.18%", "0.9026", "65.75%"],
        ["M3 (DLR 2-Stage)", "87.17 ± 0.07%", "66.32 ± 0.16%", "59.94 ± 0.53%", "0.8921", "66.38% (best)"],
        ["M4 (Curriculum)", "87.32 ± 0.31%", "66.52 ± 0.58%", "60.92 ± 1.34%", "0.8576", "65.90%"],
        ["M5 (Ext. Probe)", "87.08 ± 0.65%", "65.74 ± 0.38%", "59.09 ± 0.59%", "0.8524", "65.36% (87.83% acc)"],
        ["M6 (Focal Probe)", "86.59 ± 0.31%", "66.11 ± 0.22%", "60.97 ± 0.13%", "0.8899", "66.04% (0.893 AUC)"],
    ],
    highlight_rows=[3, 5],
    font_size=13.5,
)

add_card(
    s5, 0.55, 5.25, 5.95, 1.62,
    title="Statistical Finding (Null Macro-F1 Spread)",
    bullets=[
        "Mean Macro-F1 spans only 65.74%–66.52% (SD < 1%).",
        "0 / 15 pairwise Macro-F1 differences are significant (paired bootstrap)."
    ],
    accent=CORAL,
    bg=CORAL_LIGHT,
    title_size=17,
    body_size=15,
)

add_card(
    s5, 6.83, 5.25, 5.95, 1.62,
    title="Best Recipe by Objective",
    bullets=[
        "Mean Macro-F1: M4 Curriculum (66.52%, peak 67.18% on seed 43).",
        "Best HATE F1 & stability: M6 Focal (60.97 ± 0.13%); M3 lowest M-F1 SD (0.16%)."
    ],
    accent=TEAL,
    bg=TEAL_LIGHT,
    title_size=17,
    body_size=15,
)

add_notes(s5, """[Time: 3:45 - 5:00]
Across seeds 42 to 44, all six recipes fall within a tight 65.74% to 66.52% Macro-F1 band, with no statistically significant pairwise Macro-F1 difference under paired bootstrap.
M4 Curriculum attains the highest mean Macro-F1 at 66.52% (peaking at 67.18% on seed 43), M3 has the lowest variance (0.16%), and M6 Focal gives the best mean HATE F1 at 60.97%.""")


# =============================================================================
# SLIDE 6: PER-CLASS F1 BREAKDOWN — FULL-WIDTH PLOT ON TOP + 3 CARDS BELOW (1:00)
# =============================================================================
s6 = prs.slides.add_slide(BLANK)
set_bg(s6, BG)
add_header(s6, "Per-Class F1 Breakdown Across M1–M6", "CLEAN is saturated (~94%), while OFFENSIVE (~45%) is the data bottleneck", 6)

# Aspect ratio 2.97 -> width 12.0, height 4.04 fits cleanly in top zone (1.30 to 5.15)
add_picture_fitted(s6, FIG_DIR / "f1_summary_all_models.png", left=0.60, top=1.28, max_w=12.13, max_h=3.80)

add_card(
    s6, 0.55, 5.28, 3.88, 1.62,
    title="CLEAN (~94% Saturated)",
    bullets=["Every recipe achieves 93.4%–94.2% CLEAN F1 — little headroom left."],
    accent=NAVY, top_bar=True, title_size=16.5, body_size=14.5,
)
add_card(
    s6, 4.72, 5.28, 3.88, 1.62,
    title="HATE (+Focal Boost)",
    bullets=["M6 Focal reaches 60.88% (seed 42) and 60.97% 3-seed mean HATE F1."],
    accent=TEAL, top_bar=True, title_size=16.5, body_size=14.5,
)
add_card(
    s6, 8.90, 5.28, 3.88, 1.62,
    title="OFFENSIVE (~45% Ceiling)",
    bullets=["Stuck at 43.5%–45.6% for ALL recipes → data & label bottleneck, not optimizer."],
    accent=CORAL, top_bar=True, title_size=16.5, body_size=14.5,
)

add_notes(s6, """[Time: 5:00 - 6:00]
Breaking F1 down by class explains why Macro-F1 plateaus: CLEAN is already saturated around 94%, HATE responds nicely to focal loss in M6 (nearly 61%), but OFFENSIVE stays stuck around 44–46% across every single recipe — showing that the labelled data, not the optimizer, is the binding constraint.""")


# =============================================================================
# SLIDE 7: CONFUSION MATRICES & ACCURACY TRAP — FULL-WIDTH PLOT ON TOP (1:00)
# =============================================================================
s7 = prs.slides.add_slide(BLANK)
set_bg(s7, BG)
add_header(s7, "The Imbalanced-Classification Trap", "Why the highest-accuracy model (M5) is the worst on Macro-F1", 7)

# Aspect ratio 2.92 -> fits cleanly in top zone (1.28 to 5.08)
add_picture_fitted(s7, FIG_DIR / "confusion_matrices.png", left=0.60, top=1.28, max_w=12.13, max_h=3.80)

add_card(
    s7, 0.55, 5.28, 5.95, 1.62,
    title="The Accuracy Trap (M5 vs M6)",
    bullets=[
        "M5 wins Accuracy (87.83%) yet loses Macro-F1 (65.36%) by favoring CLEAN.",
        "M6 trades CLEAN recall for highest HATE recall (McNemar p < 0.001 vs M1/M3)."
    ],
    accent=CORAL, bg=CORAL_LIGHT, title_size=16.5, body_size=14.5,
)

add_card(
    s7, 6.83, 5.28, 5.95, 1.62,
    title="Stage-1 Freeze & Class Confusion",
    bullets=[
        "Multi-stage models often froze Stage-1 on validation — extra stages added cost.",
        "OFFENSIVE confuses with both CLEAN (mild slang) and HATE (intense profanity)."
    ],
    accent=NAVY, bg=WHITE, title_size=16.5, body_size=14.5,
)

add_notes(s7, """[Time: 6:00 - 7:00]
The confusion matrices highlight the classic imbalanced-classification trap. M5 achieves the highest accuracy (87.83%) by predicting more CLEAN, ending with the lowest Macro-F1 (65.36%). Conversely, M6 has lower accuracy (McNemar p < 0.001) because it catches substantially more HATE comments.""")


# =============================================================================
# SLIDE 8: ROC & PR CURVES — EXACT HEIGHT FIT SO ZERO OVERLAP (0:50)
# =============================================================================
s8 = prs.slides.add_slide(BLANK)
set_bg(s8, BG)
add_header(s8, "Ranking Quality: ROC & Precision–Recall Curves", "Focal loss and simple recipes preserve queue ranking (AUC 0.89–0.91)", 8)

# Strictly fit both plots inside height 3.95" (1.28 to 5.23) -> ZERO overlap with bottom card!
add_picture_fitted(s8, FIG_DIR / "roc_curve_all_models.png", left=0.60, top=1.28, max_w=5.85, max_h=3.95)
add_picture_fitted(s8, FIG_DIR / "pr_curve_all_models.png", left=6.88, top=1.28, max_w=5.85, max_h=3.95)

add_card(
    s8, 0.55, 5.45, 12.23, 1.45,
    title="Why Probability Ranking Matters in Moderation Queues",
    bullets=[
        "Human moderators triage top-ranked toxic comments first. M6 (Focal, 0.8930 AUC) and M1/M2 (0.90+ 3-seed AUC) preserve clean ranking, whereas heavy multi-stage schedules (M5: 0.8096 AUC on seed 42) degrade probability ordering."
    ],
    accent=TEAL, bg=TEAL_LIGHT, title_size=17, body_size=15,
)

add_notes(s8, """[Time: 7:00 - 7:50]
In production moderation, ranking quality matters because human reviewers inspect highest-risk comments first. M6 Focal and simpler single-stage models preserve high Macro ROC-AUC (0.89–0.91), while extended multi-stage schedules like M5 degrade ranking down to 0.81.""")


# =============================================================================
# SLIDE 9: KEY TAKEAWAYS & GUIDELINES (1:15)
# =============================================================================
s9 = prs.slides.add_slide(BLANK)
set_bg(s9, BG)
add_header(s9, "Key Takeaways & Practical Guidelines", "Four actionable lessons for Vietnamese content moderation", 9)

add_card(
    s9, 0.55, 1.40, 5.95, 2.55,
    title="1. No Silver-Bullet Optimizer",
    bullets=[
        "Across 18 controlled runs, Macro-F1 varies by < 0.8 points.",
        "Always report multi-seed variance and bootstrap CIs before claiming gains."
    ],
    accent=NAVY, title_size=18.5, body_size=15.5,
)

add_card(
    s9, 6.83, 1.40, 5.95, 2.55,
    title="2. Avoid the Accuracy Trap",
    bullets=[
        "On 83%-CLEAN corpora, accuracy rewards ignoring toxic minorities.",
        "Evaluate with Macro-F1, HATE/OFFENSIVE F1, and PR/ROC-AUC."
    ],
    accent=CORAL, title_size=18.5, body_size=15.5,
)

add_card(
    s9, 0.55, 4.22, 5.95, 2.55,
    title="3. Match Recipe to Operational Goal",
    bullets=[
        "Balanced Macro-F1: M4 Curriculum (66.52%) or M3 DLR (SD 0.16%).",
        "Safety-first HATE recall & ranking: M6 Focal (60.97% HATE F1, 0.893 AUC)."
    ],
    accent=TEAL, title_size=18.5, body_size=15.5,
)

add_card(
    s9, 6.83, 4.22, 5.95, 2.55,
    title="4. Invest in Data, Not Just Optimizers",
    bullets=[
        "OFFENSIVE F1 (~45%) is unchanged across all recipes → data bottleneck.",
        "Next lever: span supervision, hard-negative mining, and lexicon hybrids."
    ],
    accent=AMBER, title_size=18.5, body_size=15.5,
)

add_notes(s9, """[Time: 7:50 - 9:05]
Four practical guidelines stand out: (1) there is no silver-bullet optimizer — always check multi-seed variance; (2) never select moderation models by accuracy alone; (3) match the recipe to the operational objective (M4/M3 for balanced Macro-F1, M6 Focal for HATE recall and ranking); and (4) invest in data-centric improvements to break the OFFENSIVE ceiling.""")


# =============================================================================
# SLIDE 10: CONCLUSION & THANK YOU (BRIGHT LIGHT THEME)
# =============================================================================
s10 = prs.slides.add_slide(BLANK)
set_bg(s10, WHITE)
add_header(s10, "Conclusion & Future Work", "Key takeaways and open-source artifacts for Vietnamese HSD", 10)

add_card(
    s10, 0.55, 1.42, 5.95, 3.65,
    title="Summary of Contributions",
    bullets=[
        "Strictly controlled, SHA-256-verified 6-recipe ablation on UIT-ViHSD with mDeBERTa-v3-base.",
        "Honest multi-seed & bootstrap analysis exposing the imbalanced accuracy trap.",
        "Full open-source reproducibility: code, configs, split hashes, and frozen predictions."
    ],
    accent=TEAL, bg=TEAL_LIGHT, title_size=18.5, body_size=15.5,
)

add_card(
    s10, 6.83, 1.42, 5.95, 3.65,
    title="Future Directions",
    bullets=[
        "Controlled cross-backbone benchmark (PhoBERT, ViSoBERT, XLM-R) on the exact same split.",
        "Data-centric enrichment: span supervision (ViHOS), targeted OFFENSIVE data, and rule hybrids.",
        "Controlled latency & throughput benchmarking for real-time moderation."
    ],
    accent=AMBER, bg=AMBER_LIGHT, title_size=18.5, body_size=15.5,
)

# Bright sky banner for Thank You + Q&A
banner = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.55), Inches(5.32), Inches(12.23), Inches(1.45))
banner.adjustments[0] = 0.08
banner.fill.solid()
banner.fill.fore_color.rgb = HEADER_BG
banner.line.color.rgb = TEAL
banner.line.width = Pt(1.5)

thanks = s10.shapes.add_textbox(Inches(0.75), Inches(5.46), Inches(11.83), Inches(1.20))
ttf = thanks.text_frame
ttf.word_wrap = True
tp1 = ttf.paragraphs[0]
tp1.text = "Thank You!   —   Questions & Answers"
tp1.alignment = PP_ALIGN.CENTER
tp1.font.name = FONT
tp1.font.size = Pt(28)
tp1.font.bold = True
tp1.font.color.rgb = NAVY

tp2 = ttf.add_paragraph()
tp2.text = "github.com/ivakavych-kartoshka/AIModerationContent   |   phamkhavycm2004@gmail.com"
tp2.alignment = PP_ALIGN.CENTER
tp2.font.name = FONT
tp2.font.size = Pt(15)
tp2.font.color.rgb = TEAL_DARK
tp2.space_before = Pt(8)

add_notes(s10, """[Time: 9:05 - 10:00]
In conclusion, SensitiveAI provides a strictly controlled benchmark for Vietnamese hate speech detection, showing that optimization recipes alone do not produce statistically significant Macro-F1 gains while accuracy can be misleading on 83%-CLEAN corpora. All code and artifacts are open-sourced on GitHub. Thank you, and I welcome your questions!""")


# =============================================================================
# SLIDE 11 (BACKUP Q&A): VALIDATION LOSS & ACCURACY CURVES
# =============================================================================
s11 = prs.slides.add_slide(BLANK)
set_bg(s11, BG)
add_header(s11, "Backup 1: Validation Loss & Accuracy Dynamics", "Training convergence across M1–M6 (for Q&A reference)", 11, tag="Q&A BACKUP")

# Aspect 3.24 -> max_w 12.13 gives height 3.74" (fits cleanly in 1.30 to 5.15)
add_picture_fitted(s11, FIG_DIR / "validation_loss_accuracy_all_models.png", left=0.60, top=1.32, max_w=12.13, max_h=3.80)

add_card(
    s11, 0.55, 5.35, 12.23, 1.50,
    title="Convergence Observations",
    bullets=[
        "Early stopping (patience 3 on validation Macro-F1) selects peak checkpoints before validation loss overfits.",
        "Stage 2 / Stage 3 in M3–M5 rarely surpassed Stage-1 validation Macro-F1 on seed 42, explaining the narrow final spread."
    ],
    accent=NAVY, bg=WHITE, title_size=17, body_size=15,
)

add_notes(s11, """[Backup Slide for Q&A]
Reference slide if asked about training convergence, overfitting, or early-stopping behavior.""")


# =============================================================================
# SLIDE 12 (BACKUP Q&A): ANTICIPATED QUESTIONS
# =============================================================================
s12 = prs.slides.add_slide(BLANK)
set_bg(s12, BG)
add_header(s12, "Backup 2: Key Statistical & Methodological Reference", "Quick answers for 10-minute Q&A discussion", 12, tag="Q&A BACKUP")

add_card(
    s12, 0.55, 1.40, 5.95, 2.55,
    title="Why mDeBERTa-v3-base (not PhoBERT)?",
    bullets=[
        "Isolates optimization recipes on one multilingual backbone suited for bilingual/code-mixed moderation (VI + EN).",
        "Cross-backbone comparison on the same SHA-256 split is planned next."
    ],
    accent=TEAL, title_size=17.5, body_size=14.5,
)

add_card(
    s12, 6.83, 1.40, 5.95, 2.55,
    title="Why did M3/M4 freeze Stage-1 on Seed 42?",
    bullets=[
        "Validation early stopping keeps the best Macro-F1 checkpoint; later stages did not beat Stage-1 on seed 42.",
        "Across 3 seeds, M4 Curriculum still led mean Macro-F1 (66.52 ± 0.58%)."
    ],
    accent=NAVY, title_size=17.5, body_size=14.5,
)

add_card(
    s12, 0.55, 4.22, 5.95, 2.55,
    title="Why is OFFENSIVE F1 stuck near 45%?",
    bullets=[
        "Smallest class (6.65% test = 444 comments) on a fuzzy boundary between casual slang (CLEAN) and slurs (HATE).",
        "Confirmed on duplicate-free test subset (removing 109 duplicates)."
    ],
    accent=CORAL, title_size=17.5, body_size=14.5,
)

add_card(
    s12, 6.83, 4.22, 5.95, 2.55,
    title="Statistical Significance Summary",
    bullets=[
        "Macro-F1 paired bootstrap (10,000×): 0 / 15 pairs significant.",
        "Accuracy exact McNemar: M6 significantly lower than M1 & M3 (p < 0.001, Holm-Bonferroni) due to higher HATE recall."
    ],
    accent=AMBER, title_size=17.5, body_size=14.5,
)

add_notes(s12, """[Backup Slide for Q&A]
Quick reference answers for the 4 most common Q&A questions.""")

try:
    prs.save(str(OUT_PATH))
    print(f"Saved polished presentation with logo to {OUT_PATH} ({len(prs.slides)} slides)")
except PermissionError:
    alt_out = BASE_DIR / "ICEIR2026_SensitiveAI_Presentation_FINAL.pptx"
    prs.save(str(alt_out))
    print(f"Main PPTX locked; saved polished presentation with logo to {alt_out} ({len(prs.slides)} slides)")
