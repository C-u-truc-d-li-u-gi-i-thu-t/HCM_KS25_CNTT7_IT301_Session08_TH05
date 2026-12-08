# Phân tích và thiết kế: thông báo Tiki

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp dữ liệu sai |
|---|---|---|---|
| Xem k thông báo mới nhất | Chuỗi biểu diễn số nguyên dương `k` | Danh sách tối đa `k` thông báo, đánh số từ 1; nếu `k > size` thì in toàn bộ | `k` rỗng, không phải số nguyên hoặc không dương: `Lỗi: Số thông báo phải là số nguyên dương` |
| Thêm thông báo | Nội dung chuỗi | Bỏ khoảng trắng hai đầu, thêm vào đầu feed; in số lượng hiện tại | Rỗng hoặc dài hơn 60 ký tự: `Lỗi: Thông báo phải có từ 1 đến 60 ký tự` |
| Xem theo thứ tự | Chuỗi biểu diễn số thứ tự, đếm từ 1 ở thông báo mới nhất | Nội dung thông báo ở vị trí đó | Ngoài `1..size`, rỗng hoặc không phải số: `Lỗi: Thứ tự phải từ 1 đến <size>` |
| Đo so sánh | Chọn phép đo ở menu phụ | Bảng thời gian list và danh sách liên kết | Lựa chọn menu phụ sai: `Lựa chọn không hợp lệ.` |
| Thoát | Chọn `5` | `Cảm ơn bạn đã mua sắm trên Tiki!` | Không áp dụng |
| Menu chính | Chuỗi lựa chọn `1..5` | Chuyển tới chức năng tương ứng | Sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm nghiệp vụ nhận dữ liệu qua tham số và trả kết quả hoặc ném `ValueError`; chúng không gọi `input()` hay `print()`. Feed rỗng có `head = None`, `size = 0`; `latest` với `k` dương trả danh sách rỗng.

## 2. Luồng chương trình

1. Tạo feed mẫu gồm 5 thông báo. Thông báo thêm sau cùng trở thành `head`, vì vậy feed bắt đầu bằng `TK1003 đã xác nhận`.
2. In menu chính và đọc lựa chọn. Lặp lại cho tới khi người dùng chọn `5` hoặc đầu vào kết thúc.
3. Với lựa chọn 1, đọc `k`, gọi `latest`, rồi in từng kết quả từ mới nhất trở đi.
4. Với lựa chọn 2, đọc nội dung, gọi `push`; nếu hợp lệ thì thông báo đã thêm và số lượng mới.
5. Với lựa chọn 3, đọc thứ tự, gọi `notice_at` và in nội dung tương ứng.
6. Với lựa chọn 4, menu phụ chạy một trong hai phép đo: thêm ở đầu hoặc đọc 200 vị trí rải đều.
7. Các lỗi dữ liệu được bắt ở menu và in thành `Lỗi: <thông báo>`; vòng lặp tiếp tục.

## 3. Big-O

| Thao tác | List Python | Danh sách liên kết đơn | Lý do |
|---|---:|---:|---|
| Thêm vào đầu | O(n) | O(1) | List phải dời các phần tử hiện có; liên kết chỉ cập nhật `head` và `next`. |
| Đọc vị trí i | O(1) | O(i) | List truy cập trực tiếp bằng chỉ số; linked list phải đi từ `head` qua i node. |
| Xem k phần tử đầu | O(k) | O(k) | Cả hai cấu trúc phải lấy lần lượt k giá trị. |

## 4. Số đo trên máy

Đo bằng Python 3.12.4 trên Windows 11, thời gian tính bằng mili giây. Mỗi phép đo chạy một lần; phép đọc dựng dữ liệu trước khi bấm giờ và đo 200 vị trí trải đều.

| Phép đo | n | list (ms) | Danh sách liên kết (ms) |
|---|---:|---:|---:|
| Thêm vào đầu | 10.000 | 31.09 | 2.78 |
| Thêm vào đầu | 20.000 | 124.41 | 6.38 |
| Thêm vào đầu | 40.000 | 544.60 | 11.31 |
| Đọc 200 vị trí | 2.000 | 0.01 | 4.20 |
| Đọc 200 vị trí | 4.000 | 0.01 | 9.47 |
| Đọc 200 vị trí | 8.000 | 0.02 | 17.87 |

Khi n tăng gấp đôi, thời gian thêm đầu của list tăng khoảng 4.00 và 4.38 lần; linked list tăng khoảng 2.29 và 1.77 lần. Điều này gần với O(n²) của việc chèn đầu list lặp lại và O(n) của linked list. Với phép đọc, list gần như giữ nguyên thời gian (sai số nhỏ ở cỡ micro giây); linked list tăng khoảng 2.25 và 1.89 lần, gần tuyến tính theo n khi số lần đọc cố định ở 200. Sai số đo, bộ nhớ đệm và tải máy làm các tỷ lệ không khớp tuyệt đối với Big-O.

## 5. Kết luận

Danh sách liên kết phù hợp với bảng thông báo nếu thao tác thường xuyên là nhận thông báo mới và chèn chúng lên đầu: đo thực tế cho thấy thêm 40.000 phần tử nhanh hơn list đáng kể. Tuy nhiên, màn hình cần mở thông báo thứ i thường xuyên sẽ có lợi với list vì truy cập theo chỉ số là O(1); linked list phải đi qua các node và thời gian tăng theo vị trí. Tiki cần chọn cấu trúc theo thao tác chiếm ưu thế của màn hình; với yêu cầu hiện tại, thêm thông báo mới ở đầu là thao tác chính nên linked list phù hợp.
