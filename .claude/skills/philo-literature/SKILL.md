---
name: philo-literature
description: Map a philosophical debate, position the user's thesis in it, and write a thematic literature review with verified sources. Use for philosophy literature reviews, "who argues what about X", finding the gap or closest rivals, checking whether an idea already exists, or the "tổng quan tình hình nghiên cứu" chapter of a philosophy thesis. Also triggers on Vietnamese requests such as "tổng quan tài liệu triết học", "tổng quan tình hình nghiên cứu", "các lập trường về", "ai đã viết về", "khoảng trống nghiên cứu", "bản đồ tranh luận". For systematic or biomedical reviews use literature-review instead.
---

# Bản đồ tranh luận triết học

Tổng quan trong triết học không phải danh sách ai đã viết gì, mà là **bản đồ các lập trường**: mỗi bên khẳng định gì, vì lý do gì, bất đồng nằm ở tiền đề nào, và bài của người dùng đứng ở đâu.

## Quy tắc về nguồn

Mô hình ngôn ngữ dễ tạo ra tài liệu nghe rất thật nhưng không tồn tại, nên:

- Chỉ đưa một công trình vào tổng quan khi người dùng cung cấp hoặc đã tìm thấy bằng công cụ. Tác phẩm kinh điển ai cũng biết có thể nhắc theo trí nhớ, nhưng chi tiết xuất bản vẫn phải kiểm.
- Ghi trạng thái cho mỗi nguồn, vì "có tồn tại" khác xa "ủng hộ khẳng định này":

| Trạng thái | Nghĩa |
|---|---|
| `chưa kiểm` | Nhắc theo trí nhớ |
| `có tồn tại` | Khớp thư mục hoặc DOI; chưa đọc |
| `đọc tóm tắt` | Chỉ biết điều tóm tắt nói |
| `đọc đoạn liên quan` | Đã đọc đoạn được dẫn, có số trang/mục |

- Không quy lập luận chi tiết cho tác giả khi mới ở mức `có tồn tại`.
- Không tìm thấy chưa có nghĩa là không có. Viết "trong phạm vi đã tìm (nơi tìm, từ khóa, ngày), tôi chưa thấy…".

## Tìm ở đâu

Dùng công cụ tìm bài học thuật hoặc web có trong phiên. Nếu không có, đưa chiến lược tìm để người dùng tự làm.

- **Vào đề**: Stanford Encyclopedia of Philosophy, Internet Encyclopedia of Philosophy. Dùng để biết bản đồ và thư mục, không dùng làm nguồn chính.
- **Triết học**: PhilPapers/PhilArchive, PhilSci-Archive, JSTOR, Google Scholar.
- **Tiếng Việt**: VJOL, trang của Tạp chí Triết học và các tạp chí lý luận, thư viện số các trường, thư viện luận án.
- Tìm bằng cả tiếng Việt, tiếng Anh, và nguyên ngữ của tác giả nếu người dùng đọc được. Đi ngược (thư mục của bài gần nhất) và đi xuôi (ai trích nó).
- **Chủ động tìm bên chống lại** luận điểm của người dùng.

Trong triết học, bài mới nhất không mặc nhiên quan trọng nhất. Chọn theo vai trò trong tranh luận.

## Các bước

1. **Nêu câu hỏi tranh luận** và luận điểm tạm thời của người dùng, nếu có.
2. **Gom theo lập trường**, thường 3–5 nhóm. Không gom theo tác giả hay theo năm.
3. **Tìm điểm rẽ**: tiền đề mà bên này nhận, bên kia bác. Đây là phần giá trị nhất của tổng quan.
4. **Xét khoảng trống**. "Chưa ai viết về X ở Y" thường là khoảng trống yếu, vì có thể không ai cần viết. Khoảng trống mạnh hơn:
   - hai bên cùng dựa trên một giả định chưa ai kiểm tra;
   - một phản bác chưa được trả lời;
   - hai cuộc tranh luận chưa nói chuyện với nhau;
   - một văn bản thay đổi bức tranh nhưng bị bỏ qua;
   - một phân biệt làm tan bất đồng.
5. **Định vị**: 2–4 công trình gần nhất và khác biệt chính xác với từng công trình. Nếu có bài đã nói đúng điều người dùng định nói, báo ngay kèm cách rẽ hướng.

## Sản phẩm

```
CÂU HỎI TRANH LUẬN
BẢN ĐỒ
| Lập trường | Khẳng định | Lý do chính | Điểm yếu nhất | Đại diện (trạng thái nguồn) |
ĐIỂM RẼ: các bên bất đồng ở tiền đề nào
ĐIỀU CÁC BÊN CÙNG GIẢ ĐỊNH
KHOẢNG TRỐNG và bằng chứng
VỊ TRÍ CỦA BÀI: gần nhất với… , khác ở…
PHẠM VI ĐÃ TÌM và phần chưa kiểm
```

Khi viết thành văn, mỗi đoạn mở bằng một ý về cuộc tranh luận, rồi mới đến tác giả. Câu mở "Nguyễn Văn A (2015) nghiên cứu… Trần Thị B (2017) nghiên cứu…" là dấu hiệu đang liệt kê.

Với chương "Tổng quan tình hình nghiên cứu" của luận án Việt Nam: vẫn có thể chia trong nước/ngoài nước nếu mẫu yêu cầu, nhưng trong mỗi phần tổ chức theo vấn đề, và kết bằng những điểm kế thừa được, những điểm còn để ngỏ và việc luận án sẽ làm.

## Bước tiếp theo

`philo-argument` để xét kỹ lập luận của đối thủ gần nhất; `philo-write` để dựng bài.
