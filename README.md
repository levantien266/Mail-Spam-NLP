# MailScope • Phân loại email rác tiếng Việt và tiếng Anh

Đồ án NLP dùng hai bộ lọc học có giám sát, một bộ chọn ngôn ngữ và giao diện chạy trên thiết bị. Bản tham chiếu được huấn luyện ngày 16/12/2026. Gói này thay thế độc lập bộ khởi động tiếng Anh. Hãy giải nén vào thư mục mới để giữ nguyên các chỉnh sửa cũ.

## Mở ngay

1. Mở **MailScope.html** bằng Chrome hoặc Edge bản mới. Trên Windows cũng có thể mở **START.cmd**. Giao diện mở với hai ô trống. Không cần tài khoản, Internet hay Python để thử.
2. Trong **Nhập email**, dán nội dung và nhập tiêu đề nếu có. Hoặc chọn **Thư mẫu** rồi chọn một trong năm ví dụ. Thao tác chọn mẫu chỉ điền thư, chưa chạy mô hình. Mẫu được nhóm theo ngôn ngữ. Chọn **Về bản nháp** để lấy lại email riêng hoặc **Nhập thư riêng** nếu trước đó chưa có thư.
3. Giữ **Ngôn ngữ email** ở **Tự nhận diện** hoặc chọn thủ công khi thư quá ngắn hay trộn hai ngôn ngữ. Nút **Giao diện VI / EN** ở góc trên chỉ đổi ngôn ngữ hiển thị.
4. Bấm **Phân loại email** hoặc **Ctrl + Enter**. Bước **Kết quả** cho biết nhãn, ngôn ngữ và tối đa năm từ hoặc cụm từ tác động mạnh nhất. Các thanh chỉ so sánh độ lớn trong cùng email. Cột **Nghiêng về** cho biết hướng tác động. Mở **Chi tiết mô hình** để xem điểm, hệ số chặn và đóng góp có dấu. Điểm trên 0 cho nhãn thư rác, từ 0 trở xuống cho nhãn thư thường. Điểm này không phải phần trăm xác suất.
5. Sửa thư hay đổi ngôn ngữ email sẽ ẩn dự đoán cũ. Phân loại lại khi sẵn sàng. **Xóa thư** có thể được **Hoàn tác** trước khi nhập thư khác. Trên điện thoại dùng **Quay lại chỉnh sửa email** để về bước 1. Bản nháp và thao tác hoàn tác chỉ còn trong phiên trang hiện tại. Tải lại, đóng trang hay chuyển mô hình Streamlit có thể xóa bản nháp.
6. Trong **Thực nghiệm**, chọn **Ngôn ngữ dữ liệu**. Mục **Kết quả kiểm tra** cho biết chất lượng khi dùng cả bộ chọn ngôn ngữ và bộ lọc spam. Đổi **Tập chính** hoặc **Nguồn khác**, đọc ma trận nhầm lẫn rồi chọn **Tải kết quả CSV** để lấy số liệu của đúng nguồn. Mục **So sánh mô hình** dùng kiểm định chéo trên tập phát triển. Nút **Tải bảng CSV** tại đây xuất 36 cấu hình của ngôn ngữ đang chọn. Xem **Dữ liệu** để kiểm tra nguồn, tỷ lệ lớp và các bước xử lý.

### Nếu đã có dự án phiên bản trước

Giải nén gói mới vào thư mục riêng. Bản HTML ở thư mục gốc chạy ngay với trọng số tham chiếu. Nếu muốn xem mô hình đã huấn luyện trên máy của bạn, sao chép thư mục **results/final** từ dự án trước sang đúng vị trí ở bản mới. Chỉ cần giữ ba tệp **models.json**, **summary.json** và **validation.csv** của cùng một lần chạy.

- Khi chạy Streamlit, bật **Bản huấn luyện lại / Retrained**. Ứng dụng tự ghép giao diện mới với trọng số của bạn và không ghi đè kết quả cũ.
- Để tạo một HTML riêng dùng giao diện mới và trọng số của bạn, chạy các lệnh dưới đây trong thư mục gốc bản mới. Tệp xuất có tên riêng để giữ nguyên bản cũ.

```powershell
py -3.12 build_web.py results\final MailScope-ca-nhan.html
Start-Process .\MailScope-ca-nhan.html
```


Ứng dụng đọc văn bản thuần, tối đa 500 ký tự cho tiêu đề và 20.000 ký tự cho nội dung. Dùng email có ngôn ngữ chính là tiếng Việt hoặc tiếng Anh. Huấn luyện và đánh giá theo toàn bộ chuỗi từ của từng mẫu dữ liệu. Chưa có tập kiểm tra riêng cho thư trộn ngôn ngữ. Tính năng bỏ dấu giúp xử lý thư gõ không dấu, đồng thời có thể làm mất nghĩa của một số từ. Phân loại là gợi ý để xem xét. Thư được dự đoán là thư thường vẫn có thể chứa nội dung nguy hiểm.

## Công cụ trên Windows

| Tệp | Công việc |
|---|---|
| START.cmd | Mở bản tham chiếu HTML trong trình duyệt mặc định |
| TEST.cmd | Chuẩn bị môi trường và chạy 20 kiểm thử |
| TRAIN.cmd | Tạo môi trường, huấn luyện và mở bản mới ở results/final/MailScope.html |
| GET_DATA.cmd | Tải 9 tệp gốc, kiểm tra SHA-256, làm sạch và tạo CSV chữ cùng danh sách lỗi chính trong local |
| MailScope.html | Một tệp chứa giao diện, hai mô hình, bộ chọn ngôn ngữ và số liệu. Có thể chép riêng sang máy khác |

Ba lệnh liên quan tới Python ưu tiên Python 3.12 64-bit, có nhánh tìm 3.11. Lần đầu cài gói cần Internet. Phiên bản đã dùng trực tiếp là Python 3.12.16 với scikit-learn 1.8.0 trên Linux. Chưa chạy các tệp .cmd trực tiếp trên Windows. Đóng cửa sổ khi quá trình cài đặt hoàn tất hoặc bấm phím theo chỉ dẫn. Huấn luyện đủ 360 lượt kiểm định cùng các phép so sánh bổ sung mất khoảng 2 phút trên máy thử, có thể lâu hơn trên laptop.

## Lệnh PowerShell cho VS Code

Chạy tại thư mục chứa train.py. Nếu đã chạy TEST.cmd hoặc TRAIN.cmd thì có thể bỏ các bước tạo môi trường và cài thư viện.

```powershell
Set-Location 'D:\Projects\MailScope'
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

Chạy so sánh chỉ trên tập phát triển. Kết quả nằm trong results/cv.

```powershell
.\.venv\Scripts\python.exe train.py
```

Khi đã chốt cách chia và lưới tham số, chạy thí nghiệm đầy đủ rồi mở bản vừa huấn luyện. Bản tham chiếu ở thư mục gốc được giữ nguyên.

```powershell
.\.venv\Scripts\python.exe train.py --final
Start-Process .\results\final\MailScope.html
```

Tùy chọn chạy Streamlit. Nếu đã có đủ ba tệp kết quả trong results/final, bật Bản huấn luyện lại / Retrained để dùng mô hình của bạn. Nếu cổng bận, thêm `--server.port 8502`. Dừng bằng Ctrl+C. Nếu trình duyệt không tự mở, dùng địa chỉ được in trong terminal.

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Thử dòng lệnh bằng thư tự viết. predict.py dùng thư viện chuẩn, không cần cài scikit-learn để dự đoán.

```powershell
py -3.12 predict.py --subject "Họp nhóm chiều nay" --body "Cả nhóm gặp nhau ở thư viện để hoàn thiện báo cáo."
py -3.12 predict.py --lang en --subject "Weekly project notes" --body "Please review our draft ahead of the team meeting."
```

Tạo lại dữ liệu đọc được và bảng lỗi trên máy cá nhân. Nên dùng dev để thử nghiệm và chỉ đọc lỗi test sau khi chốt mô hình. Không dùng các lỗi test để chọn lại siêu tham số rồi báo cùng điểm đó như đánh giá độc lập.

```powershell
.\.venv\Scripts\python.exe prepare.py
.\.venv\Scripts\python.exe review.py
.\.venv\Scripts\python.exe review.py --external
.\.venv\Scripts\python.exe train.py --data local\data --out results\tai-tao --final
```

- Nếu chỉ cần hai nguồn chính và phần bổ sung, dùng `prepare.py --main-only`. Chế độ `--final` cần cả hai nguồn ngoài. Dữ liệu đầy đủ dưới dạng mã từ đã nằm trong data.
- Lệnh `review.py` dùng dự đoán tham chiếu, thêm `--source results\final` để xem lỗi lần huấn luyện mới. Nó lưu các cột ghi chú rỗng trong local, tự tăng số nếu tệp cũ tồn tại.
- Muốn thay đổi giao diện, sửa web/index.html, web/style.css hoặc web/app.js, rồi chạy `py -3.12 build_web.py reference MailScope-moi.html`. Tệp mới nhúng cả trọng số và phông chữ. Giữ nguyên web/engine.js nếu chỉ thay đổi cách trình bày.

### Kiểm tra giao diện tùy chọn

Bộ 20 kiểm thử trong TEST.cmd không cần Playwright. Để kiểm tra thêm 5 thư mẫu, 8 độ rộng, hai ngôn ngữ, bản nháp, nút hoàn tác và xuất CSV, có thể cài thêm Playwright trong môi trường đã tạo.

```powershell
.\.venv\Scripts\python.exe -m pip install playwright
.\.venv\Scripts\python.exe -m playwright install chromium
.\.venv\Scripts\python.exe tests\check_web.py
```

## Thiết kế và kết quả

- `prepare.py` kiểm tra nguồn, loại thư rỗng và loại cả nhóm nếu cùng văn bản chuẩn hóa nhưng nhãn mâu thuẫn. Tách tập theo nhóm với seed 42. Xem [SOURCES.md](data/SOURCES.md) để đọc quy tắc chi tiết.
- `text_utils.py` chuẩn hóa Unicode, thay URL, email và số, tách tiếng bằng chuỗi chữ cái, gộp dạng có dấu và không dấu khi mã hóa. Không dùng từ điển tách từ tiếng Việt. Cặp và bộ ba tiếng giữ được một phần ngữ cảnh.
- `experiment.py` dùng MultinomialNB cho ngôn ngữ trên dấu hiệu xuất hiện từ. Hai bộ lọc độc lập chỉ dùng tiêu đề và nội dung. Bốn thuật toán gồm MultinomialNB, ComplementNB, LogisticRegression, LinearSVC. Mỗi thuật toán có ba mức alpha hoặc C, kết hợp ba cách biểu diễn TF-IDF. Từng fold học lại từ điển và IDF từ phần huấn luyện. Không dùng nhãn, nguồn hoặc tên tệp để suy ra spam.
- `train.py` chọn F1 spam trung bình cao nhất trên 5 fold theo ngôn ngữ. Khi bằng nhau ưu tiên precision rồi n-gram ngắn hơn. Thử bỏ dữ liệu bổ sung trên cùng các fold để xem ảnh hưởng. Sau cùng mới đo quy trình đầy đủ có tự nhận diện ngôn ngữ.
- `reference/summary.json` lưu tham số, điểm, số mẫu chưa kết luận, kết quả khi buộc chọn ngôn ngữ và kiểm tra SHA-256. `reference/models.json` chứa trọng số, IDF và hệ số chặn. `predict.py` và `web/engine.js` dùng cùng công thức. Không yêu cầu tải pickle hoặc dịch qua API.
- `reference/validation.csv` lưu 72 dòng. Các bảng predictions cho biết nhãn thật, bộ lọc được chọn, dự đoán tự động và khi ép đúng bộ lọc. Giá trị -1 hoặc NA nghĩa là chưa nhận ra đặc trưng nào. Điểm `all_rows` coi trường hợp này là không gắn cờ. Điểm ở cấp ngoài của từng mục evaluation chỉ tính mẫu đã nhận nhãn. Các bảng dưới đây và trên web dùng **all_rows**.

| Tập | N | Accuracy | Precision | Recall | F1 spam | Báo nhầm | Spam chưa bắt |
|---|---:|---:|---:|---:|---:|---:|---:|
| Việt · HienVuu | 878 | 91,23% | 93,38% | 83,19% | 87,99% | 20 | 57 |
| Anh · SpamAssassin | 1.169 | 97,78% | 97,65% | 94,87% | 96,24% | 8 | 18 |
| Việt · DSS | 244 | 70,90% | 85,19% | 62,59% | 72,16% | 16 | 55 |
| Anh · Enron1 | 4.646 | 76,97% | 61,01% | 74,13% | 66,93% | 692 | 378 |

Trong 18 spam tiếng Anh chưa phát hiện trên tập chính có 15 thư bị đoán là thư thường và 3 thư chưa có kết luận. Trên Enron1, một thư thường không có kết luận. Thư mô phỏng chỉ ở phần học. Trên cùng cấu hình, khi thêm dữ liệu bổ sung, F1 kiểm định trung bình tăng từ 97,60% lên 97,85% với tiếng Anh và giảm nhẹ từ 91,42% xuống 91,35% với tiếng Việt. Mục đích của bổ sung là đưa thêm tình huống thư ngắn vào tập học. Chưa có bằng chứng cho thấy cách này cải thiện F1 tiếng Việt nói chung.

## Phạm vi sử dụng

Dùng cho học tập và thí nghiệm tại máy. Bộ dữ liệu không đại diện cho mọi hộp thư, nhãn do các nguồn cung cấp và chưa được xác minh thủ công toàn bộ. Điểm ngoài nguồn thấp hơn rõ rệt. Không tích hợp tự xóa thư. Không công bố thư gốc hay thư mục local. Khi nộp bài, ghi nguồn, các phần được hỗ trợ và kết quả tự chạy.

Tài liệu kỹ thuật tham khảo gồm [TF-IDF](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html), [chia tập theo nhóm](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.StratifiedGroupKFold.html), [tránh rò rỉ](https://scikit-learn.org/stable/common_pitfalls.html) và [F1](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html).
