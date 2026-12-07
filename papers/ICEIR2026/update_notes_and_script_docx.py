"""Inject full 10-minute EN+VI script into ICEIR2026_SensitiveAI_Presentation.pptx Speaker Notes
and generate a formatted Word document (ICEIR2026_Presentation_Script_EN_VI.docx).
"""

from pathlib import Path
from pptx import Presentation
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = Path(r"d:\Year4\FA26\Capstone_Project\AIModerationContent\papers\ICEIR2026")
PPTX_PATH = BASE_DIR / "ICEIR2026_SensitiveAI_Presentation.pptx"
DOCX_PATH = BASE_DIR / "ICEIR2026_Presentation_Script_EN_VI.docx"

SLIDE_SCRIPTS = [
    {
        "num": 1,
        "title": "Title Slide",
        "time": "0:00 – 0:30 (30s)",
        "en": (
            "Good morning/afternoon everyone, and thank you for attending this session. "
            "My name is Pham Kha Vy, and I am from FPT University, Can Tho Campus, Vietnam. "
            "Today, I am pleased to present our work entitled 'SensitiveAI: An Ablation Study of Optimization Recipes "
            "for Vietnamese Hate Speech Detection,' co-authored with Dr. Cao Hong Nga. "
            "In the next ten minutes, I will walk through our motivation, our strictly controlled experimental protocol, "
            "our multi-seed findings, and practical guidelines for Vietnamese content moderation."
        ),
        "vi": (
            "Xin chào quý thầy cô và các anh chị, cảm ơn mọi người đã tham dự phiên báo cáo này. "
            "Tôi là Phạm Khả Vy, đến từ Trường Đại học FPT phân hiệu Cần Thơ, Việt Nam. "
            "Hôm nay tôi rất vui được trình bày nghiên cứu có tiêu đề 'SensitiveAI: Nghiên cứu Ablation các công thức tối ưu hóa "
            "cho bài toán phát hiện phát ngôn thù ghét tiếng Việt', đồng tác giả với TS. Cao Hồng Nga. "
            "Trong 10 phút tới, tôi sẽ trình bày động lực nghiên cứu, quy trình thực nghiệm kiểm soát chặt chẽ, "
            "kết quả đa seed và các khuyến nghị thực tiễn cho kiểm duyệt nội dung tiếng Việt."
        ),
    },
    {
        "num": 2,
        "title": "Motivation & Research Question",
        "time": "0:30 – 1:30 (1m 00s)",
        "en": (
            "Let us start with why this study matters. Vietnamese social media platforms face a growing volume of toxic "
            "and hateful comments, yet automated moderation remains difficult for two main reasons. "
            "First, real-world data is severely imbalanced: in the standard UIT-ViHSD benchmark, over 83% of comments "
            "are CLEAN, 10.3% are HATE, and only 6.6% are OFFENSIVE. Second, user text is noisy, filled with teencode, "
            "omitted diacritics, and context-dependent insults.\n\n"
            "Today, fine-tuned multilingual transformers such as mDeBERTa-v3 are the standard approach. However, in many "
            "published papers, reported gains bundle several design choices together—custom heads, learning-rate schedules, "
            "loss functions, and curricula—into a single number. Without a shared split and backbone, we cannot tell which "
            "decision truly helps. Therefore, our research question is straightforward: if we strictly freeze the split, "
            "backbone, tokenizer, and random seeds, how much do complex optimization recipes actually improve over a clean baseline?"
        ),
        "vi": (
            "Hãy bắt đầu với lý do vì sao nghiên cứu này quan trọng. Các nền tảng mạng xã hội tại Việt Nam đang đối mặt với "
            "lượng bình luận độc hại ngày càng lớn, nhưng kiểm duyệt tự động vẫn khó vì hai lý do chính. "
            "Thứ nhất, dữ liệu thực tế mất cân bằng rất mạnh: trong bộ chuẩn UIT-ViHSD, hơn 83% là CLEAN, 10,3% là HATE và chỉ 6,6% là OFFENSIVE. "
            "Thứ hai, ngôn ngữ người dùng rất nhiễu: nhiều teencode, bỏ dấu và lời công kích phụ thuộc ngữ cảnh.\n\n"
            "Hiện nay, các mô hình transformer đa ngôn ngữ như mDeBERTa-v3 là lựa chọn phổ biến. Tuy nhiên, nhiều công trình "
            "thường gộp chung nhiều thay đổi—từ head tùy chỉnh, lịch học, hàm mất mát đến curriculum—vào một con số kết quả duy nhất. "
            "Nếu không cố định tập chia và backbone, ta không biết yếu tố nào thực sự có ích. Vì vậy, câu hỏi nghiên cứu của chúng tôi rất rõ ràng: "
            "khi giữ cố định hoàn toàn tập chia, backbone, tokenizer và các random seed, liệu các công thức tối ưu phức tạp có thực sự vượt trội hơn một baseline sạch hay không?"
        ),
    },
    {
        "num": 3,
        "title": "Dataset & Controlled Experimental Protocol",
        "time": "1:30 – 2:30 (1m 00s)",
        "en": (
            "To answer this rigorously, we built a strictly controlled protocol on UIT-ViHSD, containing 33,398 cleaned "
            "Vietnamese comments across three classes: HATE, OFFENSIVE, and CLEAN. We use one fixed split—24,046 comments "
            "for training, 2,672 for validation, and 6,680 for testing. Notice that a constant CLEAN predictor already "
            "achieves 83.05% accuracy, which is why Macro-F1 is our primary metric.\n\n"
            "Every single training run re-verifies the SHA-256 hash of the split manifest before starting, eliminating "
            "any risk of silent reshuffling or data leakage. All models share the exact same backbone—microsoft/mdeberta-v3-base "
            "in FP32 with max length 256—trained on a single consumer RTX 4060 GPU. Crucially, we run every recipe across "
            "three random seeds (42, 43, and 44), totaling 18 full training runs, and evaluate all pairwise differences "
            "using 10,000-resample paired bootstrap for Macro-F1 and exact McNemar tests for accuracy."
        ),
        "vi": (
            "Để trả lời một cách chặt chẽ, chúng tôi xây dựng quy trình kiểm soát nghiêm ngặt trên UIT-ViHSD gồm 33.398 bình luận tiếng Việt "
            "đã làm sạch với 3 nhãn: HATE, OFFENSIVE và CLEAN. Chúng tôi dùng một tập chia cố định: 24.046 mẫu train, 2.672 validation và 6.680 test. "
            "Lưu ý rằng chỉ cần luôn đoán CLEAN cũng đã đạt 83,05% accuracy, nên Macro-F1 là thước đo chính.\n\n"
            "Mỗi lần chạy huấn luyện đều tự kiểm tra lại mã băm SHA-256 của tập dữ liệu trước khi bắt đầu, loại bỏ hoàn toàn nguy cơ xáo trộn ngầm hay rò rỉ dữ liệu. "
            "Tất cả mô hình dùng chung đúng một backbone là microsoft/mdeberta-v3-base (FP32, max length 256) trên một GPU phổ thông RTX 4060. "
            "Quan trọng hơn, mỗi công thức được chạy trên 3 random seed (42, 43, 44) — tổng cộng 18 lần huấn luyện đầy đủ — "
            "và kiểm định thống kê bằng Paired Bootstrap 10.000 lần cho Macro-F1 cùng Exact McNemar cho Accuracy."
        ),
    },
    {
        "num": 4,
        "title": "The Six Optimization Recipes (M1–M6)",
        "time": "2:30 – 3:45 (1m 15s)",
        "en": (
            "This table summarizes the six optimization recipes in our ablation chain, M1 through M6.\n\n"
            "M1 is our clean baseline: a standard classification head, single-stage training, and class-weighted cross-entropy loss. "
            "M2 isolates the effect of architecture by replacing the standard head with a custom multi-view pooling head "
            "that combines mean, max, and attention pooling. "
            "M3 adds discriminative learning rates—2e-5 for the encoder and 5e-4 for the head—together with two-stage training, "
            "moving from cross-entropy to focal loss. "
            "M4 tests a three-stage curriculum schedule that progresses from easier to harder examples. "
            "Finally, we include two diagnostic probes: M5 probes an extended two-stage schedule to test whether longer training helps, "
            "and M6 applies focal loss alone on the standard head to isolate the direct impact of focal loss on minority toxic classes."
        ),
        "vi": (
            "Bảng này tóm tắt 6 công thức tối ưu hóa trong chuỗi ablation từ M1 đến M6.\n\n"
            "M1 là baseline chuẩn: head phân loại mặc định, huấn luyện 1 giai đoạn với hàm Cross-Entropy có trọng số lớp. "
            "M2 tách riêng ảnh hưởng của kiến trúc head bằng cách dùng custom multi-view pooling head kết hợp mean, max và attention pooling. "
            "M3 bổ sung tốc độ học phân biệt (DLR: 2e-5 cho encoder và 5e-4 cho head) cùng huấn luyện 2 giai đoạn từ Cross-Entropy sang Focal loss. "
            "M4 thử nghiệm lộ trình curriculum 3 giai đoạn đi từ mẫu dễ đến mẫu khó. "
            "Cuối cùng, chúng tôi bổ sung hai cấu hình thăm dò: M5 kiểm tra việc kéo dài huấn luyện 2 giai đoạn có giúp ích không, "
            "và M6 chỉ dùng Focal loss trên head mặc định để tách biệt tác động trực tiếp của Focal loss lên các lớp độc hại thiểu số."
        ),
    },
    {
        "num": 5,
        "title": "Main Results: Multi-Seed Stability (Seeds 42–44)",
        "time": "3:45 – 5:00 (1m 15s)",
        "en": (
            "Now let us look at the main results across all three seeds. Our headline finding is deliberately honest and illuminating: "
            "all six optimization recipes converge inside a very narrow Macro-F1 band, from 65.74% to 66.52%, with standard deviations below 1%. "
            "Under our 10,000-resample paired bootstrap test, zero out of 15 pairwise Macro-F1 differences are statistically significant.\n\n"
            "Looking closer at individual strengths: across three seeds, M4 Curriculum achieves the highest mean Macro-F1 "
            "at 66.52% ± 0.58%, peaking at 67.18% on seed 43. M3 (DLR 2-Stage) is the most stable across seeds, with a standard deviation "
            "of just 0.16%, and achieved the highest single run on seed 42 at 66.38%. Meanwhile, M6 (Focal Probe) achieves the best mean "
            "HATE F1 at 60.97% ± 0.13%, showing that focal loss consistently boosts minority hate detection without needing a complex head or multi-stage schedule."
        ),
        "vi": (
            "Bây giờ hãy xem kết quả chính trên cả 3 seed. Phát hiện trung tâm của chúng tôi rất trung thực và đáng suy ngẫm: "
            "cả 6 công thức tối ưu đều hội tụ trong một dải Macro-F1 rất hẹp, từ 65,74% đến 66,52%, với độ lệch chuẩn đều dưới 1%. "
            "Theo kiểm định Paired Bootstrap 10.000 lần, không có cặp mô hình nào (0/15 cặp) khác biệt Macro-F1 có ý nghĩa thống kê.\n\n"
            "Xét chi tiết từng mục tiêu: trên 3 seed, M4 Curriculum đạt Macro-F1 trung bình cao nhất ở mức 66,52% ± 0,58% (đỉnh 67,18% ở seed 43). "
            "M3 (DLR 2-Stage) ổn định nhất với độ lệch chuẩn chỉ 0,16% và dẫn đầu trên seed 42 (66,38%). "
            "Trong khi đó, M6 (Focal Probe) đạt HATE F1 trung bình tốt nhất là 60,97% ± 0,13%, cho thấy Focal loss cải thiện ổn định việc bắt lớp HATE "
            "mà không cần đến head phức tạp hay huấn luyện nhiều giai đoạn."
        ),
    },
    {
        "num": 6,
        "title": "Per-Class F1 Breakdown Across M1–M6",
        "time": "5:00 – 6:00 (1m 00s)",
        "en": (
            "Why does Macro-F1 plateau across all six recipes? Breaking down F1 by class gives a very clear answer.\n\n"
            "On the right chart, look at the CLEAN class: every single model is already saturated between 93.4% and 94.2%, "
            "leaving almost no room for improvement. For the HATE class, we do see a meaningful response to focal loss, "
            "where M6 climbs to nearly 61% F1. However, look at the middle group—OFFENSIVE: across every single recipe, "
            "regardless of custom pooling, discriminative learning rates, or curriculum stages, OFFENSIVE F1 remains stuck "
            "between 43.5% and 45.6%. This tells us something fundamental: the binding constraint is not the optimizer—it is "
            "the small support (444 test comments) and label ambiguity of the OFFENSIVE class."
        ),
        "vi": (
            "Vì sao Macro-F1 bị chững lại ở cả 6 công thức? Biểu đồ phân tách F1 theo từng lớp cho thấy câu trả lời rất rõ ràng.\n\n"
            "Ở biểu đồ bên phải, lớp CLEAN đã gần như bão hòa ở mức 93,4% đến 94,2% ở mọi mô hình, hầu như không còn dư địa tăng thêm. "
            "Với lớp HATE, mô hình có phản hồi tích cực với Focal loss khi M6 đạt gần 61% F1. "
            "Tuy nhiên, hãy nhìn nhóm ở giữa là OFFENSIVE: dù thay đổi head, DLR hay curriculum, OFFENSIVE F1 vẫn đứng yên quanh 43,5% đến 45,6%. "
            "Điều này cho thấy một sự thật cốt lõi: nút thắt hiện tại không nằm ở bộ tối ưu, mà nằm ở số lượng mẫu ít (chỉ 444 mẫu test) "
            "và ranh giới nhãn mơ hồ của lớp OFFENSIVE."
        ),
    },
    {
        "num": 7,
        "title": "The Imbalanced-Classification Trap",
        "time": "6:00 – 7:00 (1m 00s)",
        "en": (
            "Next, these normalized confusion matrices illustrate a classic pitfall we call the imbalanced-classification trap.\n\n"
            "On seed 42, M5 achieves the highest overall accuracy at 87.83%, yet it records the lowest Macro-F1 at 65.36%. "
            "Why? Because it predicts more comments as CLEAN, sacrificing minority recall. In contrast, look at M6 (Focal Probe) "
            "on the right: it has the lowest accuracy at 86.33%—significantly lower than M1 and M3 under exact McNemar with p < 0.001—"
            "precisely because it trades a small drop in CLEAN recall (from 95% to 92%) for a major jump in HATE recall "
            "(from 54% in M1 to 65% in M6). Also note that in M3 and M4, early stopping frequently selected Stage-1 checkpoints "
            "on validation, meaning extra stages added training cost without selected gain."
        ),
        "vi": (
            "Tiếp theo, các ma trận nhầm lẫn chuẩn hóa này minh họa rõ cái bẫy kinh điển của bài toán mất cân bằng lớp.\n\n"
            "Trên seed 42, M5 đạt Accuracy cao nhất là 87,83%, nhưng lại có Macro-F1 thấp nhất là 65,36%. "
            "Tại sao? Vì nó thiên về đoán nhãn CLEAN và hy sinh độ phủ của lớp thiểu số. "
            "Ngược lại, nhìn sang M6 (Focal Probe) bên phải: Accuracy thấp nhất (86,33%, thấp hơn có ý nghĩa thống kê so với M1 và M3 với McNemar p < 0,001) "
            "chính vì nó đánh đổi một chút CLEAN recall (từ 95% xuống 92%) để tăng vọt HATE recall từ 54% ở M1 lên tới 65% ở M6. "
            "Ngoài ra, ở M3 và M4, early stopping thường giữ lại checkpoint Stage 1 trên tập validation, nên các giai đoạn sau tốn chi phí nhưng không được chọn."
        ),
    },
    {
        "num": 8,
        "title": "Ranking Quality: ROC & Precision–Recall Curves",
        "time": "7:00 – 7:50 (50s)",
        "en": (
            "In real-world moderation platforms, hard argmax labels are only half the story—human moderators rely on "
            "probability ranking to review the highest-risk comments first.\n\n"
            "Comparing the Macro ROC curves on the left and Precision–Recall curves on the right, we see that M6 (Focal) "
            "achieves the highest seed-42 Macro ROC-AUC at 0.8930, and simpler single-stage models (M1 and M2) maintain over "
            "0.90 three-seed mean AUC. By contrast, aggressive multi-stage schedules like M5 actually degrade probability ranking "
            "down to 0.8096 on seed 42. Thus, simpler or focal-weighted recipes are much safer when feeding a human-in-the-loop review queue."
        ),
        "vi": (
            "Trong hệ thống kiểm duyệt thực tế, nhãn dự đoán cứng mới chỉ là một nửa câu chuyện—kiểm duyệt viên cần xếp hạng xác suất "
            "để ưu tiên xử lý các bình luận có rủi ro cao nhất trước.\n\n"
            "So sánh đường cong Macro ROC bên trái và Precision–Recall bên phải, M6 (Focal) đạt Macro ROC-AUC cao nhất trên seed 42 là 0,8930, "
            "và các mô hình 1 giai đoạn đơn giản (M1, M2) duy trì AUC trung bình 3 seed trên 0,90. Ngược lại, lịch huấn luyện nhiều giai đoạn nặng như M5 "
            "lại làm suy giảm chất lượng xếp hạng xuống còn 0,8096 trên seed 42. Do đó, các công thức đơn giản hoặc Focal loss an toàn hơn nhiều cho hàng đợi kiểm duyệt."
        ),
    },
    {
        "num": 9,
        "title": "Key Takeaways & Practical Guidelines",
        "time": "7:50 – 9:05 (1m 15s)",
        "en": (
            "From these 18 controlled runs, we distill four practical guidelines for practitioners building Vietnamese content moderation systems:\n\n"
            "First, there is no silver-bullet optimizer. A sub-one-point Macro-F1 gap easily falls inside random seed and bootstrap noise, "
            "so multi-seed variance and significance testing are essential before claiming breakthroughs.\n"
            "Second, avoid the accuracy trap. On an 83%-CLEAN dataset, optimizing for accuracy rewards ignoring toxic minorities; "
            "always evaluate using Macro-F1, per-class F1, and ROC/PR-AUC.\n"
            "Third, match the recipe to your operational goal. If you want balanced Macro-F1 and low variance, choose M4 Curriculum or M3 DLR 2-Stage. "
            "If safety-first HATE recall and queue ranking are your priority, choose M6 Focal.\n"
            "Fourth, invest in data rather than heavier optimizers. Breaking the 45% OFFENSIVE ceiling requires data-centric work—"
            "such as span supervision, hard-negative mining, and lexicon hybrids."
        ),
        "vi": (
            "Từ 18 lần chạy kiểm soát chặt chẽ, chúng tôi rút ra 4 khuyến nghị thực tiễn cho người xây dựng hệ thống kiểm duyệt tiếng Việt:\n\n"
            "Thứ nhất, không có bộ tối ưu 'vạn năng'. Chênh lệch dưới 1 điểm Macro-F1 hoàn toàn nằm trong nhiễu seed và bootstrap, "
            "nên luôn cần báo cáo độ lệch chuẩn đa seed và kiểm định thống kê.\n"
            "Thứ hai, tránh bẫy Accuracy. Trên dữ liệu 83% CLEAN, tối ưu theo Accuracy sẽ khuyến khích bỏ qua lớp độc hại thiểu số; "
            "luôn phải đánh giá bằng Macro-F1, F1 từng lớp và ROC/PR-AUC.\n"
            "Thứ ba, chọn công thức theo mục tiêu vận hành: dùng M4 hoặc M3 nếu cần Macro-F1 cân bằng và ổn định; dùng M6 Focal nếu ưu tiên bắt HATE và xếp hạng hàng đợi.\n"
            "Thứ tư, hãy đầu tư vào dữ liệu thay vì bộ tối ưu phức tạp hơn. Để phá vỡ trần 45% của lớp OFFENSIVE cần hướng data-centric như giám sát theo span, khai thác hard-negative và kết hợp luật từ điển."
        ),
    },
    {
        "num": 10,
        "title": "Conclusion & Future Work",
        "time": "9:05 – 10:00 (55s)",
        "en": (
            "To conclude, SensitiveAI offers a strictly controlled, SHA-256-verified ablation benchmark of six optimization recipes on UIT-ViHSD. "
            "By transparently reporting null Macro-F1 separations alongside statistically significant accuracy–recall trade-offs, "
            "we hope to save researchers from over-engineering optimizers and refocus effort on data quality.\n\n"
            "For future work, we plan to run controlled cross-backbone comparisons—including PhoBERT, ViSoBERT, and XLM-R—on this exact same split, "
            "enrich training with span-level supervision and targeted OFFENSIVE examples, and benchmark end-to-end inference latency.\n\n"
            "All code, configuration files, split hashes, and frozen predictions are publicly available on our GitHub repository. "
            "Thank you very much for your attention, and I am happy to answer any questions!"
        ),
        "vi": (
            "Tóm lại, SensitiveAI cung cấp một bộ benchmark ablation được kiểm soát chặt chẽ và xác thực SHA-256 cho 6 công thức tối ưu trên UIT-ViHSD. "
            "Bằng cách báo cáo minh bạch kết quả trung tính về Macro-F1 cùng sự đánh đổi có ý nghĩa thống kê giữa Accuracy và Recall, "
            "chúng tôi hy vọng giúp cộng đồng tránh phức tạp hóa bộ tối ưu một cách không cần thiết và tập trung nguồn lực vào chất lượng dữ liệu.\n\n"
            "Trong tương lai, chúng tôi sẽ so sánh đa backbone (PhoBERT, ViSoBERT, XLM-R) trên đúng tập chia này, "
            "bổ sung giám sát mức cụm từ (span) và mẫu OFFENSIVE mục tiêu, đồng thời đo đạc độ trễ suy luận thực tế.\n\n"
            "Toàn bộ mã nguồn, cấu hình, mã băm tập chia và dự đoán đã được công khai trên GitHub. "
            "Xin chân thành cảm ơn sự lắng nghe của quý vị, và tôi rất sẵn lòng trả lời các câu hỏi!"
        ),
    },
    {
        "num": 11,
        "title": "Backup 1: Validation Loss & Accuracy Dynamics (Q&A)",
        "time": "Q&A Backup",
        "en": (
            "If asked about overfitting or training convergence: As shown in this validation curve, early stopping with patience 3 "
            "on validation Macro-F1 selects peak checkpoints well before validation loss overfits. You can also see why Stage 2 and Stage 3 "
            "in M3–M5 rarely beat Stage 1 validation Macro-F1 on seed 42."
        ),
        "vi": (
            "Dùng khi hội đồng hỏi về overfitting hoặc tốc độ hội tụ: Biểu đồ validation cho thấy early stopping (patience 3 theo val Macro-F1) "
            "đã chọn đúng checkpoint tốt nhất trước khi loss bị overfit, đồng thời giải thích vì sao Stage 2/3 ở M3–M5 hiếm khi vượt Stage 1 trên seed 42."
        ),
    },
    {
        "num": 12,
        "title": "Backup 2: Key Statistical & Methodological Reference (Q&A)",
        "time": "Q&A Backup",
        "en": (
            "Quick Q&A reference slide covering: (1) Why mDeBERTa-v3-base instead of PhoBERT, (2) Why M3/M4 froze Stage-1 on seed 42, "
            "(3) Why OFFENSIVE F1 plateaus around 45% (including duplicate-free check), and (4) Exact Bootstrap & McNemar p-values."
        ),
        "vi": (
            "Slide tra cứu nhanh cho phần Q&A gồm 4 câu hỏi phổ biến nhất: (1) Lý do chọn mDeBERTa-v3 thay vì PhoBERT, "
            "(2) Vì sao M3/M4 dừng ở Stage 1 trên seed 42, (3) Vì sao OFFENSIVE F1 chững ở ~45%, và (4) Số liệu Bootstrap & McNemar."
        ),
    },
]

QA_ITEMS = [
    (
        "Q1: Why did you use mDeBERTa-v3-base instead of Vietnamese-specific models like PhoBERT or ViSoBERT?",
        "Our goal was to strictly isolate optimization recipes on a single multilingual backbone so the pipeline can later generalize to bilingual and code-mixed Vietnamese–English social media comments. Controlled cross-backbone comparisons (PhoBERT, ViSoBERT, XLM-R) on the exact same SHA-256 split are our immediate next step.",
        "Mục tiêu của bài là cô lập riêng ảnh hưởng của các công thức tối ưu trên một backbone đa ngôn ngữ để dễ mở rộng sang kiểm duyệt song ngữ Việt–Anh / pha trộn ngôn ngữ. So sánh đa backbone (PhoBERT, ViSoBERT, XLM-R) trên cùng tập chia SHA-256 là bước tiếp theo của nhóm."
    ),
    (
        "Q2: If no Macro-F1 difference is statistically significant, what is the scientific value of this paper?",
        "Reporting rigorously controlled null results is critical in applied NLP: many papers claim 1–2 point gains from complex heads or multi-stage curricula using a single seed or different splits. We prove that on ViHSD, those gains fall inside seed and bootstrap variance, expose the accuracy trap (M5 vs M6), and show that data quality—especially for OFFENSIVE—is the true bottleneck.",
        "Việc báo cáo kết quả null dưới thực nghiệm kiểm soát chặt có giá trị khoa học lớn: nhiều bài báo tuyên bố tăng 1–2 điểm nhờ kiến trúc phức tạp nhưng chỉ chạy 1 seed. Chúng tôi chứng minh mức chênh lệch đó nằm trong nhiễu ngẫu nhiên, chỉ ra bẫy Accuracy (M5 vs M6) và khẳng định nút thắt thực sự nằm ở dữ liệu lớp OFFENSIVE."
    ),
    (
        "Q3: Why is OFFENSIVE F1 stuck around 45% across all six models?",
        "OFFENSIVE is the smallest minority class (only 6.65% of test = 444 comments) and sits on a subjective boundary between casual profanity (CLEAN) and targeted slurs (HATE). We also verified on a duplicate-free test subset (removing 109 duplicates) that this ceiling is not an artifact of test duplicates.",
        "OFFENSIVE là lớp ít mẫu nhất (chỉ 6,65% tập test = 444 bình luận) và nằm ở ranh giới chủ quan giữa chửi thề thông thường (CLEAN) và công kích nhắm đối tượng (HATE). Nhóm cũng đã kiểm tra trên tập test loại bỏ 109 mẫu trùng lặp và xác nhận giới hạn này không phải do trùng dữ liệu."
    ),
    (
        "Q4: Which model would you actually deploy in production?",
        "It depends on the platform's moderation policy: if the platform prioritizes balanced automated classification with minimal variance, we recommend M4 Curriculum (66.52% mean Macro-F1) or M3 DLR (SD 0.16%). If the platform uses a human-in-the-loop review queue where catching HATE speech and ranking high-risk posts first is critical, we recommend M6 Focal (60.97% HATE F1, 0.8930 ROC-AUC).",
        "Tùy chính sách kiểm duyệt của nền tảng: nếu cần phân loại tự động cân bằng và ít biến động thì chọn M4 (66,52% Macro-F1) hoặc M3 (độ lệch chuẩn 0,16%). Nếu vận hành hàng đợi kiểm duyệt có người rà soát và ưu tiên không bỏ sót HATE thì chọn M6 Focal (60,97% HATE F1, 0,8930 ROC-AUC)."
    ),
    (
        "Q5: Did you evaluate inference speed or latency of the custom multi-view head?",
        "In this paper we focused strictly on controlled classification and ranking quality on a single RTX 4060 GPU and transparently noted in Limitations that a controlled latency benchmark of the custom head versus standard head is left for future work (and explored in our follow-up end-to-end bilingual system).",
        "Trong bài này nhóm tập trung hoàn toàn vào chất lượng phân loại và xếp hạng có kiểm soát trên 1 GPU RTX 4060, và đã ghi minh bạch trong Limitations rằng việc đo độ trễ chi tiết giữa custom head và standard head là hướng mở rộng tiếp theo (và được triển khai trong hệ thống song ngữ end-to-end)."
    ),
]

# -----------------------------------------------------------------------------
# 1. Inject full EN + VI script into PowerPoint Speaker Notes
# -----------------------------------------------------------------------------
prs = Presentation(str(PPTX_PATH))
for idx, item in enumerate(SLIDE_SCRIPTS):
    if idx < len(prs.slides):
        note_text = (
            f"[{item['time']}]  Slide {item['num']}: {item['title']}\n\n"
            f"=== ENGLISH SCRIPT ===\n{item['en']}\n\n"
            f"=== TIẾNG VIỆT (GHI CHÚ) ===\n{item['vi']}"
        )
        prs.slides[idx].notes_slide.notes_text_frame.text = note_text

prs.save(str(PPTX_PATH))
print(f"Updated Speaker Notes in {PPTX_PATH}")

# -----------------------------------------------------------------------------
# 2. Build Word Document (.docx) with EN + VI Script + Q&A Cheat Sheet
# -----------------------------------------------------------------------------
doc = Document()

# Margins
for sec in doc.sections:
    sec.top_margin = Inches(0.8)
    sec.bottom_margin = Inches(0.8)
    sec.left_margin = Inches(0.85)
    sec.right_margin = Inches(0.85)

# Default style
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11)
normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

NAVY_HEX = "0F2240"
TEAL_HEX = "0B7A8A"
LIGHT_BG_HEX = "EEF6F8"


def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


# Title Block
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p_title.add_run("ICEIR 2026 — 10-MINUTE PRESENTATION SCRIPT (EN + VI)")
r.bold = True
r.font.size = Pt(18)
r.font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p_sub.add_run(
    "SensitiveAI: An Ablation Study of Optimization Recipes for Vietnamese Hate Speech Detection\n"
    "Authors: Pham Kha Vy, Cao Hong Nga* (FPT University, Can Tho, Vietnam)\n"
    "Format: 10 minutes Presentation (~1,250 words @ ~125 wpm)  +  10 minutes Q&A"
)
r2.font.size = Pt(10.5)
r2.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

# Timing overview table
h_time = doc.add_heading("1. Timing Overview (10-Minute Schedule)", level=1)
h_time.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

tbl = doc.add_table(rows=1, cols=3)
tbl.style = "Table Grid"
hdr = tbl.rows[0].cells
for i, text in enumerate(["Slide", "Topic", "Time Budget"]):
    hdr[i].text = text
    set_cell_shading(hdr[i], NAVY_HEX)
    p = hdr[i].paragraphs[0]
    p.runs[0].bold = True
    p.runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    p.runs[0].font.size = Pt(10.5)

for item in SLIDE_SCRIPTS[:10]:
    row = tbl.add_row().cells
    row[0].text = f"Slide {item['num']}"
    row[1].text = item["title"]
    row[2].text = item["time"]
    for c in row:
        c.paragraphs[0].runs[0].font.size = Pt(10)

doc.add_paragraph()

# Main Slide-by-Slide Script
h_script = doc.add_heading("2. Slide-by-Slide Presentation Script (English & Vietnamese)", level=1)
h_script.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

for item in SLIDE_SCRIPTS:
    h = doc.add_heading(f"Slide {item['num']}: {item['title']}   [{item['time']}]", level=2)
    h.runs[0].font.color.rgb = RGBColor(0x0B, 0x7A, 0x8A)

    # English block
    p_en_lbl = doc.add_paragraph()
    p_en_lbl.paragraph_format.space_after = Pt(2)
    ren = p_en_lbl.add_run("ENGLISH SCRIPT:")
    ren.bold = True
    ren.font.size = Pt(10.5)
    ren.font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

    for para_txt in item["en"].split("\n\n"):
        p = doc.add_paragraph(para_txt)
        p.paragraph_format.space_after = Pt(5)
        p.runs[0].font.size = Pt(11)

    # Vietnamese block
    p_vi_lbl = doc.add_paragraph()
    p_vi_lbl.paragraph_format.space_before = Pt(3)
    p_vi_lbl.paragraph_format.space_after = Pt(2)
    rvi = p_vi_lbl.add_run("BẢN DỊCH TIẾNG VIỆT (ĐỂ HIỂU Ý & LUYỆN TẬP):")
    rvi.bold = True
    rvi.font.size = Pt(10.5)
    rvi.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    for para_txt in item["vi"].split("\n\n"):
        p = doc.add_paragraph(para_txt)
        p.paragraph_format.space_after = Pt(6)
        p.runs[0].italic = True
        p.runs[0].font.size = Pt(10.5)
        p.runs[0].font.color.rgb = RGBColor(0x33, 0x41, 0x55)

# Q&A Section
doc.add_page_break()
h_qa = doc.add_heading("3. 10-Minute Q&A Preparation (Anticipated Questions — EN & VI)", level=1)
h_qa.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

for q, a_en, a_vi in QA_ITEMS:
    pq = doc.add_paragraph()
    pq.paragraph_format.space_before = Pt(8)
    pq.paragraph_format.space_after = Pt(3)
    rq = pq.add_run(q)
    rq.bold = True
    rq.font.size = Pt(11.5)
    rq.font.color.rgb = RGBColor(0x0B, 0x7A, 0x8A)

    pa_en = doc.add_paragraph()
    pa_en.paragraph_format.space_after = Pt(3)
    r1 = pa_en.add_run("Answer (EN): ")
    r1.bold = True
    r2 = pa_en.add_run(a_en)

    pa_vi = doc.add_paragraph()
    pa_vi.paragraph_format.space_after = Pt(6)
    r3 = pa_vi.add_run("Trả lời (VI): ")
    r3.bold = True
    r3.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    r4 = pa_vi.add_run(a_vi)
    r4.italic = True
    r4.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

doc.save(str(DOCX_PATH))
print(f"Saved bilingual Word script to {DOCX_PATH}")
