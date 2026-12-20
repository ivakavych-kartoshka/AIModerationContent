"""Merge full Vietnamese script + full English script (with spoken numbers & phonetics)
and full bilingual 10-Q&A cheat sheet into ICEIR2026_SensitiveAI_Presentation.pptx Speaker Notes
and ICEIR2026_Presentation_Script_EN_VI.docx.
"""

import sys
from pathlib import Path
from pptx import Presentation

BASE_DIR = Path(r"d:\Year4\FA26\Capstone_Project\AIModerationContent\papers\ICEIR2026")
sys.path.insert(0, str(BASE_DIR))

import build_vi_script as vi_mod
import update_notes_and_script_docx as en_mod

PPTX_PATH = BASE_DIR / "ICEIR2026_SensitiveAI_Presentation.pptx"

qa_lines = [
    "\n\n==================================================",
    "=== BỘ 16 CÂU HỎI HỘI ĐỒNG (VI + EN) — CUỘN XUỐNG ===",
    "==================================================",
    "\n--- MẪU CÂU ỨNG XỬ (VI + EN) ---",
]
for (ctx_vi, phr_vi), (_, phr_en) in zip(vi_mod.POLITE_PHRASES_VI, en_mod.POLITE_PHRASES):
    qa_lines.append(f"• {ctx_vi}:")
    qa_lines.append(f'   [VI]: "{phr_vi}"')
    qa_lines.append(f'   [EN]: "{en_mod.annotate_pron(phr_en)}"')

qa_lines.append("\n--- 16 CÂU HỎI DỰ KIẾN (GỒM 6 CÂU HỎI TỪ ABSTRACT) ---")
for (q_vi, a_vi), (q_en, a_en, _) in zip(vi_mod.QA_ITEMS_VI, en_mod.QA_ITEMS):
    qa_lines.append(f"\n{q_vi}  |  {q_en}")
    qa_lines.append(f"  [VI]: {a_vi}")
    qa_lines.append(f"  [EN]: {en_mod.annotate_pron(a_en)}")

QA_COMBINED = "\n".join(qa_lines)

prs = Presentation(str(PPTX_PATH))
for idx, (vi_item, en_item) in enumerate(zip(vi_mod.SLIDE_SCRIPTS_VI, en_mod.SLIDE_SCRIPTS)):
    if idx < len(prs.slides):
        note_text = (
            f"[{vi_item['time']}]  Slide {vi_item['num']}: {vi_item['title']}\n\n"
            f"=== KỊCH BẢN TIẾNG VIỆT (ĐỌC CHÍNH) ===\n{vi_item['vi']}\n\n"
            f"=== ENGLISH SCRIPT (DỰ PHÒNG + PHIÊN ÂM SỐ & TỪ KHÓ) ===\n{en_mod.annotate_pron(en_item['en'])}"
        )
        if vi_item["num"] in (10, 12):
            note_text += QA_COMBINED
        prs.slides[idx].notes_slide.notes_text_frame.text = note_text

try:
    prs.save(str(PPTX_PATH))
    print(f"Updated {PPTX_PATH} with 15-min FULL Vietnamese + FULL English scripts and bilingual 10-Q&A!")
except PermissionError:
    alt = BASE_DIR / "ICEIR2026_SensitiveAI_Presentation_15min.pptx"
    prs.save(str(alt))
    print(f"Main PPTX is open/locked in PowerPoint; saved 15-min deck to {alt}")
