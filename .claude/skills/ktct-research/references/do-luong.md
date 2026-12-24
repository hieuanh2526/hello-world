# Đo phạm trù mácxít bằng số liệu thống kê

Tài khoản quốc gia không được lập theo phạm trù của Mác. Mọi con số *m′* hay *p′* đều là kết quả của một phép ánh xạ, nên phép ánh xạ phải nằm trong bài, không nằm trong chú thích.

## Công thức

| Đại lượng | Công thức | Lưu ý |
|---|---|---|
| Tỷ suất giá trị thặng dư | m′ = m / v | *v* chỉ gồm tiền công lao động sản xuất |
| Cấu tạo c/v (dòng) | (tiêu hao trung gian + khấu hao) / v | Là số thay thế. Cấu tạo hữu cơ là cấu tạo giá trị *trong chừng mực* nó phản ánh cấu tạo kỹ thuật |
| Tỷ suất lợi nhuận | p′ = m / tư bản ứng trước | Tư bản ứng trước là tồn lượng, gồm cả tư bản cố định chưa hao mòn |
| Tỷ suất trên chi phí (dòng) | m / (c + v) = m′ / (1 + c/v) | Chỉ trùng p′ khi toàn bộ tư bản chu chuyển đúng một vòng trong năm |

Hai nhầm lẫn thường gặp: coi m′ là p′; và gọi tỷ suất trên chi phí là "tỷ suất lợi nhuận".

## Ánh xạ

| Phạm trù | Số liệu gần nhất | Vấn đề |
|---|---|---|
| Giá trị mới (v + m) | Giá trị gia tăng trừ khấu hao | Có ngành chỉ phân phối lại giá trị |
| v | Thu nhập của người lao động trong ngành sản xuất | Gồm cả lương quản lý; phải cộng phần tiền công ngầm trong thu nhập hỗn hợp |
| m | Giá trị mới trừ v | Gồm lợi nhuận, lãi, địa tô, thuế và chi phí của khu vực phi sản xuất |
| c (dòng) | Tiêu dùng trung gian + khấu hao | Khấu hao kế toán khác hao mòn kinh tế |
| Tư bản cố định ứng trước | Tồn lượng vốn (PIM) | Nhạy với tỷ lệ khấu hao và vốn ban đầu |

Công trình nền cho cách ánh xạ này là Shaikh và Tonak (1994), *Measuring the Wealth of Nations: The Political Economy of National Accounts*, Cambridge University Press. Rotta và Kumar (2023), "Was Marx Right? Development and Exploitation in 43 Countries, 2000–2014", *Structural Change and Economic Dynamics*, áp dụng cho nhiều nước bằng bảng I-O thế giới. Đọc nguyên tác trước khi dẫn.

## Quyết định 1: lao động sản xuất

| Phương án trong script | Giá trị mới | v |
|---|---|---|
| **rộng** | Mọi ngành | Tiền công mọi ngành |
| **hẹp** | Ngành sản xuất + thương mại | Tiền công ngành sản xuất |

Ở phương án hẹp, thương mại không tạo giá trị nhưng giá trị gia tăng của nó là phần thặng dư chuyển từ sản xuất sang, nên vẫn nằm trong tổng. Tiền công thương mại được trả từ *m*. Tài chính, bất động sản và quản lý nhà nước bị loại.

Đây là bản **rút gọn** của cách làm Shaikh–Tonak. Nó bỏ qua phần thặng dư mà ngành sản xuất trả cho tài chính, thương mại dưới dạng tiêu dùng trung gian, và bỏ qua lao động phi sản xuất nằm bên trong ngành sản xuất. Bài công bố nên làm bản đầy đủ từ bảng I-O. Vận tải, giáo dục, y tế tư nhân là ca tranh cãi: nêu cách xếp và thử cách kia.

## Quyết định 2: thu nhập hỗn hợp

Thu nhập của hộ và lao động tự làm gồm cả công lao động lẫn lợi tức tài sản. Script tính với tỷ lệ quy về tiền công 0, 2/3 và 1. Cách khác là gán cho lao động tự làm mức lương của lao động làm công cùng ngành; làm việc này trước rồi nhập kết quả vào `cong_ngam`.

Cần cân nhắc thêm về lý luận: sản xuất hàng hóa giản đơn của hộ không phải quan hệ tư bản – làm thuê. Có thể tách hẳn khu vực hộ ra và chỉ tính *m′* cho khu vực có lao động làm thuê. Nêu lựa chọn này trong bài.

## Quyết định 3 và 4

- Có tồn lượng vốn thì báo m/K và nói rõ mẫu số thiếu tư bản lưu động ứng trước. Không có thì chỉ báo tỷ suất trên chi phí, gọi đúng tên.
- Số đo theo giá cả ngầm giả định tổng giá cả tương ứng với tổng giá trị ở cấp nền kinh tế. Ở cấp ngành, chênh lệch *m′* theo giá cả lẫn cả phân phối lại giữa các ngành: **không xếp hạng "mức bóc lột" của ngành từ số này**. Muốn so ngành thì tính hệ số giá trị lao động từ ma trận Leontief.

## Dữ liệu cho Việt Nam

| Nguồn | Dùng cho | Kiểm tra trước |
|---|---|---|
| Bảng cân đối liên ngành (I-O) của cơ quan thống kê quốc gia | Tiêu hao trung gian, cấu phần giá trị gia tăng | Năm bảng, giá cơ bản hay giá người sản xuất, nhập khẩu có tách không |
| Niên giám, tài khoản quốc gia | Chuỗi năm | Các lần đánh giá lại quy mô GDP làm gãy chuỗi |
| Điều tra lao động việc làm | Tiền công, số lao động làm công và tự làm | Tiền công tiền mặt hay cả bảo hiểm |
| Điều tra doanh nghiệp | Vốn, lao động, lợi nhuận khu vực doanh nghiệp | Không có hộ kinh doanh; không ngoại suy cho toàn nền kinh tế |
| OECD ICIO, ADB MRIO | So sánh nước, trao đổi không ngang giá | Số Việt Nam là ước tính cân đối lại, khác bảng gốc |

Cột "thặng dư" trong bảng I-O có thể đã gộp thu nhập hỗn hợp. Đọc phần giải thích của bảng; nếu gộp thì phải tách trước khi tính, nếu không *m′* bị thổi phồng.

## Bảng độ nhạy

Mỗi kết quả chính đi kèm bảng 2 × 3 (ranh giới × thu nhập hỗn hợp), rồi nói câu nào đúng ở **mọi** ô và câu nào chỉ đúng ở một số ô. So sánh qua các năm phải giữ một phương án.
