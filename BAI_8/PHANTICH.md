# Phân tích chi phí thao tác trên list

tham chiếu cần dịch khi thao tác trên danh sách có n phần tử

## 1. Số tham chiếu phải dịch (n = 6)

| Thao tác | Cách tính | Số lượng |
|---|---:|---:|
| pop(0) | 6 - 0 - 1 | 5 |
| pop(5) | 6 - 5 - 1 | 0 |
| insert(0, x) | 6 - 0 | 6 |
| insert(6, x) | 6 - 6 | 0 |

pop(i) dịch các phần tử phía sau vị trí bị xóa: n - i - 1
insert(i, x) dịch các phần tử từ vị trí chèn trở đi: n - i

## 2. Chỉ số đặc biệt

- pop(-1) là xóa phần tử cuối ,với n = 6, chỉ số được đổi thành 6 + (-1) = 5, nên chi phí là 0
- insert(99, x) được Python kẹp về cuối danh sách, vị trí 6, nên chi phí là 6 - 6 = 0
- chỉ số âm của insert được đổi thành n + i, tối thiểu về 0

## 3. Chi phí phục vụ hàng đợi

không nhân k với chi phí lần đầu vì sau mỗi pop(0), hàng ngắn đi một phần tử

(n - 1) + (n - 2) + ... + (n - k) = k * (2*n - k - 1) // 2

Ví dụ n = 5, k = 3: 4 + 3 + 2 = 9.

## 4. Hàng 200.000 người

 pop(0) cần 200000 * 199999 // 2 = 19.999.900.000 lần dịch tham chiếu (độ phức tạp O(n²)) ,
 đảo danh sách một lần rồi dùng pop() cuối danh sách có tổng độ phức tạp O(n)

## 5. Kiểm tra

| Trường hợp | Kết quả |
|---|---:|
| shift_cost("pop", 6, 0) | 5 |
| shift_cost("pop", 6, -1) | 0 |
| shift_cost("insert", 6, -2) | 2 |
| queue_cost(5, 3) | 9 |
| queue_cost(200000, 200000) | 19.999.900.000 |
