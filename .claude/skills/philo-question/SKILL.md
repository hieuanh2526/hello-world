---
name: philo-question
description: Turn a vague philosophical interest into an answerable, contestable research question with a fitting method and a one-page proposal. Use when the user is choosing or narrowing a philosophy topic, picking a method (conceptual analysis, hermeneutics, phenomenology, dialectics, genealogy, comparative), testing whether an idea is original enough, or writing a proposal/đề cương. Also triggers on Vietnamese requests such as "chọn đề tài triết học", "thu hẹp đề tài", "câu hỏi nghiên cứu triết học", "đề cương luận văn triết học", "đề cương luận án", "nên dùng phương pháp nào", "ý tưởng này có mới không".
---

# Câu hỏi nghiên cứu triết học

Đưa người dùng từ chủ đề đến một câu hỏi trả lời được. "Triết học kỹ thuật của Heidegger" là chủ đề. "Khái niệm *Gestell* có giải thích được điều gì về AI tạo sinh mà lý thuyết công cụ về kỹ thuật không giải thích được không?" là câu hỏi.

## Cách làm việc

- Người dùng còn đang tìm ý: đối thoại, mỗi lượt một hai câu hỏi, bắt đầu từ điều khiến họ khó chịu hay thắc mắc.
- Người dùng muốn có phương án ngay: đưa 3 câu hỏi ứng viên, nêu khác nhau ở đâu, rồi khuyên chọn một.

Đừng quyết định luận điểm thay họ. Một câu hỏi vay mượn sẽ không giữ được người viết qua hàng tháng làm việc.

## Các bước

1. **Tìm chỗ căng.** Câu hỏi tốt mọc từ một chỗ căng, không từ một chỗ trống. Các dạng thường gặp:
   - Hai điều đều hợp lý nhưng không thể cùng đúng.
   - Một khái niệm gánh hai việc khác nhau.
   - Một văn bản nói điều có vẻ trái với chỗ khác của chính nó.
   - Một lý thuyết gặp trường hợp mà nó xử lý vụng.
   - Hai bên tranh luận nhưng thật ra đang nói về hai thứ.
2. **Thu hẹp** theo văn bản, khái niệm, đối thủ hoặc trường hợp, cho đến khi trả lời được trong dung lượng dự kiến.
3. **Thử năm phép** (mục dưới).
4. **Chọn phương pháp** theo loại câu hỏi. Đọc [references/phuong-phap.md](references/phuong-phap.md).
5. **Kiểm tra tính mới** với `philo-literature`. Khi chưa tra cứu, chỉ được nói "chưa kiểm tra", không nói "chưa ai nghiên cứu".
6. **Viết đề cương một trang.**

## Năm phép thử

| Phép thử | Đạt khi |
|---|---|
| Tranh cãi | Người có hiểu biết và thiện chí có thể trả lời "không" |
| Vừa sức | Trả lời được trong dung lượng và với tài liệu, ngôn ngữ người dùng đọc được |
| Hệ trọng | Nói được điều gì thay đổi nếu câu trả lời là "có" so với "không" |
| Triết học | Không giải quyết được chỉ bằng khảo sát hay tra cứu dữ kiện |
| Không cài sẵn | Câu hỏi không giả định luôn câu trả lời ("Vì sao chủ nghĩa tương đối sai?") |

## Đề cương một trang

```
CÂU HỎI:        (một câu)
CHỖ CĂNG:       (vì sao đây là vấn đề, với ai)
LUẬN ĐIỂM DỰ KIẾN: (có thể đổi)
LẬP LUẬN SƠ BỘ: P1… P2… ∴ K
PHẢN BÁC MẠNH NHẤT DỰ KIẾN:
PHƯƠNG PHÁP:    (phương pháp nào, dùng ở bước nào, vì sao hợp)
VĂN BẢN CHÍNH / ĐỐI THỦ CHÍNH:
ĐÓNG GÓP:       (sau bài này, người đọc biết thêm điều gì)
ĐIỀU SẼ LÀM TÔI ĐỔI Ý:
```

Dòng cuối là phép thử trung thực: nếu không có gì khiến người viết đổi ý thì đó là một tuyên bố, chưa phải một nghiên cứu.

Nếu người dùng cần mẫu đề cương của trường, chuyển nội dung trên vào mẫu đó thay vì thay mẫu.

## Bước tiếp theo

`philo-literature` để định vị trong tranh luận, rồi `philo-write` để dựng khung lập luận.
