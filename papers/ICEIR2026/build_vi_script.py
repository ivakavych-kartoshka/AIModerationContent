"""Generate a rich 15-minute Vietnamese presentation script + 10-question Q&A guide
for ICEIR 2026 and save a standalone Word document (ICEIR2026_Presentation_Script_VI.docx).
"""

from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

BASE_DIR = Path(r"d:\Year4\FA26\Capstone_Project\AIModerationContent\papers\ICEIR2026")
DOCX_PATH = BASE_DIR / "ICEIR2026_Presentation_Script_VI.docx"

SLIDE_SCRIPTS_VI = [
    {
        "num": 1,
        "title": "Slide Tiêu đề (Title Slide)",
        "time": "0:00 – 0:45 (45 giây)",
        "vi": (
            "Kính chào quý thầy cô trong hội đồng và toàn thể quý vị đại biểu đã tham dự phiên báo cáo hôm nay. "
            "Em tên là Phạm Khả Vy, đến từ Trường Đại học FPT phân hiệu Cần Thơ, Việt Nam.\n\n"
            "Hôm nay em rất vinh dự được đại diện nhóm trình bày nghiên cứu có tiêu đề: "
            "'SensitiveAI: Nghiên cứu Ablation các công thức tối ưu hóa cho bài toán phát hiện phát ngôn thù ghét tiếng Việt', "
            "đồng tác giả với cô TS. Cao Hồng Nga.\n\n"
            "Trong khoảng 15 phút trình bày tiếp theo, em sẽ lần lượt đi qua 4 nội dung trọng tâm: "
            "thứ nhất là động lực và câu hỏi nghiên cứu; thứ hai là quy trình thực nghiệm kiểm soát chặt chẽ cùng thiết kế 6 công thức tối ưu hóa; "
            "thứ ba là kết quả đa seed, phân tích lỗi theo từng lớp và cái bẫy mất cân bằng lớp; "
            "và cuối cùng là các khuyến nghị thực tiễn cùng định hướng phát triển cho hệ thống kiểm duyệt nội dung tiếng Việt."
        ),
    },
    {
        "num": 2,
        "title": "Động lực & Câu hỏi nghiên cứu (Motivation & RQ)",
        "time": "0:45 – 2:10 (1 phút 25 giây)",
        "vi": (
            "Đầu tiên, vì sao nhóm em lại thực hiện một nghiên cứu ablation có kiểm soát như thế này? "
            "Trên các nền tảng mạng xã hội Việt Nam hiện nay, lượng bình luận xúc phạm, công kích và thù ghét xuất hiện với mật độ rất lớn, "
            "nhưng việc kiểm duyệt tự động gặp 2 thách thức cốt lõi.\n\n"
            "Thách thức thứ nhất là sự mất cân bằng dữ liệu cực đoan: trên bộ chuẩn UIT-ViHSD, hơn 83% bình luận là nội dung sạch (CLEAN), "
            "khoảng 10,3% mang tính thù ghét (HATE), và chỉ vỏn vẹn 6,65% mang tính xúc phạm nhẹ (OFFENSIVE). "
            "Thách thức thứ hai là đặc thù ngôn ngữ mạng xã hội tiếng Việt rất nhiễu: người dùng thường xuyên sử dụng teencode, viết tắt, "
            "cố tình bỏ dấu hoặc bình luận rất dài kèm từ lóng phụ thuộc ngữ cảnh.\n\n"
            "Trong những năm gần đây, fine-tune các mô hình transformer đa ngôn ngữ như mDeBERTa-v3 là phương pháp chuẩn mực. "
            "Tuy nhiên, khi đọc các nghiên cứu trước đây, nhóm em nhận thấy một khoảng trống phương pháp luận rất rõ: các báo cáo thường gộp chung nhiều thay đổi cùng lúc—"
            "từ thay kiến trúc head phân loại, điều chỉnh lịch learning rate, đổi hàm mất mát cho tới học theo lộ trình curriculum và tinh chỉnh ngưỡng—"
            "vào duy nhất một con số kết quả cuối cùng, lại thường chỉ báo cáo trên một random seed.\n\n"
            "Điều đó khiến cộng đồng không thể phân biệt đâu là kỹ thuật thực sự tạo ra cải thiện và đâu chỉ là nhiễu ngẫu nhiên. "
            "Do đó, câu hỏi nghiên cứu trung tâm của SensitiveAI là: nếu ta khóa cố định tuyệt đối tập chia dữ liệu, backbone, tokenizer "
            "và lặp lại trên cả 3 random seed từ 42 đến 44, thì các công thức tối ưu hóa phức tạp thực sự cải thiện được bao nhiêu so với một baseline sạch?"
        ),
    },
    {
        "num": 3,
        "title": "Dữ liệu & Quy trình thực nghiệm kiểm soát (Dataset & Protocol)",
        "time": "2:10 – 3:40 (1 phút 30 giây)",
        "vi": (
            "Để trả lời câu hỏi đó một cách minh bạch và công bằng nhất, nhóm em xây dựng quy trình thực nghiệm kiểm soát chặt chẽ trên bộ dữ liệu UIT-ViHSD "
            "với tổng cộng 33.398 bình luận mạng xã hội tiếng Việt sau khi làm sạch, chia thành 3 nhãn: HATE, OFFENSIVE và CLEAN.\n\n"
            "Tập dữ liệu được chia cố định một lần duy nhất: 24.046 bình luận cho huấn luyện (trong đó 2.556 HATE, 1.605 OFFENSIVE và 19.885 CLEAN), "
            "2.672 bình luận cho validation và 6.680 bình luận cho test (với 688 HATE, 444 OFFENSIVE và 5.548 CLEAN). "
            "Một chi tiết rất đáng lưu ý ở đây là tập test có tới 83,05% là CLEAN. Nghĩa là một mô hình ngây thơ chỉ cần luôn đoán CLEAN không cần học gì "
            "cũng đã đạt ngay 83,05% accuracy. Chính vì vậy, Macro-F1 được chọn làm thước đo đánh giá chính, luôn báo cáo kèm F1 của từng lớp riêng lẻ.\n\n"
            "Về kỷ luật tái lập thực nghiệm: mọi lần chạy đều ghi nhận và tự động đối chiếu mã băm SHA-256 của tệp chia dữ liệu trước khi huấn luyện "
            "(train là f705ffe94d41, test là d8f9ae7ddd8c), loại bỏ hoàn toàn nguy cơ xáo trộn ngầm hay rò rỉ dữ liệu. "
            "Cả 6 hệ thống đều sử dụng chung đúng một backbone `microsoft/mdeberta-v3-base` gồm 12 tầng transformer với kích thước ẩn 768, "
            "chạy ở độ chính xác FP32 với độ dài tối đa 256 token trên một GPU phổ thông NVIDIA RTX 4060 Laptop 8 GB.\n\n"
            "Đặc biệt, toàn bộ 6 công thức được chạy lặp lại độc lập trên 3 random seed là 42, 43 và 44—tạo thành 18 lần huấn luyện đầy đủ theo từng nhánh seed riêng biệt. "
            "Cuối cùng, nhóm dùng kiểm định Paired Bootstrap 10.000 lần lấy mẫu lại để kiểm tra chênh lệch Macro-F1 và kiểm định Exact McNemar kèm hiệu chỉnh Holm–Bonferroni cho Accuracy."
        ),
    },
    {
        "num": 4,
        "title": "Sáu công thức tối ưu hóa M1–M6 (Six Recipes)",
        "time": "3:40 – 5:45 (2 phút 05 giây)",
        "vi": (
            "Trên slide là kiến trúc chuỗi ablation gồm 6 công thức tối ưu hóa, được ký hiệu từ M1 đến M6. "
            "Trong đó, 4 hệ thống đầu tạo thành một chuỗi nâng cấp tuần tự, còn 2 hệ thống cuối đóng vai trò thăm dò chẩn đoán.\n\n"
            "Cụ thể: M1 là baseline chuẩn mực—giữ nguyên head mặc định của DeBERTa chỉ đọc duy nhất token đầu tiên `[CLS]`, "
            "huấn luyện 1 giai đoạn với tốc độ học đơn 3e-5, hàm Cross-Entropy không trọng số và quyết định bằng argmax.\n\n"
            "Sang M2, nhóm giữ nguyên mọi thứ và chỉ thay đổi phần classification head sang **Multi-view pooling head**. "
            "Lý do là head mặc định chỉ nhìn token đầu tiên sẽ rất mong manh với bình luận mạng xã hội ngắn hoặc nhiễu, nơi từ khóa xúc phạm có thể nằm ở giữa hoặc cuối câu. "
            "Vì vậy, custom head ghép nối 3 góc nhìn: token `[CLS]`, masked mean pooling và masked max pooling trên toàn bộ các token hợp lệ thành vector 2.304 chiều, "
            "đi qua LayerNorm và tầng MLP 512 chiều trước khi phân loại.\n\n"
            "Sang M3 (DLR 2-Stage), nhóm kết hợp 3 kỹ thuật: thứ nhất là tốc độ học phân biệt theo tầng (DLR) theo tinh thần ULMFiT—chia mạng thành 4 nhóm từ 5e-6 ở embedding, "
            "1e-5 và 2e-5 ở thân encoder cho tới 1e-4 ở head; thứ hai là huấn luyện 2 giai đoạn (Stage 1 dùng Cross-Entropy có trọng số lớp, Stage 2 dùng Focal loss); "
            "và thứ ba là tìm ngưỡng quyết định riêng cho từng lớp trên lưới 101 điểm ở tập validation.\n\n"
            "Sang M4 (Curriculum), nhóm thay 2 giai đoạn bằng lộ trình học 3 giai đoạn theo khái niệm từ dễ đến khó: "
            "Stage 1 phân biệt OFFENSIVE với phần còn lại, Stage 2 phân biệt HATE với phần còn lại, và Stage 3 quay lại bài toán 3 nhãn với trọng số 3:2:1.\n\n"
            "Cuối cùng, M5 là cấu hình thăm dò kéo dài Stage 1 của M3 thêm 15 epoch để kiểm tra xem điểm dừng tối ưu trước đó đã là đỉnh hay chưa; "
            "còn M6 áp dụng trực tiếp Stage 2 (Focal loss + trọng số lớp) ngay trên baseline M1 với head mặc định để tách riêng tác động thuần túy của Focal loss."
        ),
    },
    {
        "num": 5,
        "title": "Kết quả chính trên 3 Seed (Main Multi-Seed Results)",
        "time": "5:45 – 7:45 (2 phút 00 giây)",
        "vi": (
            "Bây giờ xin mời quý thầy cô nhìn vào bảng kết quả chính trên cả 3 seed 42, 43 và 44. "
            "Phát hiện trung tâm của nghiên cứu này rất trung thực và mang nhiều ý nghĩa thực nghiệm: "
            "cả 6 công thức tối ưu hóa, dù đơn giản như M1 hay phức tạp như M3 và M4, đều hội tụ trong một dải Macro-F1 cực kỳ hẹp—"
            "trung bình 3 seed chỉ dao động từ 65,74% ở M5 lên tới 66,52% ở M4, với độ lệch chuẩn giữa các seed đều dưới 1%.\n\n"
            "Khi kiểm tra bằng Paired Bootstrap 10.000 lần, khoảng tin cậy 95% của Macro-F1 rộng khoảng ±1,9%, nên ngay cả cặp chênh lệch lớn nhất trên seed 42 "
            "là giữa M3 (66,38%) và M5 (65,36%)—chênh 1,02 điểm—cũng có khoảng tin cậy chứa số 0 (từ -0,2% đến +2,3%, với p = 0,11). "
            "Kết quả là không có bất kỳ cặp nào trong tổng số 15 cặp so sánh đạt ý nghĩa thống kê về Macro-F1.\n\n"
            "Một điểm thú vị nữa là thứ hạng mô hình cũng đảo chiều giữa các seed: trên seed 42, M3 (DLR 2-Stage) dẫn đầu với 66,38%, "
            "trong khi M2 thêm custom head chỉ nhích nhẹ +0,30 điểm so với M1 (từ 65,45% lên 65,75%). "
            "Nhưng khi tính trung bình qua cả 3 seed 42–44, M4 Curriculum lại vươn lên cao nhất ở mức 66,52% ± 0,58%, đạt đỉnh đơn lẻ cao nhất là 67,18% ở seed 43. "
            "Trong khi đó, M3 là công thức ổn định nhất qua các seed với độ lệch chuẩn chỉ 0,16%; còn M6 Focal Probe dù dùng head mặc định "
            "lại đạt HATE F1 trung bình cao nhất toàn bảng là 60,97% ± 0,13% và giữ Macro ROC-AUC vững vàng ở mức 0,8930 trên seed 42."
        ),
    },
    {
        "num": 6,
        "title": "Phân tích F1 từng lớp & Theo đặc điểm bề mặt (Per-Class F1)",
        "time": "7:45 – 9:30 (1 phút 45 giây)",
        "vi": (
            "Vậy câu hỏi quan trọng tiếp theo là: vì sao dù đã thay đổi head, tốc độ học, hàm loss và cả curriculum, Macro-F1 vẫn không thể bứt phá qua ngưỡng 67%? "
            "Biểu đồ phân tách F1 theo từng lớp trên slide giải thích trọn vẹn nguyên nhân.\n\n"
            "Nhìn vào cụm cột bên phải là lớp CLEAN: cả 6 mô hình đều đã gần như bão hòa ở mức 93,4% đến 94,2% F1, không còn nhiều dư địa cải thiện. "
            "Nhìn sang cụm cột bên trái là lớp HATE: lớp này có phản hồi khá tích cực khi áp dụng Focal loss—M6 đẩy HATE F1 lên tới 60,88% trên seed 42 và 60,97% trung bình 3 seed. "
            "Nhưng hãy nhìn vào cụm cột ở giữa là lớp OFFENSIVE: trên tất cả 6 công thức, từ M1 đến M6, F1 của lớp OFFENSIVE đều dậm chân tại chỗ "
            "quanh mức 43,5% đến 45,6%, với tỉ lệ phân loại nhầm lên tới 38–46%.\n\n"
            "Khi nhóm em bóc tách lỗi theo đặc điểm bề mặt câu trên mô hình M3, Macro-F1 rơi xuống mức thấp nhất là 61% trên các bình luận rất dài "
            "(với recall của OFFENSIVE tụt chỉ còn 14%) và giảm mạnh trên các bình luận chứa teencode hoặc viết không dấu. "
            "Ngoài ra, nhóm cũng đã kiểm tra loại bỏ 109 dòng bình luận trùng lặp trong tập test (còn 6.571 câu duy nhất) để chắc chắn kết quả không bị méo—và trần 45% của OFFENSIVE vẫn giữ nguyên. "
            "Điều này khẳng định nút thắt nằm ở quy mô mẫu ít (chỉ 444 mẫu test OFFENSIVE) và tính chủ quan khi gán nhãn, chứ không nằm ở bộ tối ưu."
        ),
    },
    {
        "num": 7,
        "title": "Bẫy mất cân bằng, Hiệu chuẩn & Kiểm định (Accuracy Trap)",
        "time": "9:30 – 11:25 (1 phút 55 giây)",
        "vi": (
            "Từ các ma trận nhầm lẫn chuẩn hóa trên slide, nhóm em rút ra bài học rõ nét nhất của nghiên cứu: sự đối lập giữa Accuracy và Macro-F1, "
            "hay còn gọi là bẫy phân loại mất cân bằng.\n\n"
            "Trên seed 42, mô hình thăm dò M5 (huấn luyện Cross-Entropy kéo dài thêm 15 epoch) đạt Accuracy cao nhất toàn bảng là 87,83% và CLEAN F1 cao nhất 94,15%. "
            "Tuy nhiên, M5 lại có Macro-F1 thấp nhất (65,36%), OFFENSIVE recall tụt xuống chỉ còn 38,1%, và chất lượng xếp hạng ROC-AUC thấp nhất (0,8096). "
            "Điều này chứng minh việc kéo dài huấn luyện Cross-Entropy chỉ đẩy mô hình trôi về phía nhãn đa số CLEAN.\n\n"
            "Ở thái cực ngược lại là M6 (Focal Probe): M6 có Accuracy thấp nhất bảng là 86,33%. Qua kiểm định Exact McNemar, "
            "M6 thấp hơn có ý nghĩa thống kê so với cả M3 (p = 1,6 × 10^-4) và M1 (p = 2,7 × 10^-4)—hai cặp duy nhất vượt qua hiệu chỉnh nghiêm ngặt Holm–Bonferroni. "
            "Nhưng lý do M6 mất Accuracy lại rất đáng giá: nó chỉ giảm nhẹ CLEAN recall từ 95% xuống 92,2%, đổi lại đẩy HATE recall tăng vọt từ 53,8% ở M1 lên 64,7% ở M6, "
            "đồng thời đạt độ hiệu chuẩn xác suất tốt nhất với ECE chỉ 0,068 (so với 0,120 ở M3).\n\n"
            "Ngoài ra, một phát hiện quan trọng khi kiểm tra log huấn luyện của M3 và M4 trên seed 42 là: ở M3, checkpoint tốt nhất được chọn lại chính là cuối Stage 1 (epoch 15, val Macro-F1 0,7089), "
            "còn ở M4 là Stage 1 epoch 1 (val Macro-F1 0,6942). Các giai đoạn Focal hay Curriculum phía sau không thắng được trên tập validation—cho thấy cùng một thành phần "
            "như Focal loss có thể hiệu quả khi đứng riêng như M6 nhưng lại không phát huy khi đặt sau một giai đoạn tiền huấn luyện khác."
        ),
    },
    {
        "num": 8,
        "title": "Chất lượng xếp hạng: Đường cong ROC & PR (Ranking Quality)",
        "time": "11:25 – 12:40 (1 phút 15 giây)",
        "vi": (
            "Trong vận hành kiểm duyệt nội dung thực tế, phân loại nhãn cứng chỉ là một phần. "
            "Các nền tảng thường sắp xếp bình luận theo xác suất rủi ro để kiểm duyệt viên ưu tiên rà soát các nội dung nguy hiểm nhất trước.\n\n"
            "Quan sát đường cong Macro ROC bên trái và Precision–Recall bên phải: mô hình dùng Focal loss M6 đạt Macro ROC-AUC cao nhất trên seed 42 là 0,8930, "
            "trong khi các cấu hình đơn giản 1 giai đoạn như M1 và M2 giữ được độ ổn định rất cao qua 3 seed với AUC trung bình trên 0,90 (0,9064 ở M1 và 0,9026 ở M2); "
            "thậm chí M1 còn dẫn đầu về Macro Average Precision trên seed 42 (0,6599).\n\n"
            "Ngược lại, lịch huấn luyện kéo dài ở M5 lại làm sụt giảm chất lượng xếp hạng xác suất nghiêm trọng nhất, xuống chỉ còn 0,8096 trên seed 42 (và trung bình 3 seed là 0,8524). "
            "Điều này cho thấy phù hợp với nhận định kinh điển của Saito và Rehmsmeier trên dữ liệu mất cân bằng: các công thức đơn giản hoặc dùng Focal loss "
            "bảo toàn thứ tự xếp hạng xác suất an toàn hơn nhiều cho hàng đợi kiểm duyệt có con người tham gia."
        ),
    },
    {
        "num": 9,
        "title": "4 Khuyến nghị thực tiễn (Key Takeaways)",
        "time": "12:40 – 14:00 (1 phút 20 giây)",
        "vi": (
            "Từ 18 lần chạy thực nghiệm có kiểm soát và phân tích thống kê chi tiết, nhóm em rút ra 4 khuyến nghị thực tiễn cho các nhà nghiên cứu và kỹ sư hệ thống:\n\n"
            "Khuyến nghị thứ nhất: Không có bộ tối ưu 'vạn năng'. Khoảng chênh lệch dưới 1 điểm Macro-F1 rất dễ nằm gọn trong khoảng tin cậy ±1,9% của bootstrap và nhiễu giữa các seed, "
            "do đó luôn phải báo cáo phương sai đa seed và kiểm định cặp trước khi khẳng định mô hình mới vượt trội.\n\n"
            "Khuyến nghị thứ hai: Tuyệt đối tránh bẫy Accuracy trên dữ liệu mạng xã hội 83% CLEAN. Việc tối ưu theo Accuracy sẽ vô tình khuyến khích mô hình bỏ qua các bình luận độc hại thiểu số; "
            "hãy đánh giá bằng Macro-F1, F1 từng lớp (nhất là HATE và OFFENSIVE), ECE và đường cong PR/ROC.\n\n"
            "Khuyến nghị thứ ba: Lựa chọn công thức dựa trên mục tiêu vận hành cụ thể. Nếu ưu tiên phân loại tự động cân bằng và ổn định nhất, hãy chọn M4 Curriculum (66,52%) hoặc M3 DLR (độ lệch chuẩn 0,16%). "
            "Nếu ưu tiên hàng đợi kiểm duyệt có người rà soát, cần bắt tối đa phát ngôn thù ghét và xếp hạng rủi ro tốt nhất, M6 Focal Probe là lựa chọn hợp lý nhất (60,97% HATE F1, ECE 0,068).\n\n"
            "Khuyến nghị thứ tư: Hãy chuyển trọng tâm từ tinh chỉnh bộ tối ưu sang cải thiện dữ liệu (data-centric). Để phá vỡ ngưỡng trần 45% của lớp OFFENSIVE, "
            "giải pháp hiệu quả nằm ở gán nhãn theo cụm từ (span-level), khai thác mẫu khó (hard-negative) và kết hợp với bộ luật từ điển chống teencode."
        ),
    },
    {
        "num": 10,
        "title": "Kết luận & Hướng phát triển (Conclusion & Q&A)",
        "time": "14:00 – 15:00 (1 phút 00 giây)",
        "vi": (
            "Để tổng kết, bài báo đã giới thiệu SensitiveAI—một nghiên cứu ablation kiểm soát nghiêm ngặt và xác thực SHA-256 cho 6 công thức tối ưu hóa "
            "trên bài toán phát hiện phát ngôn thù ghét tiếng Việt UIT-ViHSD. Nhóm em chủ đích trình bày minh bạch một kết quả trung tính về Macro-F1 (không phát hiện khác biệt có ý nghĩa thống kê) "
            "cùng với các bằng chứng rõ ràng về sự đánh đổi giữa Accuracy và khả năng bắt lớp thiểu số, qua đó giúp tiết kiệm công sức tinh chỉnh bộ tối ưu không cần thiết.\n\n"
            "Về hướng phát triển tương lai, nhóm đề xuất 3 bước tiếp theo: thứ nhất là mở rộng sang nhiều random seed hơn và thực hiện so sánh có kiểm soát đa backbone "
            "(bao gồm PhoBERT, ViSoBERT và XLM-R) trên chính tập chia SHA-256 này; thứ hai là làm giàu dữ liệu theo hướng giám sát mức span (như bộ ViHOS) "
            "và bổ sung dữ liệu mục tiêu cho lớp OFFENSIVE; và thứ ba là đo đạc có kiểm soát độ trễ suy luận để sẵn sàng triển khai thời gian thực.\n\n"
            "Toàn bộ mã nguồn, 6 file cấu hình, manifest mã băm SHA-256, các dự đoán đã đóng băng và script tái tạo mọi bảng biểu, hình ảnh đều được công khai trên GitHub của nhóm.\n\n"
            "Em xin trân trọng cảm ơn quý thầy cô trong hội đồng và toàn thể quý vị đã lắng nghe. Em rất mong nhận được các câu hỏi trao đổi và góp ý từ quý thầy cô ạ!"
        ),
    },
    {
        "num": 11,
        "title": "Slide Dự phòng 1: Đường cong Validation Loss & Accuracy (Q&A)",
        "time": "Dự phòng Q&A",
        "vi": (
            "Dùng khi thầy cô hỏi về overfitting hoặc hội tụ: Biểu đồ validation cho thấy cơ chế early stopping (patience 3 theo validation Macro-F1) "
            "đã dừng và chọn đúng checkpoint tối ưu trước khi validation loss tăng lên do overfit. Đồng thời giải thích trực quan vì sao Stage 2 và Stage 3 ở M3–M5 "
            "hiếm khi vượt qua điểm validation Macro-F1 của Stage 1 trên seed 42."
        ),
    },
    {
        "num": 12,
        "title": "Slide Dự phòng 2: Tra cứu nhanh số liệu & phương pháp (Q&A)",
        "time": "Dự phòng Q&A",
        "vi": (
            "Slide tổng hợp nhanh 4 ý cốt lõi để đối chiếu trực tiếp khi trả lời hội đồng: (1) Lý do chọn mDeBERTa-v3-base thay vì PhoBERT; "
            "(2) Lý do M3/M4 giữ checkpoint Stage 1 trên seed 42; (3) Nguyên nhân lớp OFFENSIVE chững quanh 45% (đã kiểm tra trên tập lọc 109 mẫu trùng); "
            "và (4) Tóm tắt kiểm định Bootstrap (0/15 cặp có ý nghĩa) & McNemar (p < 0,001, vượt qua hiệu chỉnh Holm–Bonferroni)."
        ),
    },
]

QA_ITEMS_VI = [
    (
        "Câu 1: Tại sao nhóm dùng mDeBERTa-v3-base mà không dùng các mô hình chuyên biệt cho tiếng Việt như PhoBERT, ViSoBERT hay ViHateT5?",
        "Dạ thưa thầy/cô, mục tiêu trọng tâm của bài báo này là cô lập riêng ảnh hưởng của các công thức tối ưu hóa (head, tốc độ học, hàm mất mát, curriculum) "
        "trên cùng một backbone duy nhất để tránh bị nhiễu bởi sự khác biệt về dữ liệu tiền huấn luyện hay tokenizer giữa các mô hình. "
        "Nhóm chọn mDeBERTa-v3-base vì bình luận mạng xã hội Việt Nam chứa rất nhiều từ chêm tiếng Anh (code-mixing) và teencode, đồng thời backbone đa ngôn ngữ này "
        "phục vụ trực tiếp cho hệ thống kiểm duyệt song ngữ Việt–Anh mà nhóm đang mở rộng. "
        "Việc so sánh có kiểm soát giữa PhoBERT, ViSoBERT và XLM-R trên đúng tập chia SHA-256 này là bước tiếp theo nhóm đã nêu rõ trong phần Future Work ạ."
    ),
    (
        "Câu 2: Nếu không có cặp mô hình nào khác biệt Macro-F1 có ý nghĩa thống kê, vậy đóng góp khoa học của bài báo này là gì?",
        "Dạ thưa thầy/cô, trong nghiên cứu thực nghiệm NLP, việc báo cáo kết quả trung tính (null result) dưới quy trình kiểm soát chặt chẽ có giá trị rất lớn. "
        "Nhiều công trình trước đây báo cáo tăng 1–2 điểm Macro-F1 nhờ kiến trúc phức tạp nhưng chỉ chạy trên 1 seed hoặc dùng tập chia khác nhau. "
        "Đóng góp của nhóm là chứng minh trên 18 lần chạy (xác thực SHA-256) rằng mức chênh lệch đó thực chất nằm trong khoảng tin cậy bootstrap (±1,9%) và nhiễu seed. "
        "Bên cạnh đó, bài báo còn có 2 phát hiện khẳng định rất rõ: chứng minh bằng kiểm định thống kê 'bẫy Accuracy' (M5 vs M6, McNemar p < 0,001 vượt qua Holm–Bonferroni) "
        "và chỉ ra nút thắt thực sự nằm ở dữ liệu lớp OFFENSIVE (~45%) chứ không phải ở bộ tối ưu ạ."
    ),
    (
        "Câu 3: Nhóm mới chạy trên 3 seed (42, 43, 44). Liệu 3 seed đã đủ để kết luận về độ ổn định chưa?",
        "Dạ em cảm ơn nhận xét rất xác đáng của thầy/cô. Trên điều kiện phần cứng 1 GPU phổ thông RTX 4060, việc chạy đủ 3 seed cho 6 cấu hình đã tương đương 18 lần fine-tune đầy đủ. "
        "Dù mới 3 seed, kết quả đã đủ chỉ ra hai điều quan trọng: độ lệch chuẩn giữa các seed đều dưới 1% (từ 0,16% đến 0,97%), và thứ hạng mô hình dẫn đầu đã bị đảo ngược giữa seed 42 (M3) và seed 43 (M4). "
        "Nhóm cũng đã ghi nhận rất minh bạch trong mục Limitations rằng mở rộng lên 5–10 seed là cần thiết để ước lượng phương sai huấn luyện chặt chẽ hơn nữa ạ."
    ),
    (
        "Câu 4: Tại sao M3 và M4 lại dừng và lấy checkpoint Stage 1 trên seed 42? Có phải Curriculum Learning không hiệu quả không?",
        "Dạ thưa thầy/cô, trên seed 42, cơ chế early stopping (patience 3 theo validation Macro-F1) đã chọn giữ lại checkpoint ở Stage 1 vì các giai đoạn sau (Focal ở M3 hay các giai đoạn sau ở M4) "
        "tuy làm giảm training loss nhưng lại không vượt qua được điểm validation Macro-F1 của Stage 1 (0,7089 ở M3 và 0,6942 ở M4). "
        "Tuy nhiên, nếu tính trung bình cả 3 seed thì M4 Curriculum vẫn đạt Macro-F1 cao nhất là 66,52% (đạt đỉnh 67,18% ở seed 43). "
        "Do đó, không thể kết luận curriculum vô ích, mà chính xác hơn là nó không mang lại mức vượt trội chắc chắn và có ý nghĩa thống kê ở mọi seed so với các công thức đơn giản hơn ạ."
    ),
    (
        "Câu 5: Vì sao lớp OFFENSIVE chỉ đạt quanh 45% F1 ở mọi mô hình? Theo em làm thế nào để cải thiện lớp này?",
        "Dạ có hai nguyên nhân gốc rễ ạ. Thứ nhất, OFFENSIVE là lớp có ít mẫu nhất trong UIT-ViHSD—chỉ chiếm 6,65% tập test (444 bình luận). "
        "Thứ hai, trong tiếng Việt mạng xã hội, ranh giới giữa lời nói thô tục xã giao (gán nhãn CLEAN), xúc phạm nhẹ (OFFENSIVE) và công kích thù ghét (HATE) rất chủ quan giữa các người gán nhãn. "
        "Để vượt qua trần 45%, việc chỉnh bộ tối ưu gần như không còn tác dụng mà cần giải pháp theo hướng data-centric: thu thập/tăng cường thêm mẫu OFFENSIVE chất lượng cao, "
        "học giám sát mức cụm từ (span-level như bộ ViHOS) và kết hợp với bộ luật từ điển để bắt các biểu thức lách luật ạ."
    ),
    (
        "Câu 6: Giải thích rõ hơn tại sao M5 có Accuracy cao nhất (87,83%) nhưng Macro-F1 lại thấp nhất (65,36%)?",
        "Dạ vì 83,05% tập test ViHSD là nhãn CLEAN ạ. Khi M5 huấn luyện kéo dài thêm 15 epoch ở Stage 1 với Cross-Entropy, mô hình trở nên bảo thủ hơn với các ca ranh giới và dự đoán nhiều mẫu khó về nhãn đa số CLEAN. "
        "Điều này đẩy CLEAN F1 (94,15%) và Accuracy tổng thể lên cao nhất (87,83%), nhưng đồng thời làm tụt OFFENSIVE recall xuống chỉ còn 38,1% và ROC-AUC xuống thấp nhất (0,8096), kéo Macro-F1 xuống 65,36%. "
        "Đây chính là lý do bài báo cảnh báo không nên dùng Accuracy làm tiêu chí chọn mô hình trên dữ liệu mất cân bằng ạ."
    ),
    (
        "Câu 7: Bộ dữ liệu ViHSD nổi tiếng là có nhiều bình luận trùng lặp. Các mẫu trùng lặp trong tập test có làm sai lệch kết quả đánh giá không?",
        "Dạ em cảm ơn câu hỏi rất sát của thầy/cô—nhóm đã kiểm tra kỹ vấn đề này trong bài ạ! "
        "Cụ thể, trong 6.680 dòng của tập test có 109 dòng trùng lặp, còn lại 6.571 văn bản duy nhất. Nhóm giữ nguyên tập test gốc để đảm bảo so sánh công bằng với các nghiên cứu trước, "
        "đồng thời chạy đánh giá lại toàn bộ 6 mô hình trên tập đã lọc sạch trùng lặp (duplicate-free): kết quả cho thấy toàn bộ thứ hạng mô hình, dải Macro-F1 hẹp và trần ~45% của OFFENSIVE đều hoàn toàn giữ nguyên, không bị sai lệch ạ."
    ),
    (
        "Câu 8: Các mô hình transformer này xử lý teencode, bỏ dấu hoặc biến đổi ký tự tiếng Việt thế nào?",
        "Dạ tokenizer SentencePiece của mDeBERTa-v3 xử lý khá tốt các từ lóng và teencode phổ biến có xuất hiện trong tập train, "
        "nhưng khi nhóm phân tích theo đặc điểm bề mặt trên M3 thì điểm số vẫn giảm rõ trên các câu teencode, câu không dấu hoặc bình luận rất dài (recall OFFENSIVE chỉ còn 14%). "
        "Chính từ hạn chế này mà trong hệ thống SensitiveAI mở rộng sau bài báo, nhóm đã kết hợp thêm một bộ luật từ điển (rule engine) có 4 góc nhìn chuẩn hóa chống lách luật "
        "(không dấu, leet, thu gọn ký tự lặp, bỏ ký tự ngăn cách) để bổ trợ cho transformer ạ."
    ),
    (
        "Câu 9: Custom multi-view pooling head ở M2–M5 có làm tăng nhiều chi phí tính toán hay độ trễ không? Có triển khai real-time được không?",
        "Dạ trong phạm vi bài báo này nhóm tập trung vào đánh giá kiểm soát chất lượng phân loại và xếp hạng trên 1 GPU RTX 4060, và đã ghi rõ trong phần Limitations rằng một thí nghiệm đo độ trễ riêng giữa các loại head là hướng mở rộng tiếp theo. "
        "Về mặt kiến trúc, lớp pooling và fusion MLP (2304 -> 512 -> 3) chỉ thêm một lượng tham số rất nhỏ so với 12 tầng encoder của mDeBERTa-v3-base; "
        "trong các thử nghiệm suy luận theo batch thực tế của nhóm trên GPU RTX 4060, mô hình chỉ tốn khoảng 4–5 mili-giây cho mỗi bình luận, hoàn toàn đáp ứng yêu cầu thời gian thực ạ."
    ),
    (
        "Câu 10: Nếu ngày mai triển khai thực tế cho một mạng xã hội Việt Nam, em sẽ chọn mô hình nào trong 6 mô hình M1–M6?",
        "Dạ sẽ tùy vào quy trình kiểm duyệt của nền tảng ạ. Nếu nền tảng cần lọc tự động cân bằng tổng thể và ít biến động nhất thì em chọn M3 DLR 2-Stage (Macro-F1 66,32% với độ lệch chuẩn thấp nhất 0,16%) hoặc M4 Curriculum (66,52%). "
        "Còn nếu nền tảng vận hành theo mô hình bán tự động (có kiểm duyệt viên rà soát hàng đợi), ưu tiên không bỏ sót phát ngôn thù ghét HATE, hiệu chuẩn xác suất tốt nhất (ECE 0,068) và xếp hạng rủi ro tốt nhất thì em chọn M6 Focal Probe, "
        "vì nó đạt HATE F1 cao nhất (60,97%), ROC-AUC dẫn đầu (0,8930) mà kiến trúc lại đơn giản, dễ triển khai nhất ạ."
    ),
    (
        "Câu 11 (Hỏi từ Abstract): Trong Abstract có so sánh ngầm với các mô hình khác — kết quả 0.6638–0.6718 của nhóm đứng ở đâu so với SOTA trên UIT-ViHSD như PhoBERT, PhoBERT-CNN hay ViSoBERT?",
        "Dạ thưa thầy/cô, trong bài báo (Bảng so sánh ngoài) nhóm có đối chiếu với các công bố trước trên UIT-ViHSD: baseline gốc của bộ dữ liệu đạt 62,69%, XLM-R đạt 63,68%, mBERT đạt 64,20%, PhoBERT đạt 66,07% và viBERT4news đạt 66,43%. "
        "Như vậy kết quả của nhóm (M3 seed 42 đạt 66,38%, M4 trung bình 3 seed 66,52%, đỉnh 67,18%) vượt qua các mô hình đa ngôn ngữ và ngang tầm PhoBERT / viBERT4news chỉ bằng một encoder mDeBERTa-v3-base. "
        "Tuy nhiên vẫn thấp hơn một chút so với các hệ thống chuyên biệt tiếng Việt mạng xã hội như ViSoBERT (68,77%) hay PhoBERT-CNN có tăng cường dữ liệu (67,46%)—và nhóm cũng ghi chú rõ các số liệu ngoài khác tập chia/tiền xử lý nên chỉ mang tính tham khảo ạ."
    ),
    (
        "Câu 12 (Hỏi từ Abstract): Abstract phê bình các bài trước hay 'gộp nhiều quyết định thiết kế vào 1 con số', vậy tại sao 6 hệ thống của nhóm không tách thử từng yếu tố lẻ (2^5 tổ hợp) mà lại đóng gói thành 6 công thức (recipes)?",
        "Dạ câu hỏi này rất sắc sảo ạ! Một phép thử toàn phần (full factorial) trên 5 yếu tố thiết kế sẽ cần tới 32 cấu hình nhân 3 seed = 96 lần chạy, vượt quá ngân sách GPU đơn lẻ. "
        "Vì vậy, nhóm thiết kế chuỗi 6 công thức có chủ đích: M1 -> M2 tách riêng đúng 1 yếu tố là custom multi-view head (+0,30%); M2 -> M3 kiểm tra tổ hợp DLR + 2 giai đoạn + ngưỡng; M3 -> M4 thay bằng curriculum 3 giai đoạn; "
        "còn M5 và M6 là 2 đầu dò tách đơn lẻ (single-component probe)—M5 chỉ kéo dài thêm Stage 1, và M6 chỉ áp Focal loss lên head mặc định của M1—giúp cô lập tác động của Focal loss và thời gian huấn luyện một cách tiết kiệm chi phí nhất ạ."
    ),
    (
        "Câu 13 (Hỏi từ Abstract): Abstract ghi M4 là 'three-stage curriculum' đạt trung bình cao nhất 0.6652 ± 0.0058. Nhóm chia dữ liệu dễ–vừa–khó thành 3 giai đoạn như thế nào khi ViHSD không có nhãn độ khó?",
        "Dạ thưa thầy/cô, điểm đặc biệt của M4 trong bài báo là nhóm không sắp xếp độ khó theo từng câu, mà dùng **Concept Curriculum 3 giai đoạn** trên toàn bộ tập dữ liệu ở mỗi giai đoạn: "
        "Stage 1 biến bài toán thành nhị phân 'OFFENSIVE so với phần còn lại'; Stage 2 chuyển sang nhị phân 'HATE so với phần còn lại'; và Stage 3 mới quay lại phân loại 3 lớp đầy đủ với trọng số lớp HATE:OFFENSIVE:CLEAN là 3:2:1. "
        "Cách này giữ nguyên head 3 đầu ra suốt quá trình học, chỉ đọc lại các logit để định hình biểu diễn từ khái niệm đơn giản trước khi phân tách cả 3 nhãn ạ."
    ),
    (
        "Câu 14 (Hỏi từ Abstract): Tại sao trong Abstract nói M4 Curriculum cao nhất qua 3 seed (0.6652 ± 0.0058, đỉnh 0.6718 ở seed 43), còn trên seed 42 thì M3 lại cao nhất (0.6638)? Có phải Curriculum nhạy với random seed không?",
        "Dạ đúng như thầy/cô nhận xét ạ—chính sự đảo thứ hạng giữa seed 42 (M3 thắng: 66,38% so với 65,90% của M4) và seed 43 (M4 vọt lên 67,18%) là bằng chứng rõ nhất cho kết luận của bài báo! "
        "Do biên độ chênh lệch giữa các công thức chỉ khoảng 0,5 đến 0,8 điểm (nhỏ hơn cả độ rộng khoảng tin cậy bootstrap ±1,9%), việc mô hình nào đứng hạng 1 ở một lần chạy đơn lẻ phụ thuộc rất nhiều vào ngẫu nhiên của seed khởi tạo. "
        "Đây cũng là lý do nhóm nhấn mạnh không nên kết luận 'M3 tốt nhất' hay 'M4 tốt nhất' chỉ từ 1 seed duy nhất ạ."
    ),
    (
        "Câu 15 (Hỏi từ Abstract): Abstract nhắc tới cả 'paired bootstrap' và 'seeds 42–44'. Nhóm chạy paired bootstrap trên 3 seed hay trên các mẫu của tập test?",
        "Dạ hai phép đo này trả lời hai nguồn biến động khác nhau ạ: "
        "Thứ nhất, **Paired Bootstrap 10.000 lần** được chạy trên 6.680 bình luận của tập test (trên cùng seed 42) để đo **sai số lấy mẫu (sampling noise)** của tập đánh giá, cho ra khoảng tin cậy ±1,9% và kiểm định p-value cho từng cặp (0/15 cặp có ý nghĩa). "
        "Thứ hai, lặp lại trên **3 random seed (42, 43, 44)** đo **phương sai huấn luyện (training variance)** giữa các lần khởi tạo, cho độ lệch chuẩn dưới 1% (0,16%–0,97%). "
        "Kết hợp cả hai cho thấy cả phương sai huấn luyện lẫn khoảng cách giữa các công thức đều nằm gọn trong sai số lấy mẫu của tập test ạ."
    ),
    (
        "Câu 16 (Hỏi từ Abstract & Keywords): Tại sao trong Keywords có thêm cụm 'sensitive speech detection' bên cạnh 'hate speech detection'? Khái niệm này có khác gì nhau không?",
        "Dạ thưa thầy/cô, trong bối cảnh kiểm duyệt nội dung thực tế tại Việt Nam, hệ thống không chỉ chặn riêng các phát ngôn thù ghét nghiêm trọng (HATE—nhắm công kích nhóm đối tượng được bảo vệ) mà còn phải nhận diện các phát ngôn nhạy cảm/xúc phạm mức độ nhẹ hơn (OFFENSIVE—thô tục, công kích cá nhân nhưng không mang tính thù ghét nhóm). "
        "Vì vậy, bên cạnh thuật ngữ học thuật chuẩn là *hate speech detection*, nhóm bổ sung từ khóa *sensitive speech detection* để phản ánh đúng phạm vi bài toán phân loại 3 mức độ (CLEAN / OFFENSIVE / HATE) và gắn kết với tên hệ thống kiểm duyệt SensitiveAI của nhóm ạ."
    ),
]

POLITE_PHRASES_VI = [
    ("Khi cần 2–3 giây suy nghĩ", "Dạ em cảm ơn câu hỏi rất hay của thầy/cô. Em xin phép trả lời dựa trên kết quả thực nghiệm của nhóm như sau ạ..."),
    ("Khi nghe chưa rõ ý câu hỏi", "Dạ thưa thầy/cô, thầy/cô có thể nói rõ lại giúp em vế sau của câu hỏi để em trả lời đúng trọng tâm được không ạ?"),
    ("Khi thầy/cô góp ý hướng mở rộng hay (ngoài phạm vi bài)", "Dạ đây là một góp ý rất giá trị ạ. Trong phạm vi bài báo hiện tại nhóm chưa kịp thử nghiệm hướng này, nhóm xin phép tiếp thu và đưa vào hướng phát triển tiếp theo ạ."),
    ("Khi kết thúc câu trả lời", "Dạ trên đây là phần trả lời của em, không biết đã giải đáp được câu hỏi của thầy/cô chưa ạ? Em xin cảm ơn thầy/cô!"),
]

# Build Word Doc
doc = Document()
for sec in doc.sections:
    sec.top_margin = Inches(0.75)
    sec.bottom_margin = Inches(0.75)
    sec.left_margin = Inches(0.8)
    sec.right_margin = Inches(0.8)

normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11.5)
normal.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

NAVY_HEX = "0F2240"


def set_cell_shading(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p_title.add_run("KỊCH BẢN THUYẾT TRÌNH & Q&A TIẾNG VIỆT (~15 PHÚT) — ICEIR 2026")
r.bold = True
r.font.size = Pt(17)
r.font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

p_sub = doc.add_paragraph()
p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = p_sub.add_run(
    "SensitiveAI: An Ablation Study of Optimization Recipes for Vietnamese Hate Speech Detection\n"
    "Tác giả: Phạm Khả Vy, TS. Cao Hồng Nga* (Trường Đại học FPT, phân hiệu Cần Thơ)\n"
    "Thời lượng: ~15 phút Thuyết trình chi tiết + Q&A"
)
r2.font.size = Pt(10.5)
r2.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

h1 = doc.add_heading("1. Phân bổ thời gian chuẩn 15 phút", level=1)
h1.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

ttbl = doc.add_table(rows=1, cols=3)
ttbl.style = "Table Grid"
for i, txt in enumerate(["Slide", "Nội dung chính", "Thời lượng"]):
    ttbl.rows[0].cells[i].text = txt
    set_cell_shading(ttbl.rows[0].cells[i], NAVY_HEX)
    p = ttbl.rows[0].cells[i].paragraphs[0]
    p.runs[0].bold = True
    p.runs[0].font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    p.runs[0].font.size = Pt(10.5)

for item in SLIDE_SCRIPTS_VI[:10]:
    row = ttbl.add_row().cells
    row[0].text = f"Slide {item['num']}"
    row[1].text = item["title"]
    row[2].text = item["time"]
    for c in row:
        c.paragraphs[0].runs[0].font.size = Pt(10.5)

doc.add_page_break()
h2 = doc.add_heading("2. Kịch bản nói chi tiết từng Slide (~15 phút)", level=1)
h2.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

for item in SLIDE_SCRIPTS_VI:
    h = doc.add_heading(f"Slide {item['num']}: {item['title']}   [{item['time']}]", level=2)
    h.runs[0].font.color.rgb = RGBColor(0x0B, 0x7A, 0x8A)
    for para in item["vi"].split("\n\n"):
        p = doc.add_paragraph(para)
        p.paragraph_format.space_after = Pt(6)

doc.add_page_break()
h3 = doc.add_heading("3. Bộ 10 câu hỏi dự kiến từ Hội đồng & Gợi ý trả lời (Q&A)", level=1)
h3.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

for q, a in QA_ITEMS_VI:
    pq = doc.add_paragraph()
    pq.paragraph_format.space_before = Pt(8)
    pq.paragraph_format.space_after = Pt(3)
    rq = pq.add_run(q)
    rq.bold = True
    rq.font.size = Pt(11.5)
    rq.font.color.rgb = RGBColor(0x0B, 0x7A, 0x8A)

    pa = doc.add_paragraph()
    pa.paragraph_format.space_after = Pt(6)
    r1 = pa.add_run("Gợi ý trả lời: ")
    r1.bold = True
    pa.add_run(a)

h4 = doc.add_heading("4. Mẫu câu ứng xử lịch sự trước Hội đồng", level=1)
h4.runs[0].font.color.rgb = RGBColor(0x0F, 0x22, 0x40)

for ctx, phrase in POLITE_PHRASES_VI:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run(f"• {ctx}: ")
    r1.bold = True
    p.add_run(f'"{phrase}"')

doc.save(str(DOCX_PATH))
total_vi_words = sum(len(s["vi"].split()) for s in SLIDE_SCRIPTS_VI[:10])
print(f"Saved 15-min Vietnamese Word script to {DOCX_PATH} ({total_vi_words} words, ~{total_vi_words/180:.1f}-{total_vi_words/160:.1f} min)")
