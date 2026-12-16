# MailScope • Dữ liệu dùng ngày 16/12/2026

Nhãn 0 là thư thường, 1 là thư rác. Tải trực tiếp từ các nguồn liên kết dưới đây và kiểm tra SHA-256 trước khi xử lý. Xem hằng ARCHIVES và VI_FILES trong prepare.py. Bản phân phối phục vụ trực tiếp thí nghiệm học tập, không tuyên bố quyền tái cấp phép đối với email của bên thứ ba.

## 1. Nguồn tiếng Việt

- **Nguồn chính** từ [HienVuu/Detect-Spam-Email](https://github.com/HienVuu/Detect-Spam-Email/tree/45d477a63368155c0a34a8d12c609bd18fa518b4), [train_data.csv](https://github.com/HienVuu/Detect-Spam-Email/blob/45d477a63368155c0a34a8d12c609bd18fa518b4/train_data.csv). Chỉ dùng hai cột Email và Label theo cách gán nhãn trong notebook gốc. Không có cột tiêu đề riêng nên toàn bộ văn bản xếp vào body. Đếm 6.325 dòng, bỏ 213 dòng trống, 236 dòng thuộc nhóm nhãn xung đột, 1.321 bản lặp cùng nhãn. Giữ 2.864 ham và 1.691 spam. Nhiều thư dùng chung mẫu. Không xác nhận được quy trình xin phép, thu thập hay gán nhãn từng thư, do đó không coi đây là tập chuẩn quốc gia.
- **Tập bổ sung có kịch bản** từ [tantaitu/email_detector](https://github.com/tantaitu/email_detector/tree/74302aa313c95a89014dec1a577826dedf39db78), [data/train.csv](https://github.com/tantaitu/email_detector/blob/74302aa313c95a89014dec1a577826dedf39db78/data/train.csv). Chỉ chọn split=train và source=synthetic. Bỏ toàn bộ thư dịch, không dùng các phần val/test. Trong 1.947 thư mô phỏng có 219 bản trùng. Giữ 714 ham và 1.014 thư không mong muốn. Với mục tiêu nhị phân, spam và phishing cùng được quy về lớp 1. Ứng dụng không có bộ phát hiện lừa đảo chuyên biệt.
- **Nguồn kiểm tra ngoài** từ [megadiiiii/dss-naive-bayes](https://github.com/megadiiiii/dss-naive-bayes/tree/bcf6b0f4f569233358536bc5532a217ab8dd8b04), [dataset.csv](https://github.com/megadiiiii/dss-naive-bayes/blob/bcf6b0f4f569233358536bc5532a217ab8dd8b04/dataset.csv). Tệp thực tế có 250 dòng, 4 bản lặp và 2 mẫu gần giống với bộ chính hoặc bổ sung nên còn 97 ham và 147 spam. Nguồn nhỏ, có tiêu đề và nội dung, chưa xác minh được mức độ sử dụng thư tổng hợp. Chỉ dùng để đo khi thay đổi nguồn.
- Không sử dụng bộ tin nhắn SMS, bình luận mạng xã hội hoặc bản dịch Enron làm email tiếng Việt. Không sử dụng dữ liệu từ tài khoản cá nhân của người chạy ứng dụng.

## 2. Nguồn tiếng Anh

[Apache SpamAssassin](https://spamassassin.apache.org/old/publiccorpus/) · [Ghi chú của nhà phát hành](https://spamassassin.apache.org/old/publiccorpus/readme.html)

| Gói dữ liệu Apache | Nhãn | Email |
|---|---|---:|
| 20030228_easy_ham.tar.bz2 | Thường | 2.500 |
| 20030228_easy_ham_2.tar.bz2 | Thường | 1.400 |
| 20030228_hard_ham.tar.bz2 | Thường dễ nhầm | 250 |
| 20030228_spam.tar.bz2 | Rác | 500 |
| 20050311_spam_2.tar.bz2 | Rác | 1.396 |

Apache ghi tổng 6.047 và ghi nhận đã bỏ một thư gán sai. Đếm 6.046 email ở năm bản đã chọn, bỏ 1 thư rỗng và 198 bản trùng, còn 4.091 ham và 1.756 spam. Tác giả từng email giữ quyền đối với nội dung. Không gửi lại dữ liệu vào hệ thống thư đang vận hành.

[Enron-Spam, AUEB](https://www2.aueb.gr/users/ion/data/enron-spam/) · [Mô tả gốc](https://www2.aueb.gr/users/ion/data/enron-spam/readme.txt) · [Enron1](https://www2.aueb.gr/users/ion/data/enron-spam/preprocessed/enron1.tar.gz). V. Metsis, I. Androutsopoulos và G. Paliouras, *Spam Filtering with Naive Bayes - Which Naive Bayes?*, CEAS 2006. Chỉ lấy gói preprocessed Enron1. Loại 17 thư rỗng và 509 bản trùng trên 5.172 thư, giữ 3.185 ham và 1.461 spam. Chỉ kiểm tra ngoài.

Hai tập trên chủ yếu bằng tiếng Anh. Ngôn ngữ đối chiếu dựa vào nguồn dữ liệu, chưa có người duyệt từng email. Không xem tỷ lệ chọn đúng nguồn như một đánh giá ngôn ngữ độc lập.

## 3. Dữ liệu tự viết

short_examples.tsv có 48 cặp tình huống ngắn, mỗi ngôn ngữ 24 thư thường và 24 thư rác. Cả hai phía chỉ dùng ở bước học, không xuất hiện trong xác thực hoặc kiểm tra. web/samples.json có 5 ví dụ hoàn toàn riêng dùng để minh họa thao tác. Ảnh hưởng khi có và không có mẫu bổ sung được tính lại theo cùng 5 fold phát triển, giữ cố định cấu hình.

## 4. Tiền xử lý và chia tập

- Đọc MIME của Apache. Ưu tiên văn bản thuần, bỏ thẻ HTML và phần mã ẩn khi cần. Chỉ phân tích chữ, bỏ qua tệp đính kèm. Chuẩn hóa Unicode NFKC, chữ thường, thay URL, địa chỉ email và số bằng urltoken, mailtoken, numtoken. Tách tiếng dài từ 2 chữ cái. Thay đ bằng d và bỏ dấu trước khi tạo mã, giữ chữ có dấu trong bản CSV đọc được tại máy.
- Mã thư là 24 ký tự hex đầu của SHA-256 trên chuỗi từ đã chuẩn hóa. Loại toàn bộ nhóm xung đột nhãn, giữ một bản với nhóm còn lại. Kiểm tra trùng giữa các tập. Nhóm các thư chung tiêu đề sau khi bỏ tiền tố trả lời có từ 2 tiếng hoặc trùng nguyên phần thân từ 12 tiếng.
- Với nguồn Việt chính, nối thêm các cặp có Jaccard từ 0,65 trên tập cụm ba tiếng, gộp theo thành phần liên thông. Đây chỉ là bước chia nhóm. Ma trận cụm từ này không được chuyển vào bộ lọc. Quy tắc tương tự dùng để lọc kịch bản trùng gần với bộ Việt chính và để lọc nguồn ngoài Việt trước khi đánh giá. Không loại được mọi thư tương tự hoặc mọi liên hệ gián tiếp giữa các nguồn. Nhóm Việt lớn nhất có 703 thư nên số mẫu mỗi fold không đều.
- Dùng StratifiedGroupKFold 5 phần, seed 42. Lấy phần giữ riêng đầu tiên làm test. Chia tiếp tập phát triển thành 5 fold. Mỗi lượt xác thực giữ một fold, học trên bốn phần còn lại và mẫu bổ sung. Không sử dụng dữ liệu ngoài nguồn để chọn tham số.
- *.csv.gz lưu hai trường subject và body dưới dạng chuỗi mã từ, giữ thứ tự. Mỗi từ lấy 16 ký tự hex đầu SHA-256. Mã băm vẫn có thể bị đoán từ, không bảo đảm ẩn danh. Không công bố bản dữ liệu hoặc nội dung thư. Nếu muốn chia sẻ mã, kiểm tra quyền sử dụng của từng nguồn và loại tệp dữ liệu trước.

## 5. Lược đồ

| Cột | Vai trò |
|---|---|
| id, group | Mã thư, mã nhóm để đối chiếu và ngăn chia chéo |
| lang | Ngôn ngữ theo nguồn, en hoặc vi |
| label | 0 ham, 1 spam |
| source | Gói gốc. Có thể lộ nhãn nên loại khỏi văn bản đầu vào |
| split | dev, test, augment hoặc external |
| fold | 0 đến 4 cho dev, -1 cho test và external, -2 cho augment |
| n_subject, n_body | Số tiếng sau chuẩn hóa |
| subject, body | Đầu vào duy nhất của bộ chọn ngôn ngữ và TF-IDF |

Tệp *_index.csv chỉ chứa metadata, có thể đọc bằng Excel. audit.json ghi số liệu từng nguồn tải. Để lấy 48 mẫu bổ sung mỗi ngôn ngữ, chương trình đọc trực tiếp short_examples.tsv. Thư mục local giữ bản tải và chữ đã xử lý, không được đóng gói. Không nhấp đường dẫn hay tái sử dụng địa chỉ trong email mẫu.
