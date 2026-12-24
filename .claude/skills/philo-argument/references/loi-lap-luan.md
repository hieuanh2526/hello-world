# Lỗi lập luận hay gặp trong bài triết học

Mỗi mục có cột "không phải lỗi khi". Đọc cột đó trước khi gắn nhãn.

## Lỗi đặc thù của văn bản triết học

| Lỗi | Dấu hiệu | Không phải lỗi khi |
|---|---|---|
| **Chuyển nghĩa** | Một từ mang nghĩa khác giữa tiền đề và kết luận ("tự do", "tự nhiên", "vật chất") | Tác giả nói rõ là đang mở rộng khái niệm và biện minh |
| **Từ "là" đến "nên"** | Kết luận chuẩn tắc từ tiền đề mô tả | Có tiền đề chuẩn tắc, dù ẩn; khi đó tranh luận về tiền đề ấy |
| **Giả định điều cần chứng minh** | Người chưa tin kết luận sẽ không có lý do nào để nhận tiền đề | Tiền đề chỉ *kéo theo* kết luận; mọi lập luận hợp lệ đều vậy |
| **Ngụy biện nguồn gốc** | Bác một ý vì nó xuất phát từ đâu, từ giai cấp hay lợi ích nào | Nguồn gốc cho thấy niềm tin hình thành theo cách không nhạy với sự thật, và kết luận chỉ là "mất cơ sở", không phải "sai" |
| **Viện dẫn kinh điển** | "X đã viết rằng P, vậy P" | Đang bàn X nghĩ gì; hoặc dẫn X vì *lý lẽ* của X |
| **Người rơm** | Phê phán phiên bản mà không đại diện nào nhận | Chỉ ra hệ quả thật của lập trường, và nói rõ đó là hệ quả |
| **Nhị phân giả** | "Hoặc duy vật hoặc duy tâm", "hoặc khách quan hoặc tùy tiện" | Đã chứng minh hai khả năng là loại trừ và vét cạn |
| **Thực thể hóa** | Coi một khái niệm trừu tượng như tác nhân ("Lịch sử muốn…") | Chỉ là cách nói, và diễn đạt lại được bằng quan hệ cụ thể |
| **Đảo lượng từ** | Từ "mọi thứ đều có một nguyên nhân" sang "có một nguyên nhân của mọi thứ" | Có lập luận riêng cho bước đó |
| **Trượt tình thái** | Từ "tất yếu: nếu P thì Q" và "P" sang "tất yếu Q" | P cũng tất yếu |
| **Tưởng tượng được nên có thể** | Từ "hình dung được X" sang "X khả hữu" | Có lập luận nối hình dung với khả hữu; đây là điểm đang tranh cãi, nên nêu chứ đừng gọi là sai |
| **Bác lập luận, tưởng bác kết luận** | "Lập luận cho P hỏng, vậy P sai" | — |
| **Chứng minh quá nhiều** | Cùng dạng lập luận cho ra điều vô lý ở ca khác | Có khác biệt liên quan giữa hai ca |
| **Khác biệt gọi là mâu thuẫn** | Hai mặt khác nhau được tuyên bố là "mâu thuẫn" | Chỉ ra được chúng vừa cần nhau vừa cản nhau thế nào |

## Lỗi thông thường

| Lỗi | Dấu hiệu | Không phải lỗi khi |
|---|---|---|
| Công kích cá nhân | Nhắm vào người thay vì lý lẽ | Đang xét độ tin cậy của lời chứng |
| Viện dẫn thẩm quyền | Chuyên gia ngoài lĩnh vực, hoặc giới chuyên môn còn chia rẽ | Đúng lĩnh vực, dẫn đúng, có đồng thuận |
| Viện dẫn sự không biết | "Chưa ai bác được nên đúng" | Đã tìm kỹ ở nơi đáng lẽ phải thấy |
| Dốc trượt | Chuỗi hệ quả không được biện minh | Từng mắt xích có lý do |
| Khái quát vội | Từ vài ca sang tất cả | Một ca đủ để *bác* một khẳng định phổ quát |
| Sau nên do | Trình tự thời gian thay cho nhân quả | Có cơ chế và đã loại giải thích khác |
| Hợp thành / phân chia | Chuyển thuộc tính giữa bộ phận và toàn thể | Thuộc tính đó thật sự truyền được |
| Đánh trống lảng | Đổi vấn đề rồi coi như đã trả lời | Lập luận rằng phải giải quyết vấn đề kia trước |

## Mẫu suy luận để đối chiếu

| Hợp lệ | Không hợp lệ |
|---|---|
| P→Q; P ∴ Q | P→Q; Q ∴ P (khẳng định hậu kiện) |
| P→Q; ¬Q ∴ ¬P | P→Q; ¬P ∴ ¬Q (phủ định tiền kiện) |
| P→Q; Q→R ∴ P→R (điều kiện chất liệu) | ∀x∃y Rxy ∴ ∃y∀x Rxy |
| P∨Q; ¬P ∴ Q | □(P→Q); P ∴ □Q |
| P∨Q; P→R; Q→R ∴ R | ◇P; ◇Q ∴ ◇(P∧Q) |

Bắc cầu ở dòng ba có thể hỏng với câu điều kiện phản thực trong ngôn ngữ thường.

Kiểm tra lập luận dài: với mệnh đề, lập bảng chân trị (có thể viết vài dòng Python để duyệt); với lượng từ, thử dựng mô hình có 1–3 phần tử làm tiền đề đúng mà kết luận sai. Không tìm thấy phản mô hình nhỏ chưa chứng minh là hợp lệ, khi đó cần một chứng minh.
