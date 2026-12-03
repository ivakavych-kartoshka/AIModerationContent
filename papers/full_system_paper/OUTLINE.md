# Paper Outline — SensitiveAI (TAIMMA 2027)

**Tiêu đề dự kiến:** *SensitiveAI: An Explainable Hybrid System for Bilingual Hate Speech Detection via Language-Aware Routing and Score Fusion*  
**Định dạng:** Springer LNCS (12–15 trang, hiện tại 15 trang).

---

## Tóm tắt (Abstract)
- Nêu bối cảnh mạng xã hội phát triển kéo theo nhu cầu kiểm duyệt nội dung xúc phạm/thù ghét và các hình thức lách luật (teencode, viết tắt, bỏ dấu, lặp ký tự, biến đổi ký tự, icon chữ cái).
- Chỉ ra hạn chế của 2 hướng tiếp cận đơn lẻ: mô hình đa ngôn ngữ khó giải thích quyết định và dễ bị lách luật; hệ thống từ điển thiếu ngữ cảnh.
- Đề xuất **SensitiveAI**: kết hợp nhận diện ngôn ngữ, hệ thống luật từ điển và transformer fine-tune riêng cho tiếng Việt và tiếng Anh.
- Tóm tắt kết quả chính trên 9.158 mẫu kiểm tra (ViHSD 6.680 + Davidson 2.478): Accuracy **87,10%**, Macro-F1 **0,7781**, độ trễ **9,07 ms**, khả năng truy xuất bằng chứng cho từng quyết định.

---

## 1. Giới thiệu (1. Introduction)
- **1.1 Bối cảnh và bài toán:** Sự gia tăng nội dung độc hại trên mạng xã hội; kiểm duyệt thủ công không đáp ứng được quy mô lớn; nhu cầu tự động hóa bằng NLP/ML.
- **1.2 Hạn chế của các phương pháp hiện tại:** Transformer đa ngôn ngữ (mDeBERTa-v3, XLM-R) đạt điểm cao nhưng là "hộp đen", khó truy vết từ gây lỗi và dễ bị teencode/lách luật qua mặt; ngược lại từ điển giải thích được nhưng thiếu ngữ cảnh.
- **1.3 Đề xuất hệ thống SensitiveAI:** Mô tả 5 thành phần cốt lõi (Language Detector, Language-Aware Tokenizer, Language Router & Rule Engines, Per-Language mDeBERTa-v3, Language-Aware Fusion).
- **1.4 Phạm vi đánh giá & Đóng góp chính:** Đánh giá trên 4 trục (backbone đơn lẻ, rule engine đứng riêng, các biến thể fusion, hệ thống end-to-end 9.158 mẫu); nhấn mạnh đóng góp về tính giải trình (truy vết toàn bộ 38 quyết định thay đổi trên ViHSD).

---

## 2. Các nghiên cứu liên quan (2. Related Work)
- **Phát hiện thù ghét tiếng Việt:** ViHSD, PhoBERT, mBERT/XLM-R, ViCM, curriculum learning.
- **Phát hiện thù ghét tiếng Anh:** Davidson et al., BERT/RoBERTa, multi-task learning.
- **Hệ thống kết hợp (Hybrid Rule + Neural):** Các hướng nối đặc trưng hoặc trộn logit trước đây (thường chỉ đơn ngữ, chưa có định tuyến ngôn ngữ hay bằng chứng theo span).
- **Định tuyến ngôn ngữ & XAI:** So sánh giải thích hậu kiểm (LIME/SHAP) với giải thích nội tại (intrinsic span evidence) của SensitiveAI.

---

## 3. Dữ liệu và Từ điển (3. Data and Lexicons)
- **3.1 Tập dữ liệu tiếng Việt (UIT-ViHSD):** 33.398 bình luận (24.046 train / 2.672 val / 6.680 test), 3 nhãn (`CLEAN`, `OFFENSIVE`, `HATE`), mất cân bằng lớp mạnh (83,05% `CLEAN`).
- **3.2 Tập dữ liệu tiếng Anh (Davidson et al.):** 19.816 train / 2.477 val / 2.478 test, mất cân bằng theo hướng `OFFENSIVE` (77,8%).
- **3.3 Tập đánh giá song ngữ kết hợp:** Gộp 2 tập test (9.158 mẫu), giữ nguyên phân bố tự nhiên.
- **3.4 & 3.5 Từ điển tiếng Việt (668 mục) và tiếng Anh (818 mục):** Khai thác hoàn toàn từ tập *train* (ViHSD, BonTori/R-ViHSD, ViCM cho tiếng Việt; Davidson train + seed cho tiếng Anh); phân tích sự chênh lệch số lượng từ `HATE` (594 VI vs. 86 EN).

---

## 4. Kiến trúc hệ thống (4. System Architecture)
- **Hình 1:** Sơ đồ tổng quan pipeline SensitiveAI.
- **4.1 Language Detector:** Heuristic + `langid.py` (0,6 / 0,4), đạt 99,81% trên câu chuẩn (ViNLI + Leipzig Wortschatz, 1,67 ms).
- **4.2 Language-Aware Tokenizer:** Tách span theo ngôn ngữ để xử lý câu pha trộn (`mix`).
- **4.3 Language Router & Rule Engines:** Định tuyến `vi`/`en`/`mix`/`other`, chuẩn hóa văn bản + 4 góc nhìn chống lách luật, công thức tổng hợp điểm và softmax.
- **4.4 Per-Language Neural Checkpoints:** `sensitiveai-vi-custom` (val F1 0,6590) và `sensitiveai-en-stage2` (val F1 0,7722).
- **4.5 Language-Aware Fusion:** Cơ chế trộn xác suất AI và giả xác suất luật theo trọng số $\alpha$ và ngưỡng từng lớp.

---

## 5. Phương pháp thực hiện (5. Methodology)
- **5.1 So sánh & chọn lọc Backbone:** Lý do chọn `vi-custom` (cân bằng nhất khi fusion: 23 sửa đúng / 15 sửa sai) và `en-stage2`.
- **5.2 & 5.3 Tối ưu tham số luật & các biến thể Fusion:** Coordinate descent/ascent trên tập validation (AI-only, Global $\alpha$, Per-channel $\alpha$, Per-channel $\alpha$ + thresholds, Meta-classifier).
- **5.4 & 5.5 Kiểm định thống kê & Tái lập thực nghiệm:** Paired Bootstrap (10.000 lần), Exact McNemar, kiểm tra SHA-256 dữ liệu.

---

## 6. Thiết lập thực nghiệm (6. Experimental Setup)
- Phần cứng: NVIDIA RTX 4060 Laptop (8 GB), Intel Core i7-13650HX, 24 GB RAM, Windows 11, PyTorch 2.5.1.
- Siêu tham số: AdamW, learning rate ($2\times10^{-5}$ encoder / $5\times10^{-4}$ head), label smoothing 0,05, early stopping.

---

## 7. Kết quả thực nghiệm (7. Results)
- **7.1 Hiệu năng các Backbone đơn lẻ** (Bảng 2).
- **7.2 Hiệu năng Rule Engine đứng riêng** (VI Macro-F1 0,3452; EN Macro-F1 0,5036 — khẳng định cần AI đi kèm).
- **7.3 So sánh các biến thể Fusion trên ViHSD** (Bảng 3: Macro-F1 $0,6575 \to 0,6602$, Bootstrap $p=0,29$).
- **7.4 Đánh giá End-to-End song ngữ (9.158 mẫu)** (Bảng 4: Accuracy **87,10%**, Macro-F1 **0,7781**, ECE **0,0759**, định tuyến mạng xã hội **94,11%**).
- **7.5 Độ trễ và Thông lượng** (Bảng 5: **9,07 ms/bình luận**, P95 **12,69 ms**, **110,2 văn bản/giây**).

---

## 8. Phân tích chi tiết (8. Analysis)
- **8.1 Truy vết 38 quyết định thay đổi trên ViHSD:** 23 ca sửa đúng (16 cứu `HATE`, 7 hạ `CLEAN`) và 15 ca sửa sai (10 do luật quá nhạy, 5 do ngưỡng).
- **8.2 132 ca bỏ lỡ:** Do kênh `CLEAN` giữ $\alpha_C = 1,0$.
- **8.3 Phân tích tín hiệu (Cue Taxonomy):** Teencode chiếm đa số trong các ca cứu `HATE` (10/16 ca).
- **8.4 Ablation các thành phần bộ luật:** Vai trò của độ tin cậy từng mục và các góc nhìn chống lách luật.
- **8.5 & 8.6 Hiệu chuẩn xác suất (Calibration) & Điểm mù (504 ca khó):** Luật cứu được 124/504 ca mà cả 6 AI đều sai (24,6%).
- **8.7 Kiểm tra ngoài miền (Leipzig Wortschatz):** 99,89% câu tin tức sạch được dự đoán đúng `CLEAN`.

---

## 9. Thảo luận, Hạn chế và Đạo đức (9. Discussion, Limitations & Ethics)
- **Giá trị vận hành:** Hàng đợi kiểm duyệt theo bằng chứng; cập nhật từ lóng qua file cấu hình không cần train lại.
- **Giải thích sự trung tính về Accuracy & Bất đối xứng Việt–Anh.**
- **5 đề xuất cải tiến thiết kế** (Evidence-gated fusion, tách ngưỡng theo cơ chế, hiệu chuẩn kênh `CLEAN`, mở rộng từ điển `HATE` EN, fallback đa ngôn ngữ).
- **Hạn chế & Đạo đức:** Chưa đánh giá đa seed cho pipeline end-to-end; định hướng human-in-the-loop.

---

## 10. Kết luận (10. Conclusion)
- Tóm tắt 4 kết luận thực nghiệm chính và hướng phát triển tiếp theo.
