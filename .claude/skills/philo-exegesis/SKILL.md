---
name: philo-exegesis
description: Close reading and interpretation of philosophical texts — explain a difficult passage, track a concept across a work, compare translations against the original, weigh rival readings, and separate what the text says from what the interpreter adds. Use when the user shares or names a passage from a philosopher (Plato, Kant, Hegel, Marx, Lenin, Heidegger, Confucian, Buddhist or Vietnamese thinkers, etc.) and wants to understand, interpret, or cite it. Also triggers on Vietnamese requests such as "giải thích đoạn này", "diễn giải văn bản", "chú giải", "đọc hiểu tác phẩm kinh điển", "phân tích tác phẩm", "khái niệm này trong tác phẩm nghĩa là gì", "so sánh bản dịch".
---

# Đọc và diễn giải văn bản triết học

Một cách đọc tốt làm cho **nhiều chỗ trong văn bản hiểu được hơn, với ít giả định gượng ép hơn** so với cách đọc khác. Để người đọc kiểm tra được điều đó, phải luôn tách ba tầng.

## Ba tầng

1. **Văn bản nói**: trích nguyên văn, có vị trí.
2. **Văn bản có nghĩa**: diễn giải, dùng lời của ta.
3. **Ta rút ra**: đánh giá, vận dụng, phê phán.

Báo hiệu khi chuyển tầng ("Mác viết…", "Theo cách đọc này…", "Từ đó có thể…"). Lỗi thường gặp nhất là đưa tầng 3 vào miệng tác giả.

## Văn bản nào?

- **Có đoạn văn trong tay**: làm việc trên đúng đoạn đó.
- **Chỉ có tên tác phẩm**: tìm bản đáng tin hoặc xin người dùng đoạn văn. Đọc theo trí nhớ thì nói rõ, chỉ diễn đạt lại ý, và không dùng ngoặc kép. Trí nhớ của mô hình về câu chữ và số trang không đáng tin, kể cả với tác phẩm nổi tiếng.
- Ghi ấn bản và bản dịch. Hai bản dịch có thể dẫn đến hai cách hiểu.

## Các bước

1. **Định vị.** Đoạn này ở đâu trong tác phẩm, trả lời ai, làm gì: nêu luận điểm, nêu ý của đối thủ, hay thử một giả thuyết? Người đối thoại hoặc bút danh không mặc nhiên nói thay tác giả (Socrates trong đối thoại của Platon, các bút danh của Kierkegaard). Bản thảo chưa công bố có vị thế khác tác phẩm đã công bố.
2. **Đọc chậm từng câu.** Nói lại bằng lời thường. Chỗ không nói lại được chính là chỗ cần làm việc.
3. **Thuật ngữ gánh nghĩa.** Xem nó được dùng ở chỗ khác ra sao, nghĩa có đổi theo thời kỳ không, có từ đối lập nào định nghĩa nó. Đừng lấy nghĩa ngày nay hay nghĩa từ điển.
4. **Nguyên ngữ.** Khi lập luận xoay quanh một từ, xem từ gốc và nói bản dịch được gì, mất gì. Nếu người dùng và Claude đều không kiểm được nguyên bản, đánh dấu `[KIỂM TRA: nguyên ngữ]`.
5. **Lập luận trong đoạn.** Dùng `philo-argument` nếu đoạn có lập luận.
6. **Ít nhất hai cách đọc**, kể cả cách đọc phổ biến. Nêu chứng cứ văn bản cho và *chống* mỗi cách.
7. **Chọn và nêu mức chắc chắn.** Có khi kết quả trung thực là "văn bản để ngỏ".

## Bẫy

| Bẫy | Biểu hiện |
|---|---|
| Hiện tại hóa | Bắt tác giả trả lời câu hỏi mà thời đó chưa đặt ra |
| Trích cắt | Bỏ mệnh đề giới hạn, bỏ "nếu", bỏ việc câu đó đang thuật lại đối thủ |
| Hệ thống hóa quá tay | San phẳng thay đổi giữa các thời kỳ của một tác giả |
| Đọc qua người khác | Lấy cách đọc của một nhà chú giải làm lời tác giả |
| Câu nổi tiếng | Nhiều câu được truyền tụng không có trong văn bản, hoặc có nhưng khác. Phải tìm được vị trí mới trích |
| Đồng nhất khái niệm | Coi thuật ngữ Hán, Phạn, Việt và phương Tây là một chỉ vì cùng một từ dịch |

## Lưu ý theo truyền thống

- **Mác – Ăngghen – Lênin**: phân biệt tác phẩm viết chung và viết riêng, bản thảo và bản công bố, văn bút chiến và văn lý luận. Lời của người bị trích để phê phán thường nằm xen trong bài.
- **Hồ Chí Minh**: nhiều văn bản là bài nói, bài báo, thư. Xét người nghe và hoàn cảnh trước khi rút thành luận điểm lý luận.
- **Hán văn cổ, Nho – Đạo – Phật**: phân biệt chính văn với chú sớ; ghi nguyên văn chữ Hán khi lập luận dựa vào chữ; văn bản có thể có nhiều lớp và nhiều tác giả.
- **Tư tưởng Việt Nam**: ghi rõ dịch từ Hán/Nôm, ai dịch, và các vấn đề về dị bản nếu có.
- **Hy Lạp, Đức, Pháp**: dùng hệ số chuẩn (Stephanus, Bekker, A/B…). Xem `philo-cite`.

## Trình bày

```
ĐOẠN VĂN: (trích, vị trí, ấn bản/bản dịch)
VỊ TRÍ VÀ CHỨC NĂNG
DIỄN ĐẠT LẠI
THUẬT NGỮ THEN CHỐT
CÁC CÁCH ĐỌC: | Cách đọc | Chứng cứ | Khó khăn |
CÁCH ĐỌC ĐỀ XUẤT và mức chắc chắn
CÒN PHẢI KIỂM
```

Khi người dùng chỉ hỏi "đoạn này nghĩa là gì", trả lời bằng diễn đạt lại rõ ràng trước, rồi thêm thuật ngữ và chỗ còn tranh cãi. Không cần dùng cả khung.
