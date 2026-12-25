---
name: folio-pdf-reader
description: Chuẩn bị bản đọc (EPUB 3, văn bản thuần, PDF) từ đầu ra của scan-to-ebook để đọc trong Folio (https://proclus381.github.io/folio/) hoặc trình đọc khác, giữ chương, mục lục, chú thích, số trang in và khai báo tiếng Việt; hướng dẫn chọn 6 kiểu dàn trang novel, essay, modern, classic, study, antique. Dùng khi người dùng muốn đọc sách đã số hóa trong Folio, xuất EPUB/TXT từ gói Markdown của scan-to-ebook, hoặc hỏi về kiểu dàn trang.
---

# folio-pdf-reader

Skill này **không OCR và không hiệu đính**. Nó nhận đầu ra của `scan-to-ebook-heyz` và tạo bản đọc. Bản đọc luôn là DRAFT, `certification: NOT_GRANTED`.

## Chọn định dạng

| Cần | Dùng | Ghi chú |
|---|---|---|
| Đúng trang như PDF đã dựng | PDF `*_MASTER_RECONSTRUCTED_TEXT_*` hoặc `*_MASTER_FACSIMILE_*` | Nạp thẳng vào Folio, không cần skill này dựng gì thêm |
| Chữ co giãn, đổi được kiểu dàn trang | EPUB | Lựa chọn mặc định ngoài PDF |
| Bản đơn giản nhất | TXT | Mất chữ đậm, nghiêng; chú thích chỉ là chữ |

Không nạp thẳng tệp Markdown vào Folio: khi thử, Folio nhận tiếng Việt thành tiếng Ý.

## Đầu vào

Một thư mục có `pages/*.md` (xếp theo tên) và, nếu có, `findings.json`.

- Đầu mỗi trang: `<!-- source-page: 9L | trang in: 14 | … -->`. Không có số trang thì không tạo mốc.
- `#` mở chương mới; `##` đến `####` vào mục lục.
- Dấu gọi chú thích là số mũ (`¹`) hoặc `[^x]`. Nội dung nằm sau `---` cuối trang (`> 1. …`, hoặc `> 1, 2. …`) hoặc dạng `[^x]: …`.

Script dừng khi `findings.json` còn mục chưa `resolved`, khi văn bản còn `⟦UNCERTAIN` / `[UNCLEAR`, hoặc khi có ảnh (chưa hỗ trợ).

## Quy trình

1. Kiểm cấu trúc gói bằng `scan-to-ebook-heyz/scripts/validate_markdown_package.py <gói>`. Chỉ đi tiếp khi `PASS`, hoặc báo rõ cho người dùng vì sao chưa.
2. Dựng (thư mục đầu ra nằm ngoài repo nếu sách có bản quyền):

```bash
python3 -B .claude/skills/folio-pdf-reader/scripts/build_reader_edition.py <gói> -o <thư-mục-ra> \
  --title "Tên sách" --author "Tác giả" --lang vi --name TEN_TEP --page-marks visible
```

3. Đọc báo cáo JSON. Mỗi cảnh báo (chú thích không có dấu gọi) phải được soát lại trên ảnh trang.
4. Nếu có `epubcheck` (`pip install epubcheck`, cần Java), chạy trên tệp EPUB.
5. Mở thử trong trình đọc đích, xem một trang có chú thích và dấu tiếng Việt.

## Số trang in (`--page-marks`)

- `semantic` (mặc định): mốc `pagebreak` và `page-list` đúng chuẩn EPUB, không hiện trong chữ. **Folio bỏ qua các mốc này.**
- `visible`: chèn `[tr. N]` vào dòng chữ. Dùng cho Folio khi cần trích dẫn.
- `none`: không mốc.

TXT luôn hiện `[tr. N]`, trừ khi chọn `none`.

## 6 kiểu dàn trang

Trong Folio: mở sách → nút **Type** (Aa) → chọn kiểu. Lựa chọn này không nằm trong tệp EPUB.

| Kiểu | Đặc điểm trong Folio | Hợp với |
|---|---|---|
| `study` | Nhiều chữ mỗi trang, lề ghi chú, chú thích sát chữ | Giáo trình, ôn thi (thử trước) |
| `essay` | Chữ có chân giản dị, tiêu đề đậm | Chuyên luận, bài dài |
| `classic` | Canh theo trục giữa, chữ hoa, chữ cái đầu lớn | Kinh điển |
| `novel` | Dàn trang tiểu thuyết, tiêu đề nghiêng | Đọc liền mạch |
| `modern` | Không chân, không thụt đầu dòng, không canh đều | Đọc trên màn hình |
| `antique` | Lối sách khoảng năm 1900 | Tùy sở thích |

`--style` đặt CSS riêng của skill (mặc định `study`), mô phỏng đơn giản 6 tên trên cho trình đọc khác. Đó không phải mã hay phông của Folio. Folio chỉ đọc một phần CSS, nên trong Folio hãy chọn bằng nút Type.

## Giới hạn đã biết

- Folio tự dàn lại EPUB và TXT, nên số trang của Folio **không** phải số trang in. Trích dẫn theo `[tr. N]` hoặc theo bản PDF.
- Folio không có quy tắc ngắt âm tiết tiếng Việt. Khai báo `vi` giúp nó không áp quy tắc ngôn ngữ khác lên EPUB. TXT không khai báo được ngôn ngữ.
- Với TXT, Folio đổi ` - ` thành ` — ` khi hiển thị. Cần giữ nguyên dấu thì dùng EPUB hoặc PDF.
- Folio đặt chú thích ở chân trang. Liên kết bấm được dành cho trình đọc EPUB khác.
- Đoạn văn bị cắt giữa hai trang được nối lại khi trang trước không kết thúc bằng dấu câu và trang sau bắt đầu bằng chữ thường. Đoạn bắt đầu bằng chữ hoa hay chữ số ở đầu trang sẽ bị tách; soát lại nếu cần.
- Sách lấy từ mô hình Markdown, chưa qua Semantic Page Model mà `scan-to-ebook` quy định cho bản EPUB chính thức.
- Mã của Folio không thấy giấy phép: không chép vào skill này.
