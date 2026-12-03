# Bản nháp Tiếng Việt — SensitiveAI (Viết theo văn phong của bạn để chỉnh sửa tay)

> **Ghi chú:** Bản nháp này học theo cách diễn đạt tự nhiên, mạch lạc và trực diện trong đoạn Abstract & Introduction bạn vừa viết (giảm các từ ngữ kiểu dịch máy như *"mang tính đột phá"*, *"một cách toàn diện"*, *"trong bối cảnh..."*), giữ nguyên toàn bộ số liệu và cấu trúc của bài báo [main.tex](file:///d:/Year4/FA26/Capstone_Project/AIModerationContent/papers/full_system_paper/main.tex). Bạn có thể chỉnh sửa trực tiếp câu chữ rồi dịch lại sang tiếng Anh để tránh bị quét AI.

---

## Tóm tắt (Abstract)

Trong những năm gần đây, sự phát triển của các ứng dụng, nền tảng mạng xã hội ngày càng gia tăng, kéo theo đó nhu cầu kiểm duyệt nội dung mang tính xúc phạm, thù ghét cũng ngày càng tăng cao. Trên những ứng dụng, nền tảng đó, lượng bài viết và bình luận cần kiểm duyệt ngày càng nhiều, do đó những nội dung mang tính độc hại cũng có thể xuất hiện với nhiều hình thức khác nhau. Đặc biệt, người dùng có thể lách luật bằng cách sử dụng cách viết teencode, viết tắt, bỏ dấu, viết lặp nhiều ký tự/từ liên tục, biến đổi ký tự hoặc thậm chí sử dụng các icon chữ cái để qua mặt bộ lọc. Từ những lý do trên, nhu cầu sử dụng các mô hình kiểm duyệt tự động cũng được gia tăng.

Tuy nhiên, dù các mô hình kiểm duyệt đa ngôn ngữ đã cho thấy khả năng phân loại tương đối hiệu quả, những mô hình này vẫn còn tồn tại hạn chế trong việc giải thích cơ sở của từng quyết định dự đoán. Các mô hình khó xác định được từ hoặc cụm từ nào tác động đến kết quả phân loại, bên cạnh đó các cách viết lách luật cũng có thể làm giảm khả năng nhận diện từ ngữ mang tính chất xúc phạm hoặc thù ghét. Cùng với đó, hệ thống từ điển cũng mang nhiều hạn chế vì không thể hiểu được đầy đủ ngữ cảnh trong câu.

Để giải quyết những hạn chế trên, nghiên cứu của chúng tôi đề xuất **SensitiveAI**, một hệ thống phát hiện nội dung xúc phạm và thù ghét song ngữ (Việt – Anh). Đầu tiên là bộ phân loại ngôn ngữ, sau đó là sự kết hợp giữa hệ thống luật dựa trên từ điển (rule engine) với các mô hình transformer đã được fine-tune riêng cho từng ngôn ngữ. Hệ thống được đánh giá trên 2 bộ dữ liệu chuẩn với tổng cộng 9.158 mẫu kiểm tra, bao gồm ViHSD (6.680 mẫu tiếng Việt) và Davidson (2.478 mẫu tiếng Anh). Kết quả chạy toàn quy trình (end-to-end) đạt Accuracy 87,10% và Macro-F1 0,7781 (nhận diện ngôn ngữ đạt 99,81% trên câu chuẩn và 94,11% trên bình luận mạng xã hội, độ trễ trung bình 9,07 ms). Những kết quả này cho thấy giá trị của phương pháp hybrid không chỉ nằm ở sự thay đổi của các chỉ số phân loại, mà còn ở khả năng truy xuất bằng chứng và phân tích nguyên nhân dẫn đến từng quyết định của hệ thống.

---

## 1. Giới thiệu (Introduction)

### 1.1 Bối cảnh và bài toán
Sự phát triển nhanh chóng của mạng xã hội đã tạo ra một môi trường trao đổi thông tin với quy mô lớn, nơi nhiều người dùng có thể tự do chia sẻ ý kiến và tương tác với nhau. Tuy nhiên, bên cạnh những lợi ích trước mắt về giao tiếp và tính kết nối, các nền tảng trực tuyến cũng phải đối mặt với sự xuất hiện ngày càng đa dạng của những nội dung mang tính xúc phạm, công kích hay thù ghét. Những nội dung này không chỉ gây ảnh hưởng tiêu cực đến môi trường giao tiếp mà còn đặt ra bài toán về các phương pháp kiểm duyệt có khả năng phân loại chính xác và ngăn chặn kịp thời. Từ những lý do trên, ta thấy được tầm quan trọng của việc kiểm duyệt nội dung: vì có quá nhiều nội dung xuất hiện cùng một thời điểm dẫn đến việc khó khăn khi nền tảng phải kiểm duyệt thủ công, kéo theo đó nhu cầu tự động hóa việc kiểm duyệt bằng các mô hình NLP và Machine Learning ngày càng tăng cao. Vì vậy, việc phát triển các hệ thống tự động phát hiện các từ ngữ mang tính thù ghét, xúc phạm đã trở thành một hướng nghiên cứu quan trọng trong lĩnh vực xử lý ngôn ngữ tự nhiên.

### 1.2 Hạn chế của các phương pháp hiện tại
Trong số các phương pháp hiện nay, những mô hình học sâu dựa trên kiến trúc transformer được sử dụng rộng rãi nhờ khả năng hiểu được ngữ cảnh và xử lý các đặc điểm phức tạp của ngôn ngữ tự nhiên. Các mô hình đa ngôn ngữ như mDeBERTa-v3, XLM-R và những kiến trúc tương tự đã cho thấy tiềm năng trong việc tự động phân loại nội dung trên nhiều bộ dữ liệu khác nhau (đạt Macro-F1 khoảng 0,65–0,68 trên tiếng Việt và 0,77–0,81 trên tiếng Anh). Tuy nhiên, hiệu quả phân loại cao không đồng nghĩa với việc hệ thống đó có thể giải thích rõ ràng được quá trình đưa ra quyết định cuối cùng. Khi một bình luận hoặc bài viết bị phân loại sai, việc xác định những từ ngữ hoặc đặc điểm ngữ cảnh nào đã ảnh hưởng đến dự đoán vẫn còn là một thách thức. Ngoài ra, các cách viết lách luật như teencode, bỏ dấu, chèn ký tự đặc biệt hoặc viết tắt vẫn có thể qua mặt mô hình nếu không huấn luyện lại. Ngược lại, hệ thống luật dựa trên từ điển (rule engine) có ưu điểm là dễ kiểm soát, có thể chỉnh sửa trực tiếp từ điển và chỉ ra được chính xác cụm từ vi phạm, nhưng lại yếu về khả năng hiểu ngữ cảnh và bỏ sót nhiều trường hợp thù ghét ẩn ý.

### 1.3 Đề xuất hệ thống SensitiveAI
Từ những hạn chế đã nêu trên, bài báo này đề xuất **SensitiveAI**, một pipeline kiểm duyệt song ngữ, trong đó hệ thống sử dụng một bộ nhận diện ngôn ngữ để xác định đặc điểm của văn bản đầu vào, sau đó chuyển dữ liệu đến các thành phần xử lý phù hợp. Hệ thống này gồm 5 thành phần chính:
1. **Bộ phát hiện ngôn ngữ (Language Detector):** Kết hợp luật heuristic và mô hình thống kê `langid.py` để phân loại văn bản thành `vi`, `en`, `mix` hoặc `other` kèm độ tin cậy.
2. **Bộ tách từ theo ngôn ngữ (Language-Aware Tokenizer):** Chia bình luận thành các đoạn (span) gắn nhãn ngôn ngữ, giúp bắt được cả từ xúc phạm tiếng Anh nằm lẫn trong câu tiếng Việt (`mix`).
3. **Bộ định tuyến và Hai bộ luật từ điển (Language Router & Rule Engines):** Gồm từ điển tiếng Việt 668 mục (`v1`) và từ điển tiếng Anh 818 mục (`v1-en-combined`), hỗ trợ 4 góc nhìn chống lách luật (bỏ dấu, leet, thu gọn ký tự lặp, bỏ dấu tách từ).
4. **Mô hình Transformer cho từng ngôn ngữ:** Sử dụng `mDeBERTa-v3-base` được fine-tune riêng cho tiếng Việt (`sensitiveai-vi-custom`) và tiếng Anh (`sensitiveai-en-stage2`).
5. **Bộ kết hợp điểm theo ngôn ngữ (Language-Aware Fusion):** Đánh giá dựa trên xác suất từ mô hình AI và điểm giả xác suất từ bộ luật theo trọng số $\alpha$ riêng cho từng ngôn ngữ và từng nhãn, sau đó áp dụng ngưỡng quyết định cho từng lớp.

### 1.4 Phạm vi đánh giá và đóng góp chính
Chúng tôi đánh giá hệ thống trên 4 khía cạnh: (1) so sánh các mô hình backbone cho từng ngôn ngữ; (2) đánh giá hiệu năng khi chạy bộ luật đứng riêng; (3) thử nghiệm các phương pháp kết hợp điểm (global $\alpha$, per-channel $\alpha$, ngưỡng theo lớp, và bộ phân loại logistic); và (4) đánh giá toàn quy trình (end-to-end) trên 9.158 mẫu song ngữ (6.680 ViHSD + 2.478 Davidson), đạt Accuracy 87,10%, Macro-F1 0,7781, độ trễ trung bình 9,07 ms và tốc độ 110,2 văn bản/giây.

Điểm đáng chú ý của nghiên cứu này không nằm ở việc tăng vọt độ chính xác (trên ViHSD, phương pháp hybrid tăng +0,0027 Macro-F1, tương đương 8 mẫu, $p=0,29$), mà nằm ở khả năng **truy xuất nguồn gốc của toàn bộ 38 quyết định thay đổi** (23 ca sửa đúng và 15 ca sửa sai) cùng các đề xuất thiết kế cụ thể để biến một hệ thống hybrid trung tính về mặt tổng thể thành một công cụ kiểm duyệt có thể giải trình và vận hành trong môi trường thực tế.

---

## 2. Các nghiên cứu liên quan (Related Work)

- **Phát hiện thù ghét tiếng Việt:** Bộ dữ liệu UIT-ViHSD đặt nền tảng cho bài toán 3 nhãn (`CLEAN`, `OFFENSIVE`, `HATE`). Nhiều nghiên cứu đã thử nghiệm PhoBERT, mBERT/XLM-R, tăng cường dữ liệu (ViCM) hay học theo lộ trình (curriculum learning) đưa Macro-F1 lên khoảng 0,66–0,68, nhưng quá trình ra quyết định vẫn mang tính hộp đen.
- **Phát hiện thù ghét tiếng Anh:** Bộ dữ liệu của Davidson và cộng sự là chuẩn đánh giá phổ biến với 3 nhãn tương ứng. Các mô hình BERT/RoBERTa fine-tune đạt khoảng 0,77–0,81 Macro-F1.
- **Hệ thống kết hợp luật và mạng nơ-ron (Hybrid):** Các hướng tiếp cận trước đây thường ghép đặc trưng từ vựng vào đầu vào mô hình hoặc trộn logit, nhưng đa số chỉ đánh giá trên một ngôn ngữ và chưa hỗ trợ định tuyến theo ngôn ngữ hay lưu lại bằng chứng ở mức cụm từ.
- **Định tuyến ngôn ngữ & AI có thể giải thích (XAI):** Thay vì dùng các phương pháp giải thích hậu kiểm tốn chi phí như LIME hay SHAP, SensitiveAI cung cấp bằng chứng trực tiếp từ các cụm từ khớp từ điển, kiểu khớp và điểm thành phần ngay trong quá trình suy luận.

---

## 3. Dữ liệu và Từ điển (Data and Lexicons)

### 3.1 Bộ dữ liệu tiếng Việt (ViHSD)
Chúng tôi sử dụng bộ dữ liệu UIT-ViHSD gồm 33.398 bình luận mạng xã hội sau khi làm sạch, chia thành 3 nhãn: `CLEAN` (không xúc phạm), `OFFENSIVE` (xúc phạm nhưng không nhắm vào nhóm đối tượng cụ thể) và `HATE` (thù ghét, công kích nghiêm trọng). Ranh giới giữa `OFFENSIVE` và `HATE` phụ thuộc nhiều vào ngữ cảnh và đối tượng nhắm tới, nên chỉ dùng từ điển sẽ không đủ. Tập dữ liệu được cố định (kiểm tra mã băm SHA-256 trước mỗi lần chạy) với 24.046 mẫu train, 2.672 mẫu validation và 6.680 mẫu test (tỷ lệ tập test: 83,05% CLEAN, 10,30% HATE, 6,65% OFFENSIVE). Vì mất cân bằng giữa các lớp mạnh, Macro-F1 được chọn làm thước đo chính.

### 3.2 Bộ dữ liệu tiếng Anh (Davidson et al.)
Sử dụng bộ dữ liệu Hate Speech and Offensive Language trên Hugging Face, ánh xạ về 3 nhãn `HATE`, `OFFENSIVE`, `CLEAN`. Tập chia cố định gồm 19.816 mẫu train, 2.477 mẫu validation và 2.478 mẫu test. Tập test tiếng Anh cũng mất cân bằng nhưng theo chiều ngược lại: 77,8% `OFFENSIVE`, 5,8% `HATE` và 16,4% `CLEAN`.

### 3.3 Tập đánh giá song ngữ kết hợp
Để kiểm thử toàn bộ quy trình, chúng tôi gộp toàn bộ tập test của ViHSD (6.680 mẫu) và Davidson (2.478 mẫu) thành một tập test có 9.158 bình luận song ngữ, và giữ nguyên phân bố tự nhiên của từng ngôn ngữ.

### 3.4 Từ điển tiếng Việt (668 mục) và tiếng Anh (818 mục)
- **Từ điển tiếng Việt (668 mục):** Được khai thác và gán nhãn từ tập *train* của 3 nguồn: ViHSD, Bontori và ViCM (tuyệt đối không lấy dữ liệu từ tập validation hay test). Phần lớn là cụm nhiều từ (551/668 mục, chiếm 82,5%, như *mả cha*, *con mẹ*, *ngu hơn*), và 524 mục yêu cầu xét ngữ cảnh. Từ điển có 594 mục `HATE` nhưng chỉ 74 mục `OFFENSIVE`, giải thích vì sao kênh luật yếu ở nhãn `OFFENSIVE`.
- **Từ điển tiếng Anh (818 mục):** Kết hợp 40 từ gốc chọn thủ công với 778 mục rút trích thống kê từ tập train Davidson, gồm 86 mục `HATE`, 356 mục `OFFENSIVE` và 376 mục `CLEAN`. Số lượng từ `HATE` ít (86 so với 594 của tiếng Việt) do tỷ lệ nhãn `HATE` trong Davidson rất thấp (5,8%).

---

## 4. Kiến trúc hệ thống (System Architecture)

Pipeline SensitiveAI đi qua 5 bước tuần tự:
1. **Language Detector:** Kết hợp heuristic (dấu tiếng Việt, danh sách 1.200 từ Việt / 1.000 từ Anh hay gặp, tín hiệu pha trộn ngôn ngữ) và `langid.py` theo tỷ lệ 0,6 / 0,4. Trên 59.868 câu chuẩn (ViNLI + Leipzig Wortschatz), bộ phát hiện đạt độ chính xác 99,81% với độ trễ 1,67 ms.
2. **Language-Aware Tokenizer:** Tách câu thành từng đoạn kèm nhãn ngôn ngữ để xử lý các bình luận chêm tiếng Anh vào tiếng Việt (`mix`).
3. **Language Router & Rule Engines:** Định tuyến `vi` sang bộ luật Việt, `en` sang bộ luật Anh, còn `mix`/`other` chạy song song cả hai. Mỗi bộ luật thực hiện chuẩn hóa văn bản (NFC, chữ thường, xóa ký tự ẩn, thu gọn ký tự lặp tối đa 3) và đối chiếu qua 4 góc nhìn chống lách luật (không dấu, leet, lặp ký tự, bỏ ký tự ngăn cách). Điểm từng nhãn được tổng hợp theo công thức $1 - \prod (1 - s_i)$ rồi đưa qua softmax nhiệt độ 1,0 để ra giả xác suất $\mathbf{r} = (r_H, r_O, r_C)$.
4. **Mô hình AI theo ngôn ngữ:** Chạy batch size 32 trên GPU với `sensitiveai-vi-custom` (validation Macro-F1 0,6590, max length 256) và `sensitiveai-en-stage2` (validation Macro-F1 0,7722, max length 128).
5. **Language-Aware Score Fusion:** Kết hợp điểm AI ($\mathbf{p}_{\text{AI}}$) và điểm luật ($\mathbf{r}$) theo từng kênh bằng trọng số $\alpha$, sau đó so với ngưỡng $\tau$ đã tối ưu trên tập validation.

---

## 5. Phương pháp thực hiện (Methodology)

- **Lựa chọn backbone:** Trong 4 cấu hình tiếng Việt thử nghiệm trên `mDeBERTa-v3-base`, dù `dlr2stage` đạt Macro-F1 cao nhất (0,6638), chúng tôi chọn `sensitiveai-vi-custom` (0,6575) làm mô hình trọng tâm vì khi kết hợp với bộ luật nó cho hiệu quả cải thiện cân bằng nhất (23 ca sửa đúng so với 15 ca sửa sai). Với tiếng Anh, chọn `sensitiveai-en-stage2` (0,7722).
- **Tinh chỉnh tham số:** Toàn bộ tham số điểm luật, trọng số trộn ($\alpha$ chung, $\alpha$ riêng từng kênh, bộ phân loại logistic) và ngưỡng quyết định ($\tau_H, \tau_O, \tau_C$) được tìm trên tập validation bằng coordinate descent/ascent và khóa cố định trước khi chạy trên tập test.
- **Kiểm định thống kê:** Sử dụng kiểm định Paired Bootstrap (10.000 lần lấy mẫu lại) cho chênh lệch Macro-F1 và kiểm định Exact McNemar để kiểm tra sự thay đổi trong từng quyết định dự đoán.

---

## 6. Thiết lập thực nghiệm (Experimental Setup)

Tất cả thực nghiệm được chạy trên GPU NVIDIA GeForce RTX 4060 Laptop (8 GB), CPU Intel Core i7-13650HX, 24 GB RAM, Windows 11, PyTorch 2.5.1 và Transformers 4.46 (trọng số FP32). Bộ tối ưu AdamW ($\beta_1=0,9, \beta_2=0,999$, weight decay 0,01), learning rate $2\times10^{-5}$ cho encoder và $5\times10^{-4}$ cho custom head. Hàm mất mát dùng Cross-Entropy kết hợp trọng số nghịch đảo tần suất và label smoothing 0,05. Thời gian huấn luyện 5–10 epoch cho tiếng Việt và 4–6 epoch cho tiếng Anh (early stopping patience 3).

---

## 7. Kết quả thực nghiệm (Results)

- **Backbone đơn lẻ:** Tiếng Việt cao nhất đạt 0,6638 (`dlr2stage`), mô hình trọng tâm `vi-custom` đạt 0,6575. Tiếng Anh cao nhất đạt 0,7722 Macro-F1 và 90,80% Accuracy (`en-stage2`).
- **Bộ luật đứng riêng:** Bộ luật tiếng Việt đạt 59,99% Accuracy và 0,3452 Macro-F1 (OFFENSIVE F1 = 0,0000 do thiếu luật mức nhẹ). Bộ luật tiếng Anh đạt 70,58% Accuracy và 0,5036 Macro-F1 (HATE F1 chỉ 0,1782). Điều này chứng minh bộ luật không thể đứng một mình mà cần đi kèm mô hình AI.
- **Các biến thể Fusion trên ViHSD:** Phương án tốt nhất (per-channel $\alpha$ + ngưỡng) nâng Macro-F1 từ 0,6575 lên 0,6602 (+0,0027; Bootstrap $p=0,29$, McNemar $p=0,26$), cho thấy mức độ trung tính về chỉ số tổng thể.
- **Đánh giá End-to-End song ngữ (9.158 mẫu):**
  - Toàn hệ thống đạt **Accuracy 87,10%** và **Macro-F1 0,7781**.
  - Độ chính xác định tuyến ngôn ngữ trên dữ liệu mạng xã hội nhiễu đạt **94,11%** (chỉ có 21 ca rơi vào nhánh fallback đa ngôn ngữ).
  - Hiệu chuẩn xác suất (ECE) cải thiện rõ rệt xuống còn **0,0759** (so với 0,1143 ở mô hình VI đơn lẻ và 0,1022 ở mô hình EN đơn lẻ).
  - **Độ trễ và thông lượng:** Độ trễ trung bình **9,07 ms/bình luận** (5,22 ms định tuyến + 3,85 ms AI), P95 là 12,69 ms, đạt thông lượng **110,2 văn bản/giây**, đáp ứng tốt yêu cầu kiểm duyệt thời gian thực.

---

## 8. Phân tích chi tiết (Analysis)

- **Truy vết 38 quyết định thay đổi trên ViHSD:**
  - **23 ca sửa đúng:** Gồm 16 ca cứu lại nhãn `HATE` (tất cả đều có bộ luật kích hoạt với điểm HATE trung vị 0,7652) và 7 ca hạ nhãn sai xuống `CLEAN` (khi bộ luật im lặng và xác suất AI không đủ cao để vượt ngưỡng).
  - **15 ca sửa sai (regression):** Gồm 10 ca do bộ luật bắt nhầm câu chửi thề mang tính nhấn mạnh thành `HATE`, và 5 ca do ngưỡng khiến nhãn `HATE` bị rớt xuống `CLEAN` (có 2 ca chỉ thiếu đúng 0,001 điểm).
- **132 ca bỏ lỡ:** Trong 827 lỗi của AI trên ViHSD, có 132 ca mà bộ luật đã chỉ đúng hướng nhưng hệ thống vẫn đoán sai, nguyên nhân là do kênh `CLEAN` giữ toàn bộ trọng số AI ($\alpha_C = 1,0$) nên khi AI tự tin quá mức vào nhãn `CLEAN` (trung vị 0,97), bộ luật không thể lật ngược được.
- **Phân tích loại tín hiệu (Cue Taxonomy):** Trong 16 ca cứu `HATE`, có 10 ca chứa teencode/viết tắt (`đ*o`, `dm`, `cmnr`), 5 ca dùng từ thô tục chuẩn chính tả và 8 ca dùng từ miệt thị không tục tĩu (*ngu*, *thua*, *nhục*).
- **Kiểm tra độ ổn định ngoài miền (Wortschatz):** Chạy thử mô hình tiếng Anh trên 9.879 câu tin tức trung tính từ tập Leipzig Wortschatz, hệ thống dự đoán đúng 99,89% là `CLEAN`, chứng tỏ không bị bắt nhầm trên văn bản sạch.
- **Khả năng lấp điểm mù (504 ca khó):** Trong 504 bình luận mà cả 6 mô hình AI tiếng Việt đều đoán sai, bộ luật giải cứu được 124 ca (24,6%, gồm 39 `HATE` và 85 `CLEAN`).

---

## 9. Thảo luận và Hạn chế (Discussion & Limitations)

- **Giá trị thực tế:** Khi triển khai, hàng đợi kiểm duyệt có thể ưu tiên xử lý dựa trên việc quyết định đó có bằng chứng từ điển đi kèm hay không. Việc thêm một biến thể từ lóng mới chỉ cần sửa file cấu hình thay vì huấn luyện lại mô hình.
- **Tại sao Accuracy ít thay đổi:** (1) độ phủ kích hoạt luật chỉ đạt 15,75% tổng số bình luận; (2) lớp `CLEAN` chiếm tới 83%; (3) việc tinh chỉnh ưu tiên sự an toàn để tránh bắt nhầm người dùng vô tội.
- **Sự bất đối xứng giữa hai ngôn ngữ:** Tiếng Việt mạnh về `HATE` F1 (0,6051 so với 0,4537 của tiếng Anh) nhờ từ điển `HATE` dày (594 từ so với 86 từ). Ngược lại, tiếng Anh mạnh vượt trội ở `OFFENSIVE` F1 (0,9270 so với 0,4142) do đặc thù dữ liệu Davidson có 77,8% nhãn `OFFENSIVE`.
- **Hạn chế:** Các thử nghiệm hiện tại dựa trên checkpoint seed-42, chưa đo phương sai giữa nhiều seed cho pipeline end-to-end; bộ luật tiếng Việt tạm tắt chế độ khớp không dấu khi chạy hybrid; nhánh fallback đa ngôn ngữ vẫn dùng rule-only; và chưa có đánh giá thực tế với kiểm duyệt viên là con người.

---

## 10. Kết luận (Conclusion)

Bài báo đã trình bày **SensitiveAI**, một hệ thống kiểm duyệt nội dung song ngữ Việt – Anh kết hợp giữa bộ luật từ điển và mô hình mDeBERTa-v3-base thông qua cơ chế nhận diện và định tuyến ngôn ngữ. Kết quả cho thấy dù trên tập ViHSD chỉ số Macro-F1 tổng thể gần như trung tính ($0,6575 \to 0,6602$), hệ thống cung cấp khả năng giải trình minh bạch cho từng quyết định thay đổi. Trên luồng dữ liệu song ngữ 9.158 mẫu, hệ thống đạt Accuracy 87,10%, Macro-F1 0,7781, cải thiện độ hiệu chuẩn ECE xuống 0,0759 và đạt tốc độ xử lý thời gian thực 9,07 ms/bình luận. Hướng phát triển tiếp theo sẽ tập trung vào cơ chế trộn có điều kiện dựa trên bằng chứng (evidence-gated fusion), mở rộng từ điển `HATE` tiếng Anh và đánh giá mức độ hữu ích thực tế đối với người kiểm duyệt.
