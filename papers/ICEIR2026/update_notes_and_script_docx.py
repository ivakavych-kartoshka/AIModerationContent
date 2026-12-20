"""Generate a rich 15-minute English script (with spoken numbers + inline phonetics)
and bilingual Word document (ICEIR2026_Presentation_Script_EN_VI.docx).
"""

import re
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = Path(r"d:\Year4\FA26\Capstone_Project\AIModerationContent\papers\ICEIR2026")
DOCX_PATH = BASE_DIR / "ICEIR2026_Presentation_Script_EN_VI.docx"

PRONUNCIATION_GUIDE = [
    ("mDeBERTa-v3-base", "em-de-BER-ta vee-three base"),
    ("UIT-ViHSD", "you-eye-tee vee-aitch-ess-dee"),
    ("Ablation study", "ab-LAY-shun STUH-dee"),
    ("SHA-256", "shah two-fifty-six"),
    ("Macro-F1", "MAK-roh eff-one"),
    ("McNemar test", "mik-NEE-mar test"),
    ("Holm–Bonferroni", "holm bon-fer-OH-nee"),
    ("Discriminative LR (DLR)", "dis-KRIM-in-uh-tiv learning rate"),
    ("2e-5 / 5e-4", "two times ten to the minus five / five times ten to the minus four"),
    ("± (plus/minus)", "plus or minus"),
    ("p < 0.001", "p less than zero point zero zero one"),
    ("ROC-AUC", "ar-oh-see ay-you-see"),
]

SLIDE_SCRIPTS = [
    {
        "num": 1,
        "title": "Title Slide",
        "time": "0:00 – 0:45 (45s)",
        "en": (
            "Good morning everyone, and thank you very much for attending this session. "
            "My name is Pham Kha Vy, and I am from FPT University, Can Tho Campus, Vietnam. "
            "Today, I am pleased to present our work entitled 'SensitiveAI: An Ablation Study of Optimization Recipes "
            "for Vietnamese Hate Speech Detection,' co-authored with Dr. Cao Hong Nga.\n\n"
            "In the next 15 (fifteen) minutes, I will walk through 4 (four) main parts: first, our motivation and research question; "
            "second, our strictly controlled protocol and the 6 (six) optimization recipes; third, our multi-seed results, "
            "error analysis, and the imbalanced-classification trap; and finally, practical guidelines for Vietnamese content moderation."
        ),
    },
    {
        "num": 2,
        "title": "Motivation & Research Question",
        "time": "0:45 – 2:10 (1m 25s)",
        "en": (
            "Let us start with why this study is needed. On Vietnamese social media platforms, offensive and hateful comments "
            "appear at massive scale, yet automated moderation remains hard for 2 (two) main reasons. "
            "First, real-world moderation data is severely imbalanced: in UIT-ViHSD, over 83% (eighty-three percent) of comments "
            "are CLEAN, 10.3% (ten point three percent) are HATE, and only 6.65% (six point six five percent) are OFFENSIVE. "
            "Second, user text is noisy, filled with teencode, abbreviations, omitted diacritics, and context-dependent insults.\n\n"
            "Today, fine-tuning multilingual transformers like mDeBERTa-v3 (em-de-BER-ta vee-three) is the standard approach. "
            "However, prior papers often bundle multiple independent changes—custom classification heads, learning-rate schedules, "
            "loss functions, class weights, and curricula—into a single headline score on 1 (one) random seed. "
            "Without a shared split and backbone, we cannot tell which decision truly helps and which one is just noise.\n\n"
            "Therefore, our research question is direct: if we strictly freeze the split, backbone, tokenizer, and random seeds "
            "42 to 44 (forty-two to forty-four), how much do complex optimization recipes actually improve over a clean baseline?"
        ),
    },
    {
        "num": 3,
        "title": "Dataset & Controlled Experimental Protocol",
        "time": "2:10 – 3:40 (1m 30s)",
        "en": (
            "To answer this rigorously, we evaluate on UIT-ViHSD, containing 33,398 (thirty-three thousand, three hundred and ninety-eight) "
            "cleaned Vietnamese comments across 3 (three) classes: HATE, OFFENSIVE, and CLEAN. "
            "We store 1 (one) fixed split: 24,046 (twenty-four thousand and forty-six) comments for training, "
            "2,672 (two thousand, six hundred and seventy-two) for validation, and 6,680 (six thousand, six hundred and eighty) for testing. "
            "Because predicting all CLEAN already gives 83.05% (eighty-three point zero five percent) accuracy, "
            "Macro-F1 (Macro eff-one) is our primary metric, always reported alongside per-class F1.\n\n"
            "To guarantee strict split integrity, every training run automatically verifies the SHA-256 (shah two-fifty-six) digest of the "
            "split manifest before starting, preventing any silent reshuffling or data leakage. "
            "All 6 (six) systems share the exact same encoder—microsoft/mdeberta-v3-base with 12 (twelve) transformer layers and hidden size "
            "768 (seven hundred and sixty-eight)—trained in FP32 (eff-pee thirty-two) with max length 256 (two hundred and fifty-six) on one "
            "NVIDIA RTX 4060 (forty-sixty) Laptop GPU with 8 GB (eight gigabytes) of memory.\n\n"
            "Crucially, we repeat all 6 (six) recipes across 3 (three) seeds—42, 43, and 44 (forty-two, forty-three, and forty-four)—"
            "for 18 (eighteen) full training runs, and test significance using 10,000-resample (ten-thousand-resample) paired bootstrap "
            "for Macro-F1 and exact McNemar (mik-NEE-mar) with Holm-Bonferroni correction for accuracy."
        ),
    },
    {
        "num": 4,
        "title": "The Six Optimization Recipes (M1–M6)",
        "time": "3:40 – 5:45 (2m 05s)",
        "en": (
            "This table outlines our 6 (six) optimization recipes, M1 through M6 (em-one through em-six). "
            "The first 4 (four) form a step-by-step ablation chain, while M5 and M6 serve as diagnostic probes.\n\n"
            "M1 (em-one) is our clean baseline: it uses the standard DeBERTa head on the first token only, 1-stage (one-stage) training "
            "at learning rate 3e-5 (three times ten to the minus five), unweighted cross-entropy, and argmax.\n\n"
            "M2 (em-two) isolates architecture by adding a custom multi-view pooling head. Because the first token alone is fragile "
            "when toxic trigger words appear later in noisy comments, M2 concatenates 3 (three) views—CLS token, masked mean, and masked max—"
            "into a 2,304-dimensional (two thousand three hundred and four-dimensional) vector followed by LayerNorm and a 512-unit (five hundred and twelve-unit) MLP.\n\n"
            "M3 (em-three), our full DLR 2-Stage recipe, adds 3 (three) ingredients: discriminative learning rates split into 4 (four) groups "
            "from 5e-6 (five times ten to the minus six) at embeddings up to 1e-4 (one times ten to the minus four) at the head; "
            "2-stage (two-stage) training moving from weighted cross-entropy to focal loss; and label-specific thresholds searched over a 101-point validation grid.\n\n"
            "M4 (em-four) tests a 3-stage (three-stage) concept curriculum: Stage 1 (one) separates OFFENSIVE vs rest, "
            "Stage 2 (two) separates HATE vs rest, and Stage 3 (three) returns to 3-class (three-class) training with weights 3 to 2 to 1.\n\n"
            "Finally, M5 (em-five) extends M3's Stage 1 for 15 (fifteen) more epochs to check if longer cross-entropy training helps, "
            "while M6 (em-six) applies focal loss and class weights directly on M1's standard head to isolate focal loss alone."
        ),
    },
    {
        "num": 5,
        "title": "Main Results: Multi-Seed Stability (Seeds 42–44)",
        "time": "5:45 – 7:45 (2m 00s)",
        "en": (
            "Now let us examine our 3-seed (three-seed) test results. Our main finding is intentionally honest and revealing: "
            "all 6 (six) optimization recipes converge inside a very narrow Macro-F1 band. Across 3 (three) seeds, mean Macro-F1 spans only "
            "65.74% (sixty-five point seven four percent) for M5 to 66.52% (sixty-six point five two percent) for M4, "
            "with standard deviations below 1% (one percent).\n\n"
            "Under 10,000-resample (ten-thousand-resample) paired bootstrap, 95% (ninety-five percent) confidence intervals are roughly "
            "±1.9% (plus or minus one point nine percent) wide. Even the largest seed-42 (seed forty-two) gap between M3 at "
            "66.38% (sixty-six point three eight percent) and M5 at 65.36% (sixty-five point three six percent)—a 1.02% difference—"
            "has a confidence interval crossing 0 (zero), with p = 0.11 (zero point one one). "
            "Thus, 0 out of 15 (zero out of fifteen) pairwise Macro-F1 differences are statistically significant.\n\n"
            "Interestingly, model rankings even flip across seeds: on seed 42, M3 leads at 66.38%, whereas M2's custom head adds only "
            "+0.30% (plus zero point three zero percent) over M1 (65.45% to 65.75%). Yet across all 3 (three) seeds, M4 Curriculum achieves the highest "
            "mean Macro-F1 at 66.52% ± 0.58% (peaking at 67.18% on seed 43), M3 is the most stable with 0.16% standard deviation, "
            "and M6 Focal achieves the best mean HATE F1 at 60.97% ± 0.13%."
        ),
    },
    {
        "num": 6,
        "title": "Per-Class F1 Breakdown Across M1–M6",
        "time": "7:45 – 9:30 (1m 45s)",
        "en": (
            "Why does Macro-F1 plateau across all 6 (six) recipes? The per-class breakdown gives a crystal-clear answer.\n\n"
            "Look at CLEAN on the right: every model is already saturated between 93.4% (ninety-three point four percent) "
            "and 94.2% (ninety-four point two percent) F1, leaving almost no headroom left. "
            "For HATE on the left, focal loss produces a clear gain, lifting M6 (em-six) to 60.88% (sixty point eight eight percent) on seed 42 "
            "and 60.97% (sixty point nine seven percent) across 3 (three) seeds.\n\n"
            "However, look at OFFENSIVE in the middle: across every single recipe—regardless of custom pooling, DLR, or 3-stage curriculum—"
            "OFFENSIVE F1 stays stuck between 43.5% (forty-three point five percent) and 45.6% (forty-five point six percent), "
            "with 38% to 46% (thirty-eight to forty-six percent) of OFFENSIVE comments misrouted.\n\n"
            "When we inspect surface cues on M3, Macro-F1 drops to 61% (sixty-one percent) on very long comments—where OFFENSIVE recall "
            "falls to 14% (fourteen percent)—and degrades on teencode and no-diacritic text. We also re-checked the test set after removing "
            "109 (one hundred and nine) duplicate rows, and the 45% ceiling stayed unchanged. This confirms the bottleneck is scarce, "
            "ambiguous OFFENSIVE data—only 444 (four hundred and forty-four) test samples—not the optimizer."
        ),
    },
    {
        "num": 7,
        "title": "The Imbalanced-Classification Trap",
        "time": "9:30 – 11:25 (1m 55s)",
        "en": (
            "These normalized confusion matrices illustrate our clearest practical warning: the imbalanced-classification trap.\n\n"
            "On seed 42 (forty-two), M5 (em-five)—which simply continued Stage-1 cross-entropy for 15 (fifteen) extra epochs—"
            "wins the highest overall accuracy at 87.83% (eighty-seven point eight three percent) and highest CLEAN F1 at 94.15%. "
            "Yet M5 has the lowest Macro-F1 at 65.36% (sixty-five point three six percent), the lowest OFFENSIVE recall at 38.1% "
            "(thirty-eight point one percent), and the lowest ROC-AUC at 0.8096. Longer cross-entropy training simply drifts toward the 83% CLEAN majority.\n\n"
            "Now look at the opposite extreme, M6 (em-six) Focal Probe on the right: M6 has the lowest accuracy at 86.33% "
            "(eighty-six point three three percent), statistically lower than M3 (p = 1.6 × 10^-4) and M1 (p = 2.7 × 10^-4) under exact McNemar "
            "surviving Holm-Bonferroni correction. Why? Because M6 trades a small drop in CLEAN recall—from 95% to 92.2%—"
            "for the highest HATE recall at 64.7% (sixty-four point seven percent, up from 53.8% in M1) and best probability calibration "
            "(ECE 0.068 vs 0.120 for M3).\n\n"
            "Also notice why multi-stage training did not dominate: on seed 42, validation early stopping froze M3 at the end of Stage 1 (epoch 15, val Macro-F1 70.89%) "
            "and froze M4 at Stage 1 epoch 1 (val 69.42%)—proving that the same focal ingredient works alone in M6 but fails after M3's Stage 1."
        ),
    },
    {
        "num": 8,
        "title": "Ranking Quality: ROC & Precision–Recall Curves",
        "time": "11:25 – 12:40 (1m 15s)",
        "en": (
            "In production moderation platforms, hard argmax labels are only half of the pipeline. "
            "Human moderators rely heavily on probability ranking to triage the highest-risk comments at the top of the review queue.\n\n"
            "Comparing Macro ROC (ar-oh-see) curves on the left and Precision–Recall curves on the right, M6 (em-six) Focal achieves the top seed-42 "
            "Macro ROC-AUC at 0.8930 (zero point eight nine three zero), while simpler 1-stage (one-stage) models M1 and M2 maintain "
            "above 0.90 (zero point nine zero) three-seed mean AUC—0.9064 (zero point nine zero six four) for M1 and 0.9026 for M2. "
            "M1 also leads Macro Average Precision on seed 42 at 0.6599 (zero point six five nine nine).\n\n"
            "In contrast, aggressive extended training in M5 degrades probability ranking sharply down to 0.8096 on seed 42 "
            "(and 0.8524 across 3 seeds). Consistent with Saito and Rehmsmeier's classic finding on imbalanced evaluation, "
            "simpler or focal-weighted recipes preserve ranking quality much more safely for human review queues."
        ),
    },
    {
        "num": 9,
        "title": "Key Takeaways & Practical Guidelines",
        "time": "12:40 – 14:00 (1m 20s)",
        "en": (
            "From our 18 (eighteen) controlled training runs and statistical diagnostics, we distill 4 (four) practical guidelines:\n\n"
            "First, there is no silver-bullet optimizer. A sub-one-point Macro-F1 difference sits inside our ±1.9% bootstrap margin and seed noise, "
            "so multi-seed variance and paired significance testing are mandatory before claiming breakthroughs.\n\n"
            "Second, never optimize for accuracy alone on an 83%-CLEAN (eighty-three percent clean) corpus. Accuracy rewards ignoring toxic minorities; "
            "always evaluate using Macro-F1, HATE and OFFENSIVE F1, calibration error (ECE), and ROC/PR-AUC.\n\n"
            "Third, match the optimization recipe to your operational priority. Choose M4 Curriculum (66.52%) or M3 DLR (0.16% SD) for balanced "
            "automated moderation with minimal variance; choose M6 Focal Probe when safety-first HATE recall (60.97% F1), calibration (ECE 0.068), "
            "and queue ranking matter most.\n\n"
            "Fourth, invest in data rather than heavier optimizers. Breaking the 45% (forty-five percent) OFFENSIVE ceiling requires data-centric "
            "solutions such as span-level supervision, hard-negative mining, and lexicon-hybrid pipelines."
        ),
    },
    {
        "num": 10,
        "title": "Conclusion & Future Work",
        "time": "14:00 – 15:00 (1m 00s)",
        "en": (
            "To conclude, SensitiveAI provides a strictly controlled, SHA-256-verified (shah two-fifty-six verified) ablation study of 6 (six) "
            "optimization recipes on UIT-ViHSD. By transparently reporting null Macro-F1 separations alongside statistically significant accuracy–recall "
            "trade-offs, we show that data constraints outweigh heavy optimization engineering on Vietnamese hate speech.\n\n"
            "For future work, we outline 3 (three) directions: first, expanding seed counts and running controlled cross-backbone benchmarks—"
            "including PhoBERT, ViSoBERT, and XLM-R—on this exact same SHA-256 split; second, enriching data via span-level supervision "
            "like ViHOS and targeted OFFENSIVE examples; and third, conducting a controlled head-vs-head latency study for real-time deployment.\n\n"
            "All code, 6 (six) configuration files, split hashes, and frozen predictions are open-source on our GitHub repository. "
            "Thank you very much for your attention, and I am happy to answer your questions!"
        ),
    },
    {
        "num": 11,
        "title": "Backup 1: Validation Loss & Accuracy Dynamics (Q&A)",
        "time": "Q&A Backup",
        "en": (
            "If asked about overfitting or training convergence: As shown in this validation curve, early stopping with patience 3 (three) "
            "on validation Macro-F1 selects peak checkpoints well before validation loss overfits. You can also see why Stage 2 (two) and "
            "Stage 3 (three) in M3 through M5 rarely surpassed Stage 1 (one) validation Macro-F1 on seed 42 (forty-two)."
        ),
    },
    {
        "num": 12,
        "title": "Backup 2: Key Statistical & Methodological Reference (Q&A)",
        "time": "Q&A Backup",
        "en": (
            "Quick Q&A reference slide covering: (1) Why mDeBERTa-v3-base instead of PhoBERT, (2) Why M3/M4 froze Stage-1 on seed 42, "
            "(3) Why OFFENSIVE F1 plateaus around 45% (forty-five percent), and (4) Exact Bootstrap (0 out of 15 pairs significant) & "
            "McNemar (p less than zero point zero zero one, surviving Holm-Bonferroni) results."
        ),
    },
]

QA_ITEMS = [
    (
        "Q1 (Backbone Choice): Why did you use mDeBERTa-v3-base instead of Vietnamese-specific models like PhoBERT, ViSoBERT, or ViHateT5?",
        "Thank you for that great question, Professor. Our primary goal in this study was to isolate the effect of optimization recipes—head, learning rates, loss, and curriculum—without confounding backbone differences. We chose mDeBERTa-v3-base because Vietnamese social media frequently contains English code-mixing and teencode, and a multilingual backbone directly supports our broader bilingual moderation pipeline. Conducting a controlled cross-backbone benchmark with PhoBERT, ViSoBERT, and XLM-R on this exact same SHA-256 (shah two-fifty-six) split is our immediate next step.",
        "Cảm ơn câu hỏi rất hay của Giáo sư. Mục tiêu chính của bài là cô lập riêng ảnh hưởng của các công thức tối ưu hóa mà không bị nhiễu do khác backbone. Nhóm chọn mDeBERTa-v3-base vì bình luận mạng xã hội Việt Nam hay pha trộn tiếng Anh/teencode và dễ mở rộng sang hệ thống song ngữ. So sánh có kiểm soát giữa PhoBERT, ViSoBERT, XLM-R trên đúng tập chia SHA-256 này là bước tiếp theo của nhóm."
    ),
    (
        "Q2 (Novelty / Null Result): If none of the Macro-F1 differences are statistically significant, what is the main scientific contribution of your paper?",
        "That is a very important question. In applied NLP, many papers report 1 to 2 (one to two) percentage-point gains from complex heads or multi-stage curricula, often using a single random seed or different splits. Our contribution is showing, under strict SHA-256 (shah two-fifty-six) control across 18 (eighteen) runs, that those gains fall within seed and bootstrap variance. We also provide two concrete positive findings: we prove the accuracy trap statistically (M5 vs M6, McNemar p less than zero point zero zero one) and show that OFFENSIVE F1 (~45%, forty-five percent) is a data bottleneck rather than an optimizer bottleneck.",
        "Đây là câu hỏi rất quan trọng. Nhiều bài NLP ứng dụng báo cáo tăng 1–2 điểm nhờ kiến trúc phức tạp nhưng chỉ chạy 1 seed hoặc khác tập chia. Đóng góp của nhóm là chứng minh dưới kiểm soát SHA-256 trên 18 lần chạy rằng mức tăng đó nằm trong nhiễu ngẫu nhiên; đồng thời chứng minh bằng kiểm định thống kê cái bẫy Accuracy (M5 vs M6, p < 0,001) và chỉ ra nút thắt thực sự nằm ở dữ liệu lớp OFFENSIVE (~45%)."
    ),
    (
        "Q3 (Seed Count): You only ran 3 seeds (42, 43, 44). Is 3 seeds statistically sufficient to draw conclusions about training stability?",
        "Thank you for pointing this out. Three seeds—totaling 18 (eighteen) full fine-tuning runs on a single consumer RTX 4060 (forty-sixty) GPU—already revealed that seed-to-seed standard deviation is below 1% (one percent), specifically 0.16% to 0.97% (zero point one six to zero point nine seven percent), and that the top-ranked recipe changes between seed 42 (M3) and seed 43 (M4). We explicitly acknowledge in Limitations that expanding to 5 or 10 (five or ten) seeds is needed to quantify training variance even more tightly.",
        "Cảm ơn Giáo sư đã lưu ý. Với 3 seed (18 lần chạy đầy đủ trên 1 GPU RTX 4060), thực nghiệm đã đủ cho thấy độ lệch chuẩn dưới 1% (0,16%–0,97%) và thứ hạng mô hình tốt nhất bị đảo giữa seed 42 (M3) và seed 43 (M4). Nhóm cũng đã ghi rõ trong phần Limitations rằng mở rộng lên 5–10 seed sẽ giúp ước lượng phương sai chặt chẽ hơn nữa."
    ),
    (
        "Q4 (Curriculum Learning): Why did M3 and M4 freeze Stage-1 checkpoints on seed 42? Does that mean curriculum learning does not work?",
        "Great observation. On seed 42 (forty-two), validation early stopping with patience 3 (three) selected Stage-1 (stage-one) checkpoints because later stages slightly lowered validation Macro-F1 even when training loss decreased. However, across all 3 (three) seeds, M4 (em-four) Curriculum still achieved the highest mean Macro-F1 at 66.52% (sixty-six point five two percent), peaking at 67.18% (sixty-seven point one eight percent) on seed 43 (forty-three). So curriculum learning is not harmful—it simply does not produce a guaranteed, statistically significant win over simpler recipes on every seed.",
        "Nhận xét rất tinh tế. Trên seed 42, early stopping (patience 3) giữ lại checkpoint Stage 1 vì các giai đoạn sau giảm nhẹ val Macro-F1. Tuy nhiên tính trung bình cả 3 seed, M4 Curriculum vẫn dẫn đầu Macro-F1 (66,52%, đỉnh 67,18% ở seed 43). Như vậy curriculum không tệ, nhưng nó không đảm bảo thắng chắc chắn ở mọi seed so với công thức đơn giản hơn."
    ),
    (
        "Q5 (OFFENSIVE Ceiling): Why is OFFENSIVE F1 stuck around 45% across all six models? How would you improve it?",
        "There are two root causes. First, OFFENSIVE is the smallest minority class—only 6.65% (six point six five percent) of the test set, or 444 (four hundred and forty-four) comments. Second, in Vietnamese social media, OFFENSIVE sits on a very subjective boundary between casual profanity labeled CLEAN and targeted attacks labeled HATE. To break this 45% (forty-five percent) ceiling, we believe data-centric approaches are required: targeted OFFENSIVE data augmentation, span-level supervision such as ViHOS (vee-hoss), and hard-negative mining.",
        "Có hai nguyên nhân gốc: thứ nhất, OFFENSIVE là lớp nhỏ nhất (chỉ 6,65% tập test = 444 bình luận); thứ hai, ranh giới giữa chửi thề xã giao (CLEAN), xúc phạm (OFFENSIVE) và công kích thù ghét (HATE) rất chủ quan. Để phá trần 45%, cần hướng data-centric: bổ sung dữ liệu OFFENSIVE mục tiêu, học giám sát theo span (như ViHOS) và khai thác hard-negative."
    ),
    (
        "Q6 (Accuracy Trap): Why did M5 get the highest accuracy (87.83%) while having the lowest Macro-F1 (65.36%)?",
        "Because 83.05% (eighty-three point zero five percent) of the ViHSD test set is CLEAN. When M5 (em-five) trained longer in Stage 1 (stage one), it became slightly more conservative and predicted more borderline comments as CLEAN. That boosted CLEAN precision and overall accuracy to 87.83% (eighty-seven point eight three percent), but hurt minority recall on HATE and OFFENSIVE, pulling Macro-F1 down to 65.36% (sixty-five point three six percent). That is why accuracy is unsafe as a model-selection metric on imbalanced moderation datasets.",
        "Vì 83,05% tập test ViHSD là CLEAN. Khi M5 huấn luyện dài hơn ở Stage 1, nó trở nên bảo thủ hơn và đoán nhiều mẫu ranh giới thành CLEAN, đẩy Accuracy lên 87,83% nhưng làm giảm recall của HATE/OFFENSIVE khiến Macro-F1 tụt xuống 65,36%. Vì thế không được dùng Accuracy để chọn mô hình trên dữ liệu mất cân bằng."
    ),
    (
        "Q7 (Duplicates in ViHSD): We know ViHSD has duplicate comments in the test set. Did those duplicates bias your evaluation?",
        "Thank you for asking—we specifically checked this in our paper! The 6,680 (six thousand, six hundred and eighty) test comments contain 109 (one hundred and nine) duplicate rows, leaving 6,571 (six thousand, five hundred and seventy-one) unique texts. We kept the official frozen split for comparability, and also re-evaluated all 6 (six) models on the duplicate-free subset: every ranking and conclusion—including the ~45% (forty-five percent) OFFENSIVE ceiling and the narrow Macro-F1 spread—remained completely unchanged.",
        "Cảm ơn câu hỏi của Giáo sư—nhóm đã kiểm tra kỹ vấn đề này! Tập test 6.680 mẫu có 109 dòng trùng lặp (còn 6.571 văn bản duy nhất). Nhóm giữ nguyên split gốc để dễ so sánh, đồng thời đánh giá lại cả 6 mô hình trên tập đã lọc trùng: toàn bộ thứ hạng và kết luận (kể cả trần 45% của OFFENSIVE) hoàn toàn không thay đổi."
    ),
    (
        "Q8 (Teencode & Obfuscation): How do these transformer models handle Vietnamese teencode, omitted diacritics, or adversarial character substitutions?",
        "Multilingual SentencePiece tokenization in mDeBERTa-v3 handles common slang reasonably well, but pure neural models remain vulnerable to rare teencode, inserted separators, and creative spelling bypasses without retraining. In our broader SensitiveAI system, we address this by pairing the fine-tuned transformer with an editable lexicon-based rule engine that applies 4 (four) anti-obfuscation views—accentless, leet, repeat-collapsed, and separator-stripped—providing both obfuscation coverage and span-level audit evidence.",
        "Tokenizer SentencePiece của mDeBERTa-v3 xử lý khá tốt từ lóng phổ biến, nhưng mô hình nơ-ron thuần vẫn dễ bị qua mặt bởi teencode mới, chèn ký tự ngăn cách hoặc viết tắt. Trong hệ thống SensitiveAI đầy đủ, nhóm kết hợp transformer này với bộ luật từ điển có thể chỉnh sửa hỗ trợ 4 góc nhìn chống lách luật để vừa bắt teencode vừa truy xuất bằng chứng."
    ),
    (
        "Q9 (Efficiency & Deployment): Does the custom multi-view pooling head add significant latency? Can it run in real time?",
        "In this paper, we focused on controlled classification and ranking quality on a single RTX 4060 (forty-sixty) Laptop GPU and noted in Limitations that a controlled head-vs-head latency study is planned for future work. In practice, the extra pooling layer is lightweight compared to the 12-layer (twelve-layer) transformer encoder, and in our follow-up batched GPU inference, mDeBERTa-v3-base sustains roughly 4 to 5 (four to five) milliseconds per comment—comfortably within real-time moderation budgets.",
        "Trong bài báo này nhóm tập trung vào chất lượng phân loại/xếp hạng trên 1 GPU RTX 4060 và đã ghi rõ trong Limitations sẽ đo độ trễ chi tiết giữa các head ở bước sau. Trên thực tế, lớp pooling nhẹ hơn rất nhiều so với 12 tầng transformer encoder, và khi chạy batch trên GPU thực tế mDeBERTa-v3-base chỉ mất khoảng 4–5 ms mỗi bình luận, đáp ứng tốt thời gian thực."
    ),
    (
        "Q10 (Practical Recommendation): If a Vietnamese social media company asked you which single model from M1–M6 to deploy tomorrow, which one would you pick?",
        "It depends on their moderation workflow. If they run fully automated filtering and want the best overall balance with minimal variance, I would recommend M3 (em-three) DLR 2-Stage (66.32% ± 0.16% — sixty-six point three two percent, plus or minus zero point one six percent) or M4 (em-four) Curriculum (66.52% — sixty-six point five two percent). However, if they operate a human-in-the-loop review queue where missing HATE speech is costly and ranking high-risk posts at the top matters most, I would deploy M6 (em-six) Focal Probe, because it achieves the highest HATE F1 at 60.97% (sixty point nine seven percent), best calibration (ECE 0.068), and top ROC-AUC at 0.8930 (zero point eight nine three zero) with a simple standard head.",
        "Tùy quy trình kiểm duyệt của doanh nghiệp: nếu lọc tự động cần cân bằng tổng thể và ổn định cao thì chọn M3 (66,32% ± 0,16%) hoặc M4 (66,52%). Nếu vận hành hàng đợi kiểm duyệt có người rà soát, ưu tiên không bỏ sót HATE, hiệu chuẩn tốt nhất (ECE 0,068) và xếp hạng rủi ro tốt nhất thì chọn M6 Focal Probe (HATE F1 cao nhất 60,97%, ROC-AUC 0,8930, kiến trúc đơn giản dễ triển khai)."
    ),
    (
        "Q11 (Abstract — Comparison vs SOTA on ViHSD): How do your Macro-F1 results (0.6638–0.6718) compare against published baselines on UIT-ViHSD such as PhoBERT, PhoBERT-CNN, or ViSoBERT?",
        "Thank you for asking. In our external comparison table, published ViHSD baselines report 62.69% (sixty-two point six nine percent) for the original dataset baseline, 63.68% (sixty-three point six eight percent) for XLM-R, 64.20% (sixty-four point two zero percent) for mBERT, 66.07% (sixty-six point zero seven percent) for PhoBERT, and 66.43% (sixty-six point four three percent) for viBERT4news. Our recipes—reaching 66.38% on seed 42 (M3) and 66.52% three-seed mean (M4, peaking at 67.18%)—outperform prior multilingual baselines and match monolingual PhoBERT using one multilingual backbone, while sitting slightly below Vietnamese-specific ViSoBERT at 68.77% and augmented PhoBERT-CNN at 67.46%. Note that external studies differ in split handling and preprocessing.",
        "Trong bảng đối chiếu ngoài của bài báo, các mô hình công bố trên ViHSD đạt 62,69% (baseline gốc), 63,68% (XLM-R), 64,20% (mBERT), 66,07% (PhoBERT) và 66,43% (viBERT4news). Kết quả của nhóm (M3 đạt 66,38% trên seed 42; M4 đạt trung bình 66,52% và đỉnh 67,18%) vượt các mô hình đa ngôn ngữ trước và ngang bằng PhoBERT chỉ với 1 encoder đa ngôn ngữ, chỉ thấp hơn nhẹ so với ViSoBERT (68,77%) và PhoBERT-CNN có tăng cường dữ liệu (67,46%)."
    ),
    (
        "Q12 (Abstract — Recipes vs Full Factorial Ablation): In the Abstract you criticize prior papers for bundling design decisions, yet M1–M6 also bundle choices together. Why not test every factor one by one (2^5 combinations)?",
        "That is a very fair point. A full factorial grid over 5 (five) design factors across 3 (three) seeds would require 32 times 3 equals 96 (ninety-six) full training runs, exceeding a single consumer GPU budget. Instead, we designed a targeted chain plus single-component probes: M1 to M2 isolates ONLY the custom multi-view head (+0.30%); M2 to M3 tests the combined DLR plus 2-stage plus threshold recipe; M3 to M4 swaps in the 3-stage curriculum; and M5 and M6 isolate single levers—Stage-1 duration in M5 and focal loss alone on the standard head in M6.",
        "Một phép thử toàn phần trên 5 yếu tố qua 3 seed sẽ cần tới 32 × 3 = 96 lần chạy, vượt quá khả năng 1 GPU đơn lẻ. Vì vậy nhóm thiết kế chuỗi có chủ đích kèm đầu dò đơn lẻ: M1 → M2 tách riêng đúng custom head; M5 cô lập thời lượng Stage 1; và M6 cô lập riêng Focal loss ngay trên head chuẩn của M1."
    ),
    (
        "Q13 (Abstract — How the 3-Stage Curriculum Works): The Abstract states a 'three-stage curriculum' achieved 0.6652 ± 0.0058. How did you split ViHSD into 3 difficulty stages without manual difficulty labels?",
        "Thank you for highlighting this. In M4 (em-four), we do not sort individual comments by difficulty; instead we use a 3-stage concept curriculum over the full dataset in every stage. Stage 1 (one) trains a binary objective of OFFENSIVE versus everything else; Stage 2 (two) switches to HATE versus everything else; and Stage 3 (three) returns to the full 3-class (three-class) objective with class weights 3, 2, 1 for HATE, OFFENSIVE, and CLEAN. We keep the same 3-way head throughout and simply reinterpret the 3 logits as binary objectives in Stages 1 and 2.",
        "Ở M4 nhóm không chia độ khó từng câu mà dùng Concept Curriculum 3 giai đoạn trên toàn bộ tập dữ liệu mỗi giai đoạn: Stage 1 tách nhị phân OFFENSIVE vs phần còn lại; Stage 2 tách HATE vs phần còn lại; Stage 3 mới phân loại 3 lớp với trọng số 3:2:1. Head 3 đầu ra được giữ nguyên xuyên suốt."
    ),
    (
        "Q14 (Abstract — Seed 42 vs Seed 43 Ranking Flip): Why did M3 win seed 42 (0.6638), whereas M4 Curriculum peaked on seed 43 (0.6718) and led the 3-seed mean?",
        "This ranking flip directly reinforces our main thesis. Because all 6 (six) recipes sit within a 0.5 to 0.8 percentage-point spread—smaller than the ±1.9% bootstrap margin—random seed initialization easily shifts which recipe ranks first in a single run. That is exactly why relying on a single seed like seed 42 (forty-two) can be misleading, and why we argue recipe selection should rely on multi-seed stability and secondary criteria like HATE recall and calibration.",
        "Chính sự đảo thứ hạng giữa seed 42 (M3 thắng 66,38%) và seed 43 (M4 đạt đỉnh 67,18%) chứng minh luận điểm chính của bài: vì biên độ giữa các công thức nhỏ hơn sai số bootstrap (±1,9%), kết quả xếp hạng từ 1 seed rất dễ đảo chiều theo khởi tạo ngẫu nhiên."
    ),
    (
        "Q15 (Abstract — Bootstrap vs 3 Seeds): Did you run the paired bootstrap test over the 3 training seeds, or over the 6,680 test comments?",
        "They measure two complementary sources of uncertainty. We ran the 10,000-resample (ten-thousand-resample) paired bootstrap over the 6,680 (six thousand, six hundred and eighty) test comments on seed 42 to measure test-set sampling noise, yielding ~±1.9% confidence intervals and 0 out of 15 significant pairs. Separately, repeating all models across seeds 42, 43, and 44 measures training-seed variance, which stayed under 1% (0.16% to 0.97%). Both analyses lead to the same conclusion.",
        "Hai phép đo kiểm tra 2 nguồn nhiễu khác nhau: Paired Bootstrap 10.000 lần chạy trên 6.680 mẫu test (seed 42) để đo sai số lấy mẫu (±1,9%, 0/15 cặp có ý nghĩa); còn chạy 3 seed 42–44 để đo phương sai huấn luyện (độ lệch chuẩn 0,16%–0,97%). Cả hai đều dẫn đến cùng kết luận."
    ),
    (
        "Q16 (Abstract Keywords — 'Sensitive Speech Detection'): Why include 'sensitive speech detection' alongside 'hate speech detection' in the keywords? How do they differ here?",
        "In practical Vietnamese content moderation, platforms do not only filter severe targeted hate speech (HATE against protected groups); they also moderate broader sensitive and mildly offensive expressions (OFFENSIVE profanity or personal insults). Including 'sensitive speech detection' alongside 'hate speech detection' reflects the full 3-class scope of UIT-ViHSD (CLEAN / OFFENSIVE / HATE) and aligns directly with the name of our SensitiveAI system.",
        "Trong kiểm duyệt thực tế tại Việt Nam, hệ thống không chỉ chặn phát ngôn thù ghét nghiêm trọng (HATE) mà còn phải nhận diện nội dung nhạy cảm/xúc phạm nhẹ (OFFENSIVE). Việc thêm 'sensitive speech detection' phản ánh đúng phạm vi 3 nhãn CLEAN / OFFENSIVE / HATE và gắn liền với tên hệ thống SensitiveAI."
    ),
]

POLITE_PHRASES = [
    ("Khi cần 2–3 giây suy nghĩ", "Thank you for that insightful question, Professor. Let me address this from our experimental results..."),
    ("Khi nghe chưa rõ câu hỏi", "Excuse me, Professor, could you please repeat the last part of your question so I can answer it accurately?"),
    ("Khi GS góp ý mở rộng hay (không có trong bài)", "That is a very valuable suggestion. We did not test that in the current scope, and we will definitely include it in our future work."),
    ("Khi kết thúc phần trả lời", "I hope that answers your question. Thank you, Professor!"),
]

HARD_WORD_PRON = {
    "Ablation": "áp-LÂY-shừn", "ablation": "áp-LÂY-shừn",
    "Optimization": "óp-ti-mai-ZÂY-shừn", "optimization": "óp-ti-mai-ZÂY-shừn",
    "optimizer": "ÓP-ti-mai-zơ", "optimizers": "ÓP-ti-mai-zơz",
    "Recipes": "RÉ-si-piz", "recipes": "RÉ-si-piz", "recipe": "RÉ-si-pi",
    "co-authored": "kô-O-thợt", "motivation": "mô-ti-VÂY-shừn", "protocol": "PRÔ-tờ-kôn",
    "takeaways": "TÂY-kơ-uâyz", "imbalanced": "im-BA-lầnst", "severely": "si-VIA-li",
    "omitted": "ô-MI-tịt", "diacritics": "đai-ờ-KRI-tiks", "abbreviations": "ơ-bri-vi-ÂY-shừnz",
    "curricula": "kơ-RI-kiu-lờ", "curriculum": "kơ-RI-kiu-lừm", "Curriculum": "kơ-RI-kiu-lừm",
    "evaluate": "i-VA-liu-ây", "validation": "va-li-ĐÂY-shừn", "accuracy": "A-kiu-rơ-si",
    "primary": "PRAI-mơ-ri", "metric": "MÉ-trik", "leakage": "LI-kịt-j", "bootstrap": "BÚT-stráp",
    "discriminative": "đis-KRI-mi-nây-tiv", "embeddings": "em-BÉ-đingz", "concatenates": "kơn-KA-tơ-nâyts",
    "attention": "ờ-TEN-shừn", "isolates": "AI-sơ-lâyts", "isolate": "AI-sơ-lâyt",
    "focal": "FÔ-kồl", "Focal": "FÔ-kồl", "statistically": "stơ-TIS-ti-kơ-li", "significant": "sig-NI-fi-kừnt",
    "deviation": "đi-vi-ÂY-shừn", "deviations": "đi-vi-ÂY-shừnz", "objective": "ớp-JÉK-tiv",
    "plateau": "pla-TÔ", "saturated": "SA-chơ-rây-tịt", "bottleneck": "BÓ-tồl-nék",
    "ambiguous": "am-BI-giu-ớt", "confusion": "kơn-FIU-zhừn", "matrices": "MÂY-tri-siz",
    "conversely": "kơn-VỚT-sli", "Conversely": "kơn-VỚT-sli", "calibration": "ka-li-BRÂY-shừn",
    "queues": "kiuz", "queue": "kiu", "precision": "pri-SI-zhừn", "Precision": "pri-SI-zhừn",
    "aggressive": "ờ-GRE-siv", "degrade": "đi-GRÂY-đ", "degrades": "đi-GRÂY-đz",
    "summarize": "SĂ-mơ-raiz", "hybrids": "HAI-britz", "lexicon": "LÉK-si-kơn",
    "ceiling": "SI-ling", "supervision": "su-pơ-VI-zhừn", "latency": "LÂY-từn-si",
    "artifacts": "A-ti-fákts", "inference": "IN-fơ-rừns", "overfitting": "ô-vơ-FI-ting",
    "convergence": "kơn-VƠ-jừns", "confounding": "kơn-FAO-đing", "multilingual": "măl-ti-LIN-guồl",
    "bilingual": "bai-LIN-guồl", "generalize": "JÉ-nơ-rơ-laiz", "limitations": "li-mi-TÂY-shừnz",
    "Limitations": "li-mi-TÂY-shừnz", "variance": "VE-ri-ừns", "guaranteed": "ga-rừn-TI-đ",
    "subjective": "sấp-JÉK-tiv", "profanity": "prơ-FA-nơ-ti", "augmentation": "o-gmen-TÂY-shừn",
    "conservative": "kơn-SƠ-vơ-tiv", "comparability": "kơm-pe-rơ-BI-lơ-ti",
    "vulnerable": "VĂL-nơ-rơ-bồl", "obfuscation": "óp-fớt-SKÂY-shừn", "triage": "tri-AJ",
    "insightful": "IN-sai-fồl", "accurately": "A-kiu-rơt-li", "valuable": "VA-liu-ơ-bồl",
    "suggestion": "sơ-JÉS-chừn", "Holm-Bonferroni": "hôm bon-fe-RÔ-ni", "ViHOS": "vi-hót",
    "PhoBERT": "fơ-BỚT", "ViSoBERT": "vi-sô-BỚT", "XLM-R": "ék-eo-em-A", "UIT-ViHSD": "diu-ai-ti vi-ết-ét-đi",
}

_HARD_PATTERN = re.compile(
    r"\b(" + "|".join(re.escape(k) for k in sorted(HARD_WORD_PRON, key=len, reverse=True)) + r")\b(?!\s*\()"
)


def annotate_pron(text: str) -> str:
    return _HARD_PATTERN.sub(lambda m: f"{m.group(1)} ({HARD_WORD_PRON[m.group(1)]})", text)


if __name__ == "__main__":
    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.75)
        sec.bottom_margin = Inches(0.75)
        sec.left_margin = Inches(0.8)
        sec.right_margin = Inches(0.8)

    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    NAVY_HEX = "0F2240"

    def set_cell_shading(cell, hex_color):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:fill"), hex_color)
        tcPr.append(shd)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_title.add_run("ICEIR 2026 — 15-MINUTE PRESENTATION & Q&A KIT (EN + VI)")
    r.bold = True
    r.font.size = Pt(17)
    r.font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p_sub.add_run(
        "SensitiveAI: An Ablation Study of Optimization Recipes for Vietnamese Hate Speech Detection\n"
        "Pham Kha Vy, Cao Hong Nga* (FPT University, Can Tho, Vietnam)\n"
        "Duration: ~15 min Presentation (with spoken numbers & inline phonetics) + Q&A"
    )
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    h1 = doc.add_heading("1. Quick Pronunciation Guide & 15-Minute Schedule", level=1)
    h1.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

    ptbl = doc.add_table(rows=1, cols=2)
    ptbl.style = "Table Grid"
    for i, txt in enumerate(["Thuật ngữ / Ký hiệu", "Cách đọc tiếng Anh chuẩn"]):
        ptbl.rows[0].cells[i].text = txt
        set_cell_shading(ptbl.rows[0].cells[i], NAVY_HEX)
        p = ptbl.rows[0].cells[i].paragraphs[0]
        p.runs[0].bold = True
        p.runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        p.runs[0].font.size = Pt(10)

    for term, pron in PRONUNCIATION_GUIDE:
        row = ptbl.add_row().cells
        row[0].text = term
        row[1].text = pron
        row[0].paragraphs[0].runs[0].bold = True
        for c in row:
            c.paragraphs[0].runs[0].font.size = Pt(10)

    doc.add_paragraph()

    ttbl = doc.add_table(rows=1, cols=3)
    ttbl.style = "Table Grid"
    for i, txt in enumerate(["Slide", "Topic", "Time Budget"]):
        ttbl.rows[0].cells[i].text = txt
        set_cell_shading(ttbl.rows[0].cells[i], NAVY_HEX)
        p = ttbl.rows[0].cells[i].paragraphs[0]
        p.runs[0].bold = True
        p.runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        p.runs[0].font.size = Pt(10)

    for item in SLIDE_SCRIPTS[:10]:
        row = ttbl.add_row().cells
        row[0].text = f"Slide {item['num']}"
        row[1].text = item["title"]
        row[2].text = item["time"]
        for c in row:
            c.paragraphs[0].runs[0].font.size = Pt(10)

    doc.add_page_break()
    h2 = doc.add_heading("2. Full 15-Minute Slide-by-Slide Script (English + Vietnamese Phonetics)", level=1)
    h2.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

    for item in SLIDE_SCRIPTS:
        h = doc.add_heading(f"Slide {item['num']}: {item['title']}   [{item['time']}]", level=2)
        h.runs[0].font.color.rgb = RGBColor(0x0B, 0x7A, 0x8A)
        for para_txt in annotate_pron(item["en"]).split("\n\n"):
            p = doc.add_paragraph(para_txt)
            p.paragraph_format.space_after = Pt(5)
            p.runs[0].font.size = Pt(11)

    doc.add_page_break()
    h3 = doc.add_heading("3. Q&A Prep — 10 Anticipated Professor Questions (EN + VI)", level=1)
    h3.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

    for q, a_en, a_vi in QA_ITEMS:
        pq = doc.add_paragraph()
        pq.paragraph_format.space_before = Pt(8)
        pq.paragraph_format.space_after = Pt(3)
        rq = pq.add_run(q)
        rq.bold = True
        rq.font.size = Pt(11)
        rq.font.color.rgb = RGBColor(0x0B, 0x7A, 0x8A)

        pa_en = doc.add_paragraph()
        pa_en.paragraph_format.space_after = Pt(3)
        r1 = pa_en.add_run("Answer (EN): ")
        r1.bold = True
        pa_en.add_run(annotate_pron(a_en))

        pa_vi = doc.add_paragraph()
        pa_vi.paragraph_format.space_after = Pt(6)
        r3 = pa_vi.add_run("Trả lời (VI): ")
        r3.bold = True
        r3.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
        r4 = pa_vi.add_run(a_vi)
        r4.italic = True
        r4.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    h4 = doc.add_heading("4. Polite Conference Q&A Phrases", level=1)
    h4.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)
    for ctx, phrase in POLITE_PHRASES:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(4)
        r1 = p.add_run(f"• {ctx}: ")
        r1.bold = True
        p.add_run(f'"{annotate_pron(phrase)}"')

    doc.save(str(DOCX_PATH))
    total_en_words = sum(len(re.sub(r"\([^)]*\)", "", s["en"]).split()) for s in SLIDE_SCRIPTS[:10])
    print(f"Saved 15-min EN+VI Word script to {DOCX_PATH} ({total_en_words} EN words, ~{total_en_words/100:.1f} min @ 100 wpm)")
