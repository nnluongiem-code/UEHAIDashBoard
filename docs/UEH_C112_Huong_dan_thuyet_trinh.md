# Hướng dẫn giải thích và thuyết trình 20 phút
## Dự án C1.1.2 – Dashboard Quỹ đạo Tiến trình Học tập UEH

File đi kèm: `UEH_C112_Project_Overview_EN-VI.pptx` (16 slide, song ngữ Anh – Việt)

> **Lưu ý trước khi trình bày:** mọi con số trong bộ slide đều tính trên **dữ liệu mô phỏng**, chưa phải dữ liệu sinh viên thật của UEH. Hãy nói rõ điều này ở đầu buổi và khi trình bày các con số.

---

## Phần 1. Hiểu nhanh dự án trong 5 phút đọc

### Dự án làm gì?

Dự án xây dựng một **hệ thống AI dự báo tiến trình học tập** của từng sinh viên ngay trong học kỳ đang diễn ra. Mục tiêu là giúp cố vấn học tập biết **sớm** sinh viên nào đang gặp khó khăn, để hỗ trợ khi vẫn còn kịp, thay vì phát hiện khi điểm đã khóa.

### Nó không làm gì?

- **Không tự ra quyết định học vụ.** Hệ thống chỉ gợi ý và chuyển ca cho người phụ trách xem xét.
- **Không gắn nhãn cố định** như "sinh viên yếu" hay "at-risk". Trạng thái thay đổi theo từng thời điểm.
- **Không suy luận cảm xúc hay sức khỏe tinh thần** từ dữ liệu LMS.

### Hệ thống dự báo những gì?

| Cấp độ | Dự báo |
|---|---|
| Từng học phần | Xác suất hoàn thành, xác suất đạt, điểm cuối kỳ kèm khoảng dự báo |
| Cả học kỳ | Tín chỉ dự kiến đạt, GPA dự kiến, xác suất hoàn thành kế hoạch, nguy cơ cảnh báo học vụ |

### Sinh viên được xếp vào 6 trạng thái quỹ đạo

1. **Đúng tiến độ** – khả năng hoàn thành kế hoạch cao.
2. **Đang cải thiện** – xác suất tăng hoặc khoảng cách tín chỉ giảm.
3. **Ổn định nhưng mong manh** – còn đúng hướng nhưng biên an toàn thấp.
4. **Lệch khỏi mục tiêu** – khoảng cách đến mục tiêu đang tăng.
5. **Theo kế hoạch điều chỉnh** – phù hợp kế hoạch cá nhân đã được duyệt.
6. **Chưa đủ dữ liệu** – không đủ bằng chứng để đánh giá đáng tin cậy.

### Khi nào hệ thống cập nhật?

- **4 mốc cố định:** tuần 4, sau giữa kỳ, tuần 10, trước thi cuối kỳ.
- **Thêm khi có sự kiện:** vắng học liên tiếp, thiếu bài bắt buộc, điểm giảm mạnh, đăng ký chưa hoàn tất, dữ liệu mâu thuẫn.

### Kết quả chính (dữ liệu mô phỏng)

- Dự báo hoàn thành kế hoạch học kỳ: **AUC 0,90** (so với 0,77 nếu chỉ dùng GPA tích lũy).
- Nhóm được xếp "Đúng tiến độ": **97%** thực sự hoàn thành kế hoạch. Nhóm "Lệch khỏi mục tiêu": chỉ **20%**.
- Sinh viên có sự kiện: **47%** hoàn thành kế hoạch, so với **82%** ở nhóm không có sự kiện.
- Cảnh báo theo sự kiện đến sớm hơn mốc cố định kế tiếp khoảng **1,8 tuần**.

### Sản phẩm đã có

- Dashboard chạy trên trình duyệt (`dist/ueh-trajectory-mvp.html`), gồm tổng quan, tab cảnh báo, danh sách xem xét, chi tiết sinh viên và trang kiểm định mô hình.
- Mã nguồn và quy trình huấn luyện đầy đủ.
- Bộ slide này.

---

## Phần 2. Giải thích từng slide

Thời lượng ghi bên cạnh là gợi ý, tổng cộng khoảng 20 phút.

### Slide 1 – Trang bìa (1 phút)
**Nội dung:** tên dự án, đơn vị, thời gian 06/2026 – 03/2027. Bên phải là biểu đồ quỹ đạo của một sinh viên mẫu: đúng tiến độ đến tuần 10, sau đó lệch khỏi mục tiêu, có sự kiện vắng học ở tuần 11.
**Cách nói:** "Hôm nay tôi trình bày một hệ thống giúp cố vấn nhìn thấy quỹ đạo học tập của sinh viên trong học kỳ, thay vì chỉ nhìn điểm cuối kỳ."

### Slide 2 – Vì sao cần dự án (1,5 phút)
**Nội dung:** vấn đề là cố vấn thường biết khó khăn quá muộn. Ba mục tiêu: dự báo, theo dõi quỹ đạo, hỗ trợ cố vấn.
**Điểm nhấn:** hộp cam "Hỗ trợ ra quyết định, không tự động quyết định học vụ".

### Slide 3 – Thế nào là tiến trình học tập thành công (1 phút)
**Nội dung:** năm yếu tố của một quỹ đạo thành công (kết quả học tập, tín chỉ có chất lượng, tiến độ hợp kế hoạch, hướng tới mục tiêu, tự chủ).
**Điểm nhấn:** hai nguyên tắc ở cuối. Chuyên cần, nộp bài chỉ là tín hiệu dự báo, không tự chứng minh thành công. Bảo lưu, giảm tải, trao đổi được duyệt không bị coi là thất bại.

### Slide 4 – Phạm vi MVP (1 phút)
**Nội dung:** ba chiều đo lường: kết quả học phần, đà học tập, hoàn thành kế hoạch. Bên phải liệt kê những việc **chưa làm**: dự báo bỏ học dài hạn, well-being từ LMS, mô hình nhân quả, LLM tính điểm rủi ro.
**Cách nói:** "Chúng tôi cố ý không làm những thứ dữ liệu chưa đủ tin cậy."

### Slide 5 – Kiến trúc mô hình (2 phút)
**Nội dung:** sơ đồ đi từ dữ liệu snapshot, qua cổng chất lượng dữ liệu Q1, đến các mô hình M1 (hoàn thành học phần), M2 (đạt học phần), M3 (điểm cuối kỳ). Các kết quả này gộp thành tín chỉ kỳ vọng, rồi đi tới M4 (hoàn thành kế hoạch), R1 (học vụ) và R2 (trạng thái quỹ đạo).
**Cách giải thích đơn giản:**
- *Xác suất đạt học phần = xác suất hoàn thành × xác suất đạt nếu đã hoàn thành.*
- *Tín chỉ kỳ vọng = tổng (số tín chỉ × xác suất đạt) của các học phần.*
- *Khoảng cách tiến độ = kế hoạch − tín chỉ kỳ vọng.*
**Lưu ý:** M1–M4 là mô hình học máy (CatBoost). R1, R2 là quy tắc cố định, đọc được và kiểm tra được.

### Slide 6 – Bảy khối của hệ thống (1,5 phút)
**Nội dung:** bảng tóm tắt từng khối: đầu ra, phương pháp. Dòng cuối nhấn mạnh: mã sinh viên và mã lớp không bao giờ là biến đầu vào.
**Cách nói:** nhấn vào cột "Phương pháp" để người nghe hiểu đây là các kỹ thuật đã được kiểm chứng, không phải "hộp đen".

### Slide 7 – Dữ liệu và các snapshot (1,5 phút)
**Nội dung:** trục thời gian với bốn mốc cố định (●) và các snapshot sự kiện (◆) ở tuần 6, 9, 11, 12. Phía dưới là năm nhóm dữ liệu: định danh, lịch sử học tập, học kỳ hiện tại, chuyên cần và LMS, chất lượng dữ liệu.
**Điểm nhấn:** snapshot sự kiện chỉ được tạo khi xuất hiện một điều kiện quan trọng **mới**, để không báo trùng mỗi tuần.

### Slide 8 – Quy trình huấn luyện (2 phút)
**Nội dung:** dữ liệu chia theo thời gian: 2023.1–2025.1 để huấn luyện, 2025.2 để hiệu chỉnh, 2026.1 để kiểm định, 2026.2 để dự báo thật.
**Bốn bước:**
1. **Chia theo thời gian**, không chia ngẫu nhiên, để tránh "nhìn trước" dữ liệu tương lai.
2. **Stacking out-of-fold:** dự báo M1–M3 đưa vào M4 được tạo bằng cách chia sinh viên thành 3 nhóm, để M4 không học từ dự báo "đẹp giả".
3. **Hiệu chỉnh có kiểm soát:** chỉ giữ bước hiệu chỉnh xác suất khi nó thực sự tốt hơn.
4. **Khoảng conformal:** nới khoảng điểm để đúng 80% điểm thực nằm trong khoảng dự báo.
**Cách nói:** "Mô hình được kiểm định trên một học kỳ nó chưa từng thấy."

### Slide 9 – Kết quả kiểm định (2 phút)
**Nội dung:** bốn chỉ số lớn: AUC M4 0,90; AUC M2 0,94; độ phủ khoảng 80% của M3 là 80,4%; AUC R1 0,99. Biểu đồ cột cho thấy AUC theo từng snapshot, tăng dần từ tuần 4 đến trước thi (0,88 → 0,91), so với 0,77 nếu chỉ dùng GPA.
**Cách nói:** "Dự báo tốt hơn khi có thêm bằng chứng trong học kỳ." Nhắc lại đây là dữ liệu mô phỏng.
**Nếu được hỏi về độ hiệu chỉnh:** ECE của M4 trên kỳ kiểm định là 0,047, cao hơn mức 0,024 khi chưa hiệu chỉnh. Đây là sự dịch chuyển giữa các học kỳ, nên cần hiệu chỉnh lại mỗi kỳ với dữ liệu thật.

### Slide 10 – Sáu trạng thái quỹ đạo (1,5 phút)
**Nội dung:** bên trái là sáu trạng thái, mỗi trạng thái có màu, biểu tượng và nhãn chữ. Bên phải là biểu đồ: trong học kỳ kiểm định, tỷ lệ thực tế hoàn thành kế hoạch là 97% cho "Đúng tiến độ", 86% cho "Theo kế hoạch điều chỉnh", 70% cho "Ổn định nhưng mong manh", 46% cho "Đang cải thiện", 20% cho "Lệch khỏi mục tiêu".
**Điểm nhấn:** trạng thái có ý nghĩa thực: nhóm "Lệch" thực sự có tỷ lệ thất bại cao.
**Lưu ý:** ngưỡng là giá trị khởi điểm, cần điều chỉnh theo năng lực xử lý của cố vấn.

### Slide 11 – Cảnh báo sớm cho người quản lý (1,5 phút)
**Nội dung:** ba cột:
- **Sự kiện kích hoạt:** vắng liên tiếp, thiếu bài bắt buộc, điểm giảm, đăng ký chưa xong, dữ liệu mâu thuẫn.
- **Phạm vi cảnh báo:** sinh viên, chương trình, học phần, dữ liệu, quá hạn xem xét.
- **Số liệu:** 27% sinh viên có ít nhất một sự kiện; 47% so với 82% hoàn thành kế hoạch; sớm 1,8 tuần.
**Điểm nhấn:** sự kiện chỉ thành cảnh báo khi dự báo cũng xấu đi. Nếu không, nó chỉ hiện trong chi tiết sinh viên, để người quản lý không bị ngập cảnh báo.

### Slide 12 – Giao diện dashboard (1 phút)
**Nội dung:** ba ảnh chụp màn hình: tổng quan, cảnh báo, chi tiết sinh viên. Bốn điểm nổi bật: xem theo các mốc và "Mới nhất", danh sách ưu tiên, thẻ mô hình, giao diện sáng/tối và chạy tốt trên điện thoại.
**Gợi ý:** nếu có thể, mở trực tiếp file HTML để demo thay vì chỉ chiếu ảnh. Demo chỉ mất khoảng 1 phút.

### Slide 13 – Đầu ra của hệ thống (1 phút)
**Nội dung:** bên trái là một bản ghi JSON thật theo đúng định dạng mục 11 của đặc tả. Bên phải là bốn đầu ra: `predictions_course.jsonl`, `alerts.json`, `metrics.json`, thư mục `dashboard/`.
**Cách nói:** "Đầu ra là dữ liệu có cấu trúc, nên có thể nối vào hệ thống của trường hoặc gửi email sau này."

### Slide 14 – Quản trị AI có trách nhiệm (1 phút)
**Nội dung:** sáu nguyên tắc: con người quyết định, không gắn nhãn cố định, công bằng với lộ trình được duyệt, giải thích được, bảo vệ quyền riêng tư, rà soát công bằng.
**Điểm nhấn:** các nguyên tắc này không chỉ là lời hứa; chúng được mã hóa thành quy tắc và có kiểm thử tự động.

### Slide 15 – Giới hạn và lộ trình triển khai (1,5 phút)
**Bên trái – giới hạn hiện tại:**
- Mới chỉ có dữ liệu mô phỏng.
- Quy tắc học vụ dựa trên khung Thông tư 08/2021, cần đối chiếu quy chế UEH.
- Hiệu chỉnh M4 thay đổi giữa các kỳ.
- Khoảng GPA còn hẹp hơn thực tế (71% so với 80%).
- Trạng thái xem xét hiện lưu trên trình duyệt.

**Bên phải – bước tiếp theo:**
1. Ký thỏa thuận dữ liệu, lấy dữ liệu SIS, LMS, chuyên cần.
2. Xác nhận ngưỡng đạt, thang điểm, quy tắc học vụ.
3. Huấn luyện lại, chỉnh ngưỡng theo năng lực cố vấn.
4. API ca hỗ trợ dùng chung, dữ liệu hằng tuần, bản tin email.
5. Thí điểm với cố vấn, rồi rà soát công bằng.

### Slide 16 – Cảm ơn (0,5 phút)
**Nội dung:** lời cảm ơn, địa chỉ dashboard và mã nguồn, ba số liệu tóm tắt: 674 sinh viên được dự báo, AUC 0,90, sớm 1,8 tuần.
**Cách nói:** kết thúc bằng câu hỏi: "Quý thầy cô muốn thí điểm với nhóm nào trước?"

---

## Phần 3. Kịch bản thời gian 20 phút

| Thời gian | Slide | Nội dung chính |
|---|---|---|
| 0:00 – 1:00 | 1 | Mở đầu, nêu rõ dữ liệu mô phỏng |
| 1:00 – 2:30 | 2 | Vấn đề và mục tiêu |
| 2:30 – 3:30 | 3 | Định nghĩa thành công |
| 3:30 – 4:00 | 4 | Phạm vi MVP |
| 4:00 – 6:00 | 5 | Kiến trúc mô hình |
| 6:00 – 7:30 | 6 | Bảy khối |
| 7:30 – 9:00 | 7 | Dữ liệu và snapshot |
| 9:00 – 11:00 | 8 | Huấn luyện |
| 11:00 – 13:00 | 9 | Kết quả kiểm định |
| 13:00 – 14:30 | 10 | Sáu trạng thái |
| 14:30 – 16:00 | 11 | Cảnh báo sớm |
| 16:00 – 17:00 | 12 | Dashboard (có thể demo) |
| 17:00 – 18:00 | 13 | Đầu ra |
| 18:00 – 19:00 | 14 | Quản trị AI |
| 19:00 – 19:30 | 15 | Giới hạn và bước tiếp theo |
| 19:30 – 20:00 | 16 | Cảm ơn, mở câu hỏi |

**Mẹo:**
- Dành khoảng 5 phút cho hỏi đáp; nếu hết giờ, bỏ bớt slide 4 và 14 (đã có trong tài liệu này).
- Slide 9 và 10 là hai slide có số liệu nhiều nhất. Nếu cần rút gọn, chỉ nói bốn số lớn của slide 9 và năm con số của slide 10.
- Ghi chú thuyết trình (speaker notes) đã có sẵn trong từng slide, song ngữ, có thể đọc thêm trong chế độ Presenter View.

---

## Phần 4. Câu hỏi thường gặp

**Hỏi: Dữ liệu này có phải của sinh viên thật không?**
Không. Toàn bộ là dữ liệu mô phỏng được tạo theo đúng cấu trúc dữ liệu trong đặc tả. Mục tiêu là chứng minh quy trình chạy trọn vẹn. Các con số phải được tính lại trên dữ liệu UEH thật.

**Hỏi: Hệ thống có thay thế cố vấn không?**
Không. Hệ thống chỉ chuyển ca cho người phụ trách xem xét. Mọi quyết định học vụ vẫn do con người đưa ra.

**Hỏi: Có phân biệt đối xử không?**
Hệ thống có kiểm tra công bằng theo chương trình. Nếu chênh lệch giữa dự báo và thực tế vượt 5 điểm phần trăm, chương trình đó được đánh dấu để rà soát. Các trường hợp được duyệt như bảo lưu, giảm tải không bị tính là bất lợi.

**Hỏi: Mô hình có chính xác không?**
AUC 0,90 là khá tốt trên dữ liệu mô phỏng, nhưng độ chính xác trên dữ liệu thật sẽ khác. Vì vậy cần kiểm định lại và hiệu chỉnh lại mỗi học kỳ.

**Hỏi: Tại sao không dùng LLM để dự báo?**
Dữ liệu dạng bảng với nhiều biến số phù hợp hơn với mô hình cây như CatBoost; mô hình này cũng dễ giải thích và kiểm tra hơn. LLM chưa nằm trong phạm vi MVP.

**Hỏi: Dữ liệu LMS có được dùng để đánh giá cảm xúc không?**
Không. Hệ thống chỉ dùng hoạt động LMS bắt buộc, và chỉ ở học phần thiết kế để dùng LMS.

**Hỏi: Khi nào có thể triển khai?**
Sau khi ký thỏa thuận dữ liệu, xác nhận quy tắc học vụ với Ban Đào tạo, và thí điểm với một nhóm cố vấn. Thời gian cụ thể phụ thuộc các bước này.

---

## Phần 5. Lưu ý trung thực khi trình bày

- Nói rõ **dữ liệu mô phỏng** ở đầu, và nhắc lại khi trình bày con số.
- Không nói hệ thống "chính xác 90%". Nên nói "AUC 0,90 trên dữ liệu mô phỏng".
- Thừa nhận giới hạn ở slide 15 thay vì để người nghe tự phát hiện.
- Quy tắc học vụ và ngưỡng đạt điểm là **giả định cần xác nhận**, không phải quy định chính thức.
