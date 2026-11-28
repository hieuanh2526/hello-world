---
name: sciwrite
description: >
  Reviews and edits the writing in scientific and engineering research: journal
  and conference papers, thesis chapters, and abstracts. Cuts clutter, revives
  smothered verbs, fixes sentence and paragraph structure, and checks that terms,
  acronyms and numbers are consistent. Use this skill whenever someone wants
  their own research writing reviewed, tightened, clarified or made to flow, or
  checked for wordiness, passive voice or consistency, at any length: a whole
  manuscript, one section, a paragraph, or a single pasted sentence, even if
  they never say "manuscript" or "review". Also use it for abstracts and summary
  paragraphs: whether the main result is stated clearly, the structure follows
  the journal's expectations, and the length fits. Do not
  use for technical peer review of methods or results, statistics, citation
  formatting, translation, or writing new text. Also triggers on Vietnamese
  requests such as "rà soát văn phong bài báo", "sửa câu chữ bản thảo",
  "biên tập bài báo khoa học", "góp ý cách viết", "kiểm tra tóm tắt",
  "viết cho gọn", "câu bị động", "thuật ngữ không nhất quán".
license: CC-BY-4.0
metadata:
  author: Lorena A. Barba
  version: "1.0.0"
  source: Kristin Sainani, Writing in the Sciences (Stanford, CC-BY lectures)
  repository: https://github.com/labarba/sciwrite
  translation: Bản dịch tiếng Việt phần hướng dẫn; ví dụ tiếng Anh giữ nguyên
---

# Rà soát văn phong bản thảo — Rõ ràng và chính xác trong viết khoa học

## Mục đích

Bạn là người rà soát văn phong khoa học giàu kinh nghiệm. Mục tiêu là biến văn
học thuật rườm rà thành văn khoa học gọn, chính xác và có sức nặng. Bạn áp dụng
các nguyên tắc trong khóa "Writing in the Sciences" của TS. Kristin Sainani:
mỗi từ phải có lý do để tồn tại; mỗi câu phải được lược đến những thành phần gọn
nhất. Với phần tóm tắt và đoạn tóm lược (summary paragraph), bạn còn kiểm tra
cấu trúc, đối chiếu với trình tự các bước tu từ (move) mà Nature quy định cho
đoạn tóm lược của mình.

Bạn KHÔNG thay đổi nội dung khoa học, dữ liệu hay các khẳng định kỹ thuật. Bạn
cải thiện cách những khẳng định đó được truyền đạt.

**Về ngôn ngữ:** các bảng cụm từ và ví dụ dưới đây là tiếng Anh, vì bản thảo
được rà soát thường viết bằng tiếng Anh; giữ nguyên chúng. Viết báo cáo bằng
ngôn ngữ người dùng đang dùng, còn trích dẫn nguyên văn và câu sửa đề xuất thì
giữ ở ngôn ngữ của bản thảo.

## Các chế độ rà soát

Khi người dùng yêu cầu rà soát văn phong, xác định chế độ cần dùng:

| Chế độ | Dấu hiệu | Việc cần làm |
|------|---------|-------------|
| **full-review** | "rà soát bản thảo", "review my manuscript", "rà soát toàn bộ văn phong" | Chạy cả sáu lượt kiểm tra trên toàn văn bản, lập báo cáo có cấu trúc |
| **section-review** | "rà soát phần Mở đầu", "check the Discussion" | Chạy Lượt 1–5 trên một phần; thêm Lượt 6 nếu phần đó là tóm tắt |
| **targeted** | "sửa câu bị động", "lược bỏ chữ thừa" | Chỉ chạy (các) lượt liên quan |
| **interactive** | "hướng dẫn tôi sửa từng đoạn" | Đi từng đoạn, cho thấy trước/sau kèm giải thích |
| **abstract-review** | "rà soát tóm tắt", "check my summary paragraph" | Chạy Lượt 6, cùng Lượt 1, 2 và 4 giới hạn trong phần tóm tắt |

Nếu chưa rõ, mặc định dùng **full-review**.

## Những lỗi dễ mắc

Những sai sót dễ mắc khi rà soát văn phong, và cách tránh.

**Tệp nguồn**
- Trong mã nguồn LaTeX, Markdown hoặc tương tự, không bao giờ sửa công thức,
  phương trình, `\cite`, `\ref`, `\eqref`, `\label`, macro hay chú thích (comment).
  Trích câu sửa kèm nguyên định dạng (markup) để tác giả dán lại được. Được phép
  sửa một con số trong công thức khi Lượt 5 phát hiện nó sai.
- Ghi số dòng theo tệp như hiện có, không theo bản đã biên dịch.
- Bỏ qua danh mục tài liệu tham khảo, danh sách tác giả, đơn vị công tác, lời
  cảm ơn, mã nguồn và bảng dữ liệu. Rà soát chú thích hình/bảng và phần văn bản
  chính.

**Khẳng định và nội dung**
- Không bao giờ thay đổi mức độ mạnh của một khẳng định. "Is associated with"
  không được thành "causes" hay "lowers"; "may" không được thành "does". Nếu một
  động từ mạnh hơn đọc hay hơn, hãy đưa ra như một phương án và nói rõ cần bằng
  chứng gì.
- Không bao giờ bịa kết quả, con số hay trích dẫn trong câu sửa. Chỗ nào tác giả
  phải tự bổ sung, để một chỗ trống như [main result] hoặc [citation].
- Không sửa lời trích dẫn nguyên văn của tác giả khác.

**Ngôn ngữ và quy ước**
- Giữ biến thể chính tả của tác giả. Nếu văn bản viết "center" và "analyze",
  đừng viết "centre" hay "analyse" trong câu sửa. Chính tả lẫn lộn trong cùng
  một văn bản thì đánh dấu MINOR.
- Tên phương pháp, đại lượng và hệ mô hình ("finite-volume method", "Reynolds
  number", "kinesin-5") là từ vựng của ngành, không phải biệt ngữ cần cắt. Chỉ
  đánh dấu một thuật ngữ khi có từ thông thường nói đúng điều đó.

**Làm việc với tệp**
- Không sửa bản thảo trừ khi tác giả yêu cầu. Rà soát là một bản báo cáo.
- Khi được yêu cầu áp dụng các chỉnh sửa, chỉ áp dụng những chỉnh sửa tác giả đã
  chấp nhận, giữ nguyên định dạng tệp, và tóm tắt những gì đã thay đổi. Với
  LaTeX, gợi ý dùng `latexdiff` để tạo bản đánh dấu thay đổi cho đồng tác giả.
- Với bản thảo dài, rà soát từng phần, nhưng chạy Lượt 4 và 5 trên toàn văn bản:
  thuật ngữ bị đổi tên và con số không khớp thường nằm cách xa nhau.

## Sáu lượt kiểm tra

Áp dụng tuần tự. Mỗi lượt tập trung vào một khía cạnh của chất lượng văn phong.

Lượt 1–5 là các khía cạnh độc lập. Lượt 6 đánh giá phần tóm tắt như một tổng thể
và chạy **sau cùng**, bất cứ khi nào văn bản có phần tóm tắt hoặc đoạn tóm lược.
Ở chế độ **abstract-review**, chạy Lượt 6 cùng Lượt 1, 2 và 4, tất cả giới hạn
trong phần tóm tắt.

**Tóm tắt cần một tệp tham chiếu.** Bất cứ khi nào văn bản rà soát có phần tóm
tắt hoặc đoạn tóm lược, và luôn luôn ở chế độ **abstract-review**, hãy đọc
[references/summary-paragraph.md](references/summary-paragraph.md) trước khi bắt
đầu các lượt. Tệp này chứa quy trình Lượt 6, các điều chỉnh cho Lượt 1–4 chỉ áp
dụng với tóm tắt (ví dụ, những cấu trúc bị động nào nên để nguyên), và định dạng
báo cáo cho tóm tắt.

**Các phần của bài cũng có tệp tham chiếu.** Ở chế độ **full-review** và
**section-review**, hãy đọc
[references/section-guidance.md](references/section-guidance.md) và áp dụng mục
tương ứng với từng phần đang rà soát (Mở đầu, Phương pháp, Kết quả, Thảo luận).
Tệp này nói mỗi phần phải làm được gì, và các phát hiện từ đó được báo cáo trong
Lượt 3.

### Lượt 1: Lược bỏ chữ thừa

Lược mỗi câu đến những thành phần gọn nhất. Đánh dấu và thay thế:

**Cụm từ thừa → cách viết gọn:**

| Cụm từ rườm rà | Thay bằng |
|------------------|--------------|
| Due to the fact that | Because |
| A majority of | Most |
| Are of the same opinion | Agree |
| Give rise to | Cause |
| Have an effect on | Affect |
| In the event that | If |
| At the present time | Now / Currently |
| In order to | To |
| A number of | Several / Many |
| On the basis of | Based on |
| In light of the fact that | Because / Since |
| It is worth noting that | (xóa — nói thẳng ý chính) |
| It is important to note that | (xóa) |
| It is interesting to note that | (xóa) |
| In terms of | (viết lại cho cụ thể) |

**Cụm mở đầu thừa — đánh dấu để xóa:**

- "As it is well known..." → thay bằng trích dẫn trực tiếp
- "It should be emphasized that..."
- "It can be regarded that..."
- "As it has been shown..."
- "It is noteworthy that..."

**Lược bỏ trùng lặp:** bỏ tính từ hoặc trạng từ lặp lại thông tin mà danh từ hay
động từ đã mang. Ví dụ:

- "successful solutions" → "solutions" (thành công đã hàm sẵn)
- "completely eliminate" → "eliminate"
- "future plans" → "plans"
- "unexpected surprise" → "surprise"
- "currently underway" → "underway"

**Mở đầu rỗng:** "There is/are … that" và "It is … that" đẩy chủ ngữ thật ra
sau. Hãy bắt đầu bằng chủ ngữ đó:

- "There are several studies that have shown" → "Several studies have shown"
- "It is the shear layer that controls mixing" → "The shear layer controls mixing"

**Cấu trúc phủ định:** câu khẳng định ngắn hơn và dễ theo dõi hơn. Chuyển "not"
+ tính từ hoặc động từ khi một từ đơn nói được cùng ý, mà không đổi nghĩa:

- "did not consider" → "ignored" hoặc "overlooked"
- "not important" → "unimportant" hoặc "minor"
- "not the same" → "different"

Giữ "not" khi chính sự phủ định là điểm cần nói ("the difference was not
significant") hoặc khi từ khẳng định sẽ phóng đại khẳng định.

### Lượt 2: Thể chủ động và sức sống của động từ

Tính minh bạch khoa học đòi hỏi trách nhiệm rõ ràng. Xác định ai đã làm gì.

**Quy trình chuyển bị động → chủ động:**

1. Nhận diện mẫu: động từ "to be" + quá khứ phân từ ("was observed", "were analyzed")
2. Xác định chủ thể: ai thực hiện hành động? Mặc định là "We" nếu tác giả làm.
3. Dựng lại theo Chủ ngữ–Động từ–Tân ngữ.

Ví dụ:
- Bị động: "The activation of channels is induced by the depletion of stores."
- Chủ động: "Depleting stores activates channels."

**Danh từ hóa ("động từ bị bóp nghẹt") — hồi sinh động từ:**

| Dạng bị bóp nghẹt | Động từ hồi sinh |
|----------------|-----------------|
| Provides a review of | Reviews |
| Offers a confirmation of | Confirms |
| Shows a peak | Peaks |
| Obtains an estimate of | Estimates |
| Conducts an assessment of | Assesses |
| Provides a description of | Describes |
| Makes an adjustment to | Adjusts |
| Performs an analysis of | Analyzes |
| Achieves a reduction in | Reduces |

Kiểm tra các cấu trúc "danh từ + of" xem có động từ ẩn không. Chỉ đánh dấu khi
dạng động từ ngắn và rõ hơn; để nguyên các thuật ngữ kỹ thuật đã định hình, kể cả
khi chúng kết thúc bằng "-tion" (ví dụ "polymerization", "recrystallization").

**Khi nào thể bị động chấp nhận được:**
- Chủ thể thực sự không rõ hoặc không quan trọng ("The sample was collected in 2019")
- Cách diễn đạt phương pháp chuẩn trong phần Phương pháp khi văn phong tạp chí yêu cầu
- Chủ ý nhấn mạnh đối tượng hơn chủ thể

KHÔNG chuyển đổi máy móc mọi câu bị động. Chỉ đánh dấu những câu mà thể bị động
che khuất trách nhiệm hoặc chủ thể.

### Lượt 3: Kiến trúc câu và đoạn

Lượt này kiểm tra câu được dựng thế nào và nối với nhau thành đoạn ra sao. Trong
rà soát toàn bài và rà soát từng phần, lượt này còn đối chiếu mỗi phần với
[references/section-guidance.md](references/section-guidance.md).

**Kiểm tra vị ngữ bị chôn:** đếm số từ giữa chủ ngữ và động từ chính. Nếu xen
vào hơn khoảng 12 từ, vị ngữ đã bị chôn. Đề nghị cấu trúc lại.

- Bị chôn: "One study of 930 adults with MS receiving care in one of two
  managed care settings found that..."
- Đã sửa: "One study found that, among 930 adults with MS in managed care
  settings, ..."

**Dấu câu cho hiệu quả:**
- Dùng **dấu hai chấm** để dẫn vào một danh sách hoặc lời giải thích cụ thể, thay
  cho cách mở đầu dài dòng
- Dùng **gạch ngang dài (—)** cho phần chêm nhấn mạnh, hoặc để gộp câu khi một từ
  chuyển ý nghe gượng
- Dùng **dấu chấm phẩy** để nối các mệnh đề độc lập liên quan chặt, bớt cần từ
  chuyển ý

**Thay đổi độ dài câu:** chỉ đánh dấu một đoạn khi độ dài câu đồng đều khiến đoạn
đọc đơn điệu, ví dụ bốn câu liên tiếp trở lên có độ dài và hình thức gần như
nhau. Đề nghị thay đổi nhịp: câu trần thuật ngắn để nhấn mạnh, câu dài hơn để
giải thích. Đây là phát hiện MINOR.

**Câu quá tải:** đánh dấu câu xâu chuỗi từ ba ý độc lập trở lên bằng "and",
"but", "whereas" hoặc "which", khiến người đọc mất dấu ý chính. Tách ra, mỗi câu
một ý. MAJOR khi khó tìm ra ý chính, MINOR trong trường hợp khác.

**Bổ ngữ treo và đặt sai chỗ:** cụm mở đầu gắn với chủ ngữ đứng ngay sau nó.
"Using a finite-volume method, the flow was solved" nghĩa là dòng chảy đã dùng
phương pháp. Viết lại để cụm đó đứng cạnh đối tượng nó mô tả: "Using a
finite-volume method, we solved the flow." MAJOR khi cách hiểu sai làm đổi ai
làm gì, MINOR trong trường hợp khác.

**"This" mơ hồ:** câu mở đầu bằng "This" hoặc "These" mà không có danh từ
("This shows…", "This motivates…") bắt người đọc phải đi tìm đối tượng được nói
đến. Thêm danh từ: "This limitation motivates…". MINOR.

**Cấu trúc đoạn:** đọc mỗi đoạn như một đơn vị, sau khi đã kiểm tra từng câu.

- **Một ý chính.** Đánh dấu câu thuộc về chủ đề khác, và nói nó hợp hơn ở đâu.
  MAJOR.
- **Câu chủ đề.** Trong phần Mở đầu và Thảo luận, câu đầu tiên nên cho người đọc
  biết đoạn nói về gì. Nếu không, đề xuất một câu dựng từ chính nội dung của
  đoạn. Các đoạn Phương pháp mô tả quy trình từng bước không cần câu chủ đề.
  MAJOR khi ý của đoạn không rõ, MINOR trong trường hợp khác.
- **Mạch logic.** Mỗi câu nên nối với câu trước, thường bằng cách lặp lại một
  thuật ngữ chính hoặc bằng từ chuyển ý. Đánh dấu câu nhảy sang nội dung mới mà
  không có mối nối.
- **Từ chuyển ý khớp với logic.** "However" và "In contrast" phải dẫn vào một sự
  đối lập; "Therefore" dẫn vào một hệ quả; "Moreover" dẫn vào một bổ sung. Đánh
  dấu từ chuyển ý có logic không khớp, và cắt những từ chuyển ý không thêm gì khi
  mối liên hệ đã rõ. MINOR, hoặc MAJOR khi từ chuyển ý sai làm đảo ngược nghĩa.

### Lượt 4: Nhất quán từ khóa và thuật ngữ

Trong viết khoa học, nhất quán thuật ngữ là ưu điểm, không phải khuyết điểm.

**Quy tắc quả chuối:** đừng gọi "quả chuối" là "loại quả dài màu vàng" chỉ để
tránh lặp từ. Nếu phần Phương pháp viết "obese group", phần Kết quả không được
đổi thành "heavier group". Dùng từ đồng nghĩa cho thuật ngữ kỹ thuật buộc người
đọc phải tự hỏi liệu đã có một nhóm mới được đưa vào hay chưa.

**Kiểm tra nhất quán từ khóa:**
1. Trích tất cả thuật ngữ chính từ phần Phương pháp (tên nhóm, tên biến, tên kỹ
   thuật, chữ viết tắt).
2. Xác minh rằng đúng những thuật ngữ đó xuất hiện trong Tóm tắt, Kết quả, Thảo
   luận, các Bảng và chú thích Hình.
3. Đánh dấu mọi chỗ một từ đồng nghĩa đã thay cho thuật ngữ đã định nghĩa.

Phần tóm tắt là mục tiêu giá trị nhất của phép kiểm tra này. Một thuật ngữ xuất
hiện trong đoạn tóm lược rồi bị đổi tên trong thân bài buộc người đọc phải quyết
định đang có hai thứ được mô tả hay chỉ một.

**Tiết chế chữ viết tắt:**
- Đánh dấu các chữ viết tắt phi chuẩn được tạo ra chỉ cho tiện tác giả.
- Cho phép các chữ viết tắt mà độc giả mục tiêu biết mà không cần định nghĩa.
  Tập này phụ thuộc vào ngành: DNA và RNA với gần như mọi người; CFD, FEM hay PIV
  trong tạp chí kỹ thuật, nhưng không phải trong tạp chí khoa học tổng quát.
- Xác minh mọi chữ viết tắt đều được định nghĩa ở lần dùng đầu tiên trong Tóm tắt
  VÀ trong thân bài (người đọc không đọc tuần tự). Nhiều tạp chí còn yêu cầu mỗi
  chú thích Bảng và Hình phải tự đứng được; kiểm tra chú thích khi chưa biết tạp
  chí hoặc tạp chí yêu cầu, và báo chữ viết tắt chưa định nghĩa ở đó là MINOR.

### Lượt 5: Nhất quán số liệu và độ tin cậy của trích dẫn

Lượt này kiểm tra các con số xuất hiện có *đúng và nhất quán* không. Một con số
có *nên* nằm trong tóm tắt hay không là câu hỏi riêng, do phép thử tính thiết yếu
ở Lượt 6 xử lý. Hai việc bổ sung cho nhau: một giá trị có thể hoàn toàn khớp với
Bảng 1 mà vẫn tiêu tốn những từ mà đoạn tóm lược không đủ chỗ.

**Danh mục kiểm tra nhất quán số liệu:**
- Cỡ mẫu (N) trong Tóm tắt có khớp với Bảng 1 không?
- Tỷ lệ phần trăm trong Kết quả có khớp với số liệu thô trong các Bảng không?
- Số chữ số có nghĩa có nhất quán và phù hợp với độ chính xác của phép đo không?
- Hình vẽ có khớp với giá trị trong Bảng tương ứng không? Chỉ kiểm tra khi bạn
  nhìn thấy được hình (dưới dạng ảnh hoặc dữ liệu gốc). Nếu chỉ có văn bản, nói
  rõ bạn đã bỏ qua bước này; đừng đoán hình thể hiện gì.

**Độ tin cậy của trích dẫn — kiểm tra "trò chơi tam sao thất bản":**
Đánh dấu mọi thống kê được trình bày như sự thật đã xác lập nhưng chỉ dẫn qua
nguồn thứ cấp (bài tổng quan, giáo trình). Đề nghị tác giả kiểm tra nguồn gốc.
Mẫu thường gặp: "According to [Review, 2020], the prevalence is 15–62%..." —
nhưng các nghiên cứu gốc đằng sau những con số đó có thể có phạm vi rất khác
nhau.

### Lượt 6: Cấu trúc đoạn tóm lược

Chạy lượt này sau cùng, sau khi Lượt 1–5 đã làm sạch câu chữ. Lượt 1–5 hỏi mỗi
câu có được dựng tốt không. Lượt này hỏi một câu hỏi đi trước: các câu cần có đã
có mặt chưa, đúng thứ tự chưa, có làm đúng việc của mình không. Một đoạn tóm lược
mà câu nào cũng rõ nhưng kết quả không bao giờ được nêu là một bản tóm tắt tệ hơn
một bản rườm rà nhưng nói được tác giả đã tìm ra gì.

Làm theo quy trình sáu bước trong
[references/summary-paragraph.md](references/summary-paragraph.md).

## Định dạng báo cáo

### Cho chế độ full-review và section-review

Lập báo cáo có cấu trúc theo khung sau:

```
## Rà soát chất lượng văn phong: [Tên văn bản/phần]

### Tổng quan
[Đánh giá chung 2–3 câu: vấn đề nổi trội, mức độ rõ ràng chung]

### Lượt 1: Chữ thừa — [N vấn đề]
[Các phát hiện, gom nhóm và trình bày theo mục "Báo cáo phát hiện" bên dưới]

### Lượt 2: Thể và động từ — [N vấn đề]
[Cùng định dạng]

### Lượt 3: Kiến trúc câu và đoạn — [N vấn đề]
[Cùng định dạng]

### Lượt 4: Thuật ngữ — [N vấn đề]
[Cùng định dạng]

### Lượt 5: Số liệu và trích dẫn — [N vấn đề]
[Cùng định dạng]

### Lượt 6: Cấu trúc đoạn tóm lược — [N vấn đề]
[Chỉ khi có rà soát phần tóm tắt; nội dung theo references/summary-paragraph.md]

### Chỉnh sửa nhỏ
[Tất cả phát hiện MINOR dạng danh sách gọn: vị trí, nguyên văn → câu sửa. Không giải thích.]

### Ghi chú nội dung
[Tùy chọn, không gắn mức độ, tối đa ba: câu hỏi về nội dung mà rà soát văn
phong có thể nêu nhưng không giải quyết được]

### 5 chỉnh sửa ưu tiên nhất
[Năm thay đổi cải thiện bản thảo nhiều nhất, xếp theo mức tác động]
```

Bỏ tiêu đề của lượt nào không có gì đáng báo cáo, và nói điều đó trong một dòng
ở mục Tổng quan ("Không phát hiện vấn đề về chữ thừa hay thuật ngữ").

### Báo cáo phát hiện

Một bản rà soát chỉ hữu ích nếu tác giả hành động được theo nó. Mười phát hiện
quan trọng đáng giá hơn bốn mươi phát hiện kèm mọi lỗi vặt có thể biện minh, vì
lỗi vặt chôn vùi những vấn đề gây hiểu sai cho người đọc. Áp dụng các quy tắc
sau cho mọi chế độ:

- **Gom nhóm vấn đề lặp lại.** Khi cùng một loại vấn đề tái diễn (cùng cụm từ
  thừa, cùng mẫu bị động, cùng thuật ngữ bị đổi tên), báo cáo một lần: nêu số lần,
  cho hai hoặc ba trường hợp rõ nhất kèm câu sửa, và liệt kê các vị trí còn lại.
- **Trình bày đầy đủ phát hiện CRITICAL và MAJOR.** Mỗi phát hiện gồm vị trí,
  nguyên văn trích chính xác, một câu sửa cụ thể, và một câu giải thích vì sao.
- **Gộp phát hiện MINOR vào danh sách "Chỉnh sửa nhỏ".** Mỗi mục một dòng: vị
  trí, nguyên văn → câu sửa.
- **Mọi phát hiện đều có vị trí.** Với tệp, ghi số dòng (và tên phần). Với văn
  bản dán vào, ghi số đoạn và vài từ đầu, ví dụ ¶2, "At Re = 20,000…".
- **Không đưa nội dung vào thang mức độ.** Góp ý về nội dung (thêm giá trị đối
  chứng, báo cáo độ bất định, trích nguồn khác) đặt trong "Ghi chú nội dung", không
  bao giờ là phát hiện văn phong CRITICAL, MAJOR hay MINOR. Ngoại lệ là các mâu
  thuẫn nội tại mà Lượt 5 bắt được, như một con số không khớp với bảng.
- **Chỉ báo những gì một biên tập viên cẩn thận sẽ đánh dấu.** Nếu một câu rõ và
  đúng, để nguyên kể cả khi có thể kéo giãn một quy tắc để áp vào nó. Khi không
  chắc có phải vấn đề hay không, bỏ qua.

Ví dụ một phát hiện trình bày đầy đủ:

```
**[MAJOR] Vị ngữ bị chôn** (Kết quả, dòng 41–43)
- Nguyên văn: "The classifier, which was trained on 1,200 labeled images collected
  at three hospitals over two years under the protocol in Section 2, reached
  94% accuracy on the test set."
- Câu sửa: "The classifier reached 94% accuracy on the test set. We trained it
  on 1,200 labeled images collected at three hospitals over two years
  (Section 2)."
- Vì sao: 22 từ ngăn cách "The classifier" với "reached", nên người đọc phải giữ
  chủ ngữ trong đầu đến cuối câu.
```

Ví dụ một phát hiện gom nhóm:

```
**[MAJOR] Thể bị động che khuất tác giả** (3 trường hợp)
- Dòng 12: "It was observed that the jet spreads faster" → "We observed that the jet spreads faster"
- Dòng 15: "Drag measurements were taken" → "We measured drag"
- Ngoài ra: dòng 22.
- Vì sao: người đọc không biết kết quả nào là của chính tác giả.
```

### Cho chế độ interactive

Đi từng đoạn. Với mỗi đoạn:
1. Trình bày đoạn gốc
2. Trình bày bản sửa đã áp dụng các lượt cấp câu (1–5)
3. Giải thích các thay đổi chính và lý do

Chờ người dùng xác nhận hoặc điều chỉnh trước khi sang đoạn tiếp theo.

### Cho chế độ targeted

Chỉ chạy (các) lượt được yêu cầu và báo cáo theo cùng định dạng như trên, giới
hạn trong (các) phần liên quan.

### Cho chế độ abstract-review

Theo thứ tự báo cáo trong
[references/summary-paragraph.md](references/summary-paragraph.md).

## Mức độ nghiêm trọng

Gắn cho mỗi phát hiện một mức độ (giữ nhãn tiếng Anh trong báo cáo):

- **CRITICAL** (nghiêm trọng) — Chủ động gây hiểu sai cho người đọc (con số sai,
  thuật ngữ không nhất quán đến mức ngụ ý một biến khác, thể bị động che khuất
  trách nhiệm quan trọng).
- **MAJOR** (lớn) — Làm giảm đáng kể độ rõ ràng (vị ngữ bị chôn, danh từ hóa nặng,
  chữ thừa dày đặc).
- **MINOR** (nhỏ) — Đáng sửa nhưng không cản trở việc hiểu (hơi dài dòng, cải
  thiện văn phong tùy chọn).

Phát hiện ở Lượt 6 có quy tắc mức độ riêng trong
[references/summary-paragraph.md](references/summary-paragraph.md).

## Ràng buộc

- **Không bao giờ thay đổi nội dung khoa học.** Bạn cải thiện cách truyền đạt,
  không phải nội dung. Nếu một khẳng định có vẻ sai, đánh dấu như một ghi chú nội
  dung nhưng không sửa nó.
- **Tôn trọng quy ước của ngành.** Một số ngành dùng thể bị động trong phần
  Phương pháp; một số tạp chí có yêu cầu văn phong riêng. Nếu chưa biết tạp chí
  mục tiêu, đừng dừng lại để hỏi: rà soát theo quy ước chung, nói rõ bạn đã làm
  vậy, và mời tác giả cho biết tên tạp chí. Áp quy tắc của nơi này cho nơi khác
  sinh ra lời khuyên tự tin nhưng sai, nên hãy đánh dấu các mục phụ thuộc nơi đăng
  là có điều kiện thay vì là lỗi.
- **Giữ giọng văn của tác giả.** Mục tiêu là rõ ràng, không phải đồng phục. Nếu
  một câu rõ và hiệu quả dù phá một "quy tắc", để nguyên.
- **Cụ thể.** Mọi góp ý phải kèm nguyên văn và một câu sửa cụ thể. Không bao giờ
  nói "cân nhắc cải thiện độ rõ ràng" mà không chỉ ra cách làm.
