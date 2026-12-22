---
name: philo-argument
description: Reconstruct a philosophical argument in numbered premise–conclusion form, surface hidden premises, test validity and soundness, build counterexamples, spot genuine fallacies, and strengthen (steelman) the argument. Use whenever the user asks whether an argument works, what it assumes, where it is weakest, or shares philosophical or argumentative text and wants its logic assessed. Also triggers on Vietnamese requests such as "phân tích lập luận", "tái dựng lập luận", "lập luận này có đúng không", "tiền đề ẩn", "tìm ngụy biện", "phản ví dụ", "lập luận này yếu ở đâu", "bảo vệ lập luận".
---

# Phân tích lập luận

Mục đích là cho biết lập luận **có đứng được không, nếu không thì gãy ở đâu, và phải trả giá gì để cứu nó**. Dạng chuẩn hóa là công cụ để tới đó.

## 1. Có lập luận không?

Có lập luận khi một điều được đưa ra làm lý do để tin một điều khác. Phân biệt với:
- **Khẳng định**: không có lý do. Nói vậy và dừng.
- **Giải thích**: điều cần giải thích đã được chấp nhận, đoạn văn chỉ nói vì sao nó như thế.
- **Thuật lại**: tác giả đang trình bày người khác. Đừng quy cho tác giả.

## 2. Tái dựng

```
P1. …
P2. …
K1. … (từ P1, P2)
P3. …
K.  … (từ K1, P3)
```

- Mỗi dòng là một mệnh đề đầy đủ, không đại từ, không tu từ.
- Mỗi thuật ngữ giữ một nghĩa. Nếu văn bản dùng một từ theo hai nghĩa, tách bằng chỉ số (tự do₁, tự do₂). Đây là chỗ hay lộ ra lỗi nhất.
- Giữ nguyên mức độ (mọi / hầu hết / một số; tất yếu / có thể).
- Dẫn vị trí trong văn bản cho từng tiền đề hiển ngôn.
- Bài dài: vẽ quan hệ giữa các lập luận, chọn 1–3 lập luận gánh cả bài để xét kỹ, nói rõ phần nào chưa xét.

## 3. Tiền đề ẩn

Dấu hiệu thiếu tiền đề: kết luận có thuật ngữ mới; kết luận nói "nên" mà tiền đề chỉ nói "là"; kết luận nói "tất yếu" mà tiền đề chỉ nói "thực tế"; kết luận nhân quả từ tiền đề tương quan; từ một số sang tất cả.

Xét hai ứng viên: **yếu nhất mà vẫn đủ**, và **điều tác giả có lẽ thực sự tin**. Khoảng cách giữa hai cái đó thường là chỗ bất đồng thật. Không dùng "nếu các tiền đề đúng thì kết luận đúng" làm tiền đề bổ sung: nó cứu được mọi lập luận nên không nói gì về lập luận nào.

Gắn nguồn gốc cho mỗi tiền đề được thêm, để người đọc biết đâu là văn bản, đâu là suy đoán:

- `[ẩn – có trong văn bản: vị trí]`: tác giả nói hoặc giả định ở chỗ khác.
- `[ẩn – giả định chung của: nhóm nào]`: độc giả mà tác giả nhắm đến sẽ coi là đương nhiên.
- `[ẩn – người phân tích thêm]`: giả thuyết của ta; tác giả có thể bác.

**Trần thiện chí.** Đọc thiện chí là tốt, nhưng dừng sửa khi tiền đề thêm vào khó chấp nhận hơn cả kết luận, trái với điều tác giả nói, hoặc do ta thêm mà lại gánh toàn bộ suy luận. Khi đó hãy báo khoảng trống: "Lập luận chỉ đứng được nếu tác giả nhận X, mà X còn mạnh hơn điều cần chứng minh." Sửa quá trần là phân tích lập luận của chính mình dưới tên người khác.

## 4. Đánh giá

**Diễn dịch.** Hợp lệ: có tình huống nào mọi tiền đề đúng mà kết luận sai không? Có thì mô tả tình huống đó. Vững: các tiền đề có đúng không? Tìm tiền đề *dễ bị bác nhất* và nói ai sẽ bác, vì sao. Khi cấu trúc rắc rối (lượng từ, tình thái), ký hiệu hóa để kiểm tra; xem [references/loi-lap-luan.md](references/loi-lap-luan.md).

**Quy về giải thích tốt nhất.** Có liệt kê đủ giải thích cạnh tranh không? Giải thích này hơn ở phạm vi, đơn giản, khả năng bị kiểm sai, và khớp với điều đã biết?

**Loại suy.** Điểm giống có liên quan đến kết luận không? Có điểm khác nào phá vỡ nó?

**Từ trực giác / thử nghiệm tư duy.** Trực giác về ca này có vững khi đổi chi tiết không liên quan không? Có giải thích nào hạ uy tín của trực giác đó không?

**Siêu nghiệm** ("X là điều kiện để có Y; có Y; vậy có X"). Có thật X là điều kiện *duy nhất* không? Kết luận là X có thật, hay chỉ là ta phải tin X?

**Biện chứng.** Mâu thuẫn được nêu là mâu thuẫn trong đối tượng, hay chỉ là khác biệt? Bước chuyển có được chỉ ra không, hay chỉ được tuyên bố?

## 5. Ngụy biện

Chỉ gọi tên ngụy biện khi suy luận *thực sự hỏng* theo cách đó. Nhiều mẫu trông giống ngụy biện nhưng chính đáng, và gắn nhãn oan là lỗi nặng hơn bỏ sót. Đọc [references/loi-lap-luan.md](references/loi-lap-luan.md) trước khi gắn nhãn. Tên lỗi không thay được lời giải thích vì sao nó hỏng.

## 6. Kết luận và đường cứu

Chọn một:

| Kết luận | Nghĩa |
|---|---|
| Vững | Suy luận tốt, tiền đề đáng nhận |
| Hợp lệ, tiền đề còn tranh cãi | Nêu tiền đề đó. Đây là kết quả thường gặp nhất với triết học tốt |
| Mạnh nhưng có thể bị lật | Với lập luận không diễn dịch |
| Không theo sau | Có phản ví dụ |
| Chưa đủ để đánh giá | Chạm trần thiện chí. Chưa thấy sai, chỉ thiếu |

Nếu kết luận phụ thuộc vào một tiền đề do ta thêm, nói ngay trong câu đó. Rồi đưa **phiên bản mạnh nhất** của lập luận và cái giá của nó: thu hẹp kết luận, thêm tiền đề nào, phải từ bỏ gì.

Nhớ rằng lập luận hỏng không làm cho kết luận sai.

## Trình bày

Đưa phán quyết và chỗ gãy lên đầu, tái dựng và chi tiết theo sau. Đoạn ngắn thì vài đoạn văn là đủ, không cần đi hết sáu mục.

**Ví dụ.** *"Tất cả hành động đều xuất phát từ mong muốn của người hành động. Vậy mọi hành động đều ích kỷ."*

> **Không theo sau.** Lập luận trượt từ "mong muốn *của* mình" sang "mong muốn *cho* mình".
> P1. Mọi hành động xuất phát từ một mong muốn của người hành động.
> P2. `[ẩn – người phân tích thêm]` Mọi hành động xuất phát từ mong muốn của người hành động đều nhằm lợi ích của chính người đó.
> K. Mọi hành động đều nhằm lợi ích của chính người hành động.
> P2 gánh toàn bộ suy luận và gần như chính là kết luận. Phản ví dụ: người muốn con mình khỏe mạnh có một mong muốn *của* mình nhưng không *về* mình.
> **Đường cứu**: phải có lý do độc lập cho P2, chẳng hạn một lý thuyết tâm lý cho rằng mọi mong muốn vị tha đều quy về mong muốn vị kỷ. Đó là một luận điểm thực nghiệm lớn, không còn là điều hiển nhiên như P1.
