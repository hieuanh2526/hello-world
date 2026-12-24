---
name: philo-cite
description: Format, check, and repair citations in philosophy writing — standard references for classics (Stephanus, Bekker, A/B, Akademie, section numbers), collected works of Marx–Engels, Lenin and Ho Chi Minh in Vietnamese editions, Chicago/APA/MLA, and a script that scans .md/.txt/.docx manuscripts for missing volumes, pages, mixed editions, uncited quotations and leftover placeholders. Use when the user asks how to cite a philosophical text or wants a reference check before submission. Also triggers on Vietnamese requests such as "trích dẫn kinh điển", "trích dẫn Mác - Ăngghen toàn tập", "trích dẫn Lênin toàn tập", "trích dẫn Hồ Chí Minh toàn tập", "kiểm tra trích dẫn", "chuẩn hóa tài liệu tham khảo", "footnote bài triết học".
---

# Trích dẫn trong bài triết học

Trích dẫn phải cho phép người đọc **mở đúng đoạn, trong bất kỳ ấn bản nào có thể**, và thấy đoạn đó thật sự nói điều được quy cho nó.

## Ba câu hỏi tách rời

1. Nguồn có **tồn tại** không, đúng tác giả, năm, nhà xuất bản không?
2. **Vị trí** (tập, trang, mục) có đúng trong ấn bản được dẫn không?
3. Đoạn đó có **ủng hộ** khẳng định trong bài không?

Có DOI chỉ trả lời câu 1. Khi báo cáo, nói rõ đã kiểm đến câu nào. Không điền từ trí nhớ tập, trang, năm; để `[KIỂM TRA: …]` cho đến khi có người mở sách.

## Chọn kiểu

Thể lệ nơi nhận bài quyết định. Nếu có tệp thể lệ, theo đúng tệp đó, kể cả khi khác hướng dẫn ở đây. Nếu chưa biết, hỏi; nếu phải làm ngay, giữ kiểu đang chiếm đa số trong bản thảo và nói rõ giả định.

Chi tiết mẫu: đọc [references/mau-trich-dan.md](references/mau-trich-dan.md) khi cần dẫn tác phẩm kinh điển, toàn tập, hoặc các kiểu Chicago/APA/MLA.

## Quét bản thảo

```bash
python3 <thư mục skill>/scripts/kiem_trich_dan.py ban-thao.docx
```

Nhận `.md`, `.txt`, `.docx` (kể cả chú thích chân trang), chỉ cần Python 3, không gửi gì ra mạng. Script tìm:

- dấu chờ còn sót (`[CẦN NGUỒN]`, `[KIỂM TRA]`…);
- trích dẫn *Toàn tập* thiếu tập, trang hoặc năm;
- một bộ *Toàn tập* bị dẫn theo nhiều năm xuất bản;
- câu trích dài trong ngoặc kép mà đoạn văn không có nguồn;
- trích dẫn (Tác giả, năm) không có trong danh mục;
- nguồn dẫn gián tiếp ("dẫn theo", "as cited in") nên thay bằng nguyên tác;
- viết lẫn "tr.12" và "tr. 12", "t.3" và "tập 3".

Kết quả là gợi ý để người xem lại, vì script chỉ nhận mẫu chữ. Nó có thể báo nhầm hoặc bỏ sót, và không cho biết trích dẫn có đúng nội dung hay không. Đọc từng cảnh báo trong ngữ cảnh rồi mới báo cho người dùng. Bộ *Toàn tập* có năm xuất bản khác nhau theo tập, nên cảnh báo nhiều năm chỉ là lời nhắc kiểm tra có trộn hai lần xuất bản không.

## Lỗi về nội dung trích dẫn

| Lỗi | Cách sửa |
|---|---|
| Dẫn để trang trí: "Điều này quan trọng (X, 2019)." | Nói X khẳng định gì và nó giúp gì cho bài |
| Chùm dẫn: "(A; B; C; D)" không phân biệt | Tách theo việc mỗi nguồn làm, hoặc giữ một hai nguồn quyết định |
| Dẫn sách chưa đọc | Đọc, hoặc ghi "dẫn theo" nguồn trung gian |
| Dẫn bách khoa thư cho ý của tác giả | Dẫn nguyên tác; bách khoa thư chỉ để định hướng |
| Diễn đạt lại quá sát mà không dẫn trang | Trích nguyên văn, hoặc diễn đạt lại thật sự, và vẫn dẫn trang |
| Sửa câu trích mà không báo | Dùng […] cho chỗ lược, [ ] cho chỗ thêm, ghi "người viết nhấn mạnh" khi in nghiêng |
