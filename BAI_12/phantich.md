# Phân tích: dọn danh sách đơn tại chỗ

## Input / Output

| Hàm | Đầu vào | Kết quả |
|---|---|---|
| remove_cancelled | List các tuple (mã, trạng thái) | Sửa list tại chỗ, giữ thứ tự; trả số đơn hủy |
| keep_last | List và số nguyên k | Sửa list tại chỗ; trả số đơn bỏ |
| cleanup_message | List và k | Thực hiện hai bước, trả thông báo |

## Thiết kế

remove_cancelled dùng chỉ số đọc để xét từng đơn và chỉ số ghi để dồn đơn không hủy về đầu list. Sau một lượt, xóa đuôi thừa. 

Ví dụ GF2 và GF3 bị hủy liên tiếp đều được xét các đơn còn lại là GF1, GF4, GF5, GF7
Bản cũ dùng remove làm list ngắn lại ngay trong lúc duyệt, khiến GF3 dịch vào vị trí vừa xét rồi bị bỏ qua; dịch tổng cộng 6 tham chiếu.

keep_last giới hạn k trong [0, len(orders)], dời đoạn cuối lên đầu rồi xóa đuôi. Chỉ số nguồn luôn bằng chỉ số đích cộng số phần tử bỏ, nên khi dời trái không ghi đè phần tử nguồn chưa đọc.

cleanup_message gọi lần lượt hai hàm và dùng số lượng trả về để tạo thông báo. orders = [...] chỉ đổi biến cục bộ, không sửa list mà nơi khác đang tham chiếu; vì vậy phải sửa list hiện tại.

Xóa phần đuôi bằng del orders[index:] không dịch phần còn lại; dù dọn các phần tử bị xóa, chi phí tối đa vẫn tuyến tính. Mỗi hàm dọn có thời gian O(n) và bộ nhớ phụ O(1); bản cũ lặp remove có thể tốn O(n²).

## Kiểm tra

| Dữ liệu | Kết quả mong đợi | Chạy thử |
|---|---|---|
| Hai đơn hủy liền nhau | Cả hai bị xóa, giữ thứ tự | Đạt |
| Không có đơn hủy | Trả 0, list không đổi | Đạt |
| Tất cả đơn đều hủy | Trả số đơn ban đầu, list rỗng | Đạt |
| k = 5, list [1, 2, 3] | Bỏ 0, giữ nguyên | Đạt |
| k = 1, list [1, 2, 3] | Bỏ 2, còn [3] | Đạt |
| k = 0 hoặc -4 | Bỏ hết đơn | Đạt |
| Ví dụ đề, cleanup_message(orders, 3) | Đã xóa 3 đơn hủy, bỏ 1 đơn cũ, còn 3 đơn. | Đạt |
| 200.000 đơn, giữ 1.000 | Xóa 66667, bỏ 132333, còn 1000 | Đạt |
