# Workshop — Mổ App AI Thật

**Thời gian:** 35-45 phút  
**Hình thức:** cá nhân trước, chia sẻ theo nhóm sau  
**Output:** finding note + sketch `as-is / to-be`

Mục tiêu không phải chấm "UI đẹp hay xấu". Mục tiêu là dùng sản phẩm thật như một bài needfinding: tìm chỗ product gãy trong workflow thật, rồi viết finding đó thành quyết định product.

## 1. Chọn một sản phẩm để dùng thử

| Sản phẩm | AI feature | Cách truy cập |
|---|---|---|
| **MoMo — Moni** | Trợ thủ tài chính cá nhân & Trợ lý cá nhân (đặt vé, mua sắm) qua Chatbot | App MoMo |

## 2. Dùng thử: promise vs reality

Ghi nhanh:

- **Product hứa gì?** Trở thành một siêu trợ lý AI giúp người dùng từ quản lý chi tiêu cá nhân đến thực hiện các dịch vụ đời sống (đặt vé xem phim) chỉ qua hội thoại.
- **User nào được hứa sẽ được giúp?** Người dùng MoMo muốn tiết kiệm thời gian điều hướng app, thích dùng ngôn ngữ tự nhiên để truy vấn thông tin và ra quyết định.
- **Bạn kỳ vọng AI làm được task nào?** (1) Tự phân loại giao dịch tài chính; (2) Trích xuất ý định (intent) đa tầng như tìm rạp phim theo tên phim + vị trí + lịch chiếu.
- **Khi dùng thật, điểm gãy xuất hiện ở đâu?** 
  - Gãy ở logic tự động phân loại giao dịch khi thiếu context (AI từ chối làm).
  - Gãy nhẹ ở UX khi AI trả lời text xác nhận nhưng không bung widget UI ngay (ở tính năng tra cứu giao dịch).
  - Tuy nhiên, **thành công rực rỡ (Reality đạt mức Promise)** ở tính năng tư vấn và đặt vé xem phim với trải nghiệm liền mạch.

**Evidence (Trích đoạn hội thoại thật):**

*Screenshots đính kèm:*
![Screenshot 1](/c:/Users/Admin/AI%20in%20Action/Lab5/01-invidual-workshop/momo1.jpeg)
![Screenshot 2](/c:/Users/Admin/AI%20in%20Action/Lab5/01-invidual-workshop/momo2.jpeg)
![Screenshot 3](/c:/Users/Admin/AI%20in%20Action/Lab5/01-invidual-workshop/momo3.jpeg)
![Screenshot 4](/c:/Users/Admin/AI%20in%20Action/Lab5/01-invidual-workshop/momo4.jpeg)
![Screenshot 5](/c:/Users/Admin/AI%20in%20Action/Lab5/01-invidual-workshop/momo5.jpeg)
![Screenshot 6](/c:/Users/Admin/AI%20in%20Action/Lab5/01-invidual-workshop/momo6.jpeg)

*Case 1: Phân loại chi tiêu (Điểm gãy)*
- **User ép AI đoán:** "dựa vào nội dung chuyển tiền tự phân loại" (khi nội dung trống).
- **Moni (từ chối an toàn):** "...chưa có thông tin rõ ràng... Moni chưa thể tự động phân loại chính xác."
- **Moni (educate user):** "Nếu thường xuyên chuyển... Moni sẽ ghi nhớ để tự động phân loại cho các lần sau."

*Case 2: Đặt vé xem phim (Thành công)*
- **User:** "Tìm rạp gần tôi chiếu Star Wars"
- **Moni:** Hiểu context "gần tôi" (định vị), hiểu entity "Star Wars", trả ra ngay Widget Danh sách rạp.
- **User:** "Xem lịch chiếu Star Wars tại CGV Vincom Bắc Từ Liêm"
- **Moni:** Trả ra Card thông tin suất chiếu 12:40 kèm theo nút Call-to-action cực mạnh ở cuối màn hình: `[Chọn suất 12:40 và xem sơ đồ ghế]`.

## 3. Vẽ 4 paths

| Path | Thực tế quan sát được trên MoMo Moni |
|---|---|
| **Happy** | **Hoàn hảo ở Case Đặt vé:** User đưa ra lệnh phức tạp (Tên phim + Vị trí + Rạp cụ thể). AI hiểu chính xác, gọi API lấy đúng suất chiếu 12:40, đẩy Card UI ra cùng nút "Chọn sơ đồ ghế" để user chốt đơn ngay lập tức. |
| **Low-confidence** | Ở Case Tài chính: Khi không chắc chắn giao dịch thuộc nhóm nào, Moni không đoán bừa mà đưa danh sách 7 nhóm phổ biến (Ăn uống, Giải trí, Mua sắm...) để user tự chọn. |
| **Failure** | Ở Case Tài chính: AI từ chối thực hiện yêu cầu vô lý (tự đoán khi không có data), đồng thời đưa ra hướng dẫn rõ ràng để user tự "dạy" AI. Đây là Graceful Failure (rớt đài một cách duyên dáng). |
| **Correction** | Nhờ cơ chế Human-in-the-loop, khi user phân loại tay, AI cam kết có học lại ("Moni sẽ ghi nhớ để tự động phân loại cho các lần sau"). |

## 4. Viết finding thành quyết định

**Finding 1 (UX của Happy Path Đặt vé so với Tra cứu giao dịch):**
```text
Khi user tra cứu lịch chiếu phim,
AI trả về Card UI rất trực quan kèm theo nút Call-to-action chuyển đổi thẳng sang màn hình đặt vé (Augmentation xuất sắc).
Nhưng khi user tra cứu "nay tôi có giao dịch gì k",
AI lại chỉ trả lời bằng text suông "ở bên dưới nhé" khiến user bối rối và phải hỏi lại "đâu".
Lỗi thuộc layer UX consistency.
Nên sửa bằng cách: Bê nguyên trải nghiệm UI/UX của luồng Đặt vé sang luồng Tài chính. Bất cứ khi nào AI trích xuất được một "Item" (giao dịch, bộ phim, vé máy bay), nó phải bung Card UI kèm nút Action tương ứng ngay trên dòng chat.
```

**Finding 2 (System Design):**
```text
Moni đang sử dụng mô hình Augmentation (Gợi ý/Làm trợ lý) rất tốt: AI làm phần research khó nhọc (tìm rạp, tìm suất, đối chiếu vị trí), nhưng quyết định cuối cùng (chọn ghế nào, chọn danh mục chi tiêu nào) vẫn luôn được trao lại cho User (Human decider).
```

## 5. Sketch as-is / to-be

Vẽ 2 cột (Tập trung sửa UX của luồng Tra cứu giao dịch dựa trên thành công của luồng Đặt vé):

- **As-is (Tra cứu giao dịch hiện tại):** 
  User hỏi "nay có giao dịch gì không" -> AI trả lời bằng văn bản "có giao dịch ở dưới nhé" -> User không thấy, gõ hỏi "đâu" -> AI mới bung Card chi tiết.
- **To-be (Tra cứu giao dịch học hỏi từ Đặt vé):** 
  User hỏi "nay có giao dịch gì không" -> AI lập tức đẩy trực tiếp Card chi tiết (như cách nó đẩy lịch chiếu Star Wars) kèm theo các nút Action ở cuối màn hình: `[Phân loại giao dịch này]`, `[Báo cáo giao dịch bất thường]`.

## 6. Tự kiểm trước khi nộp

- [x] Có ít nhất 1 screenshot hoặc observation cụ thể (Có cả 2 đoạn chat cực kỳ giá trị).
- [x] Có đủ 4 paths hoặc nói rõ path nào chưa có trong product (Đã phủ kín cả Happy, Low-confidence, Failure, Correction).
- [x] Finding được viết thành product decision, không chỉ là nhận xét.
- [x] Sketch có as-is và to-be (Mô tả flow lấy cảm hứng chéo giữa các tính năng).
- [x] Có một câu nói rõ finding này sẽ đổi gì trong SPEC.
