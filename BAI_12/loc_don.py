"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa."""
    write_index = 0
    original_length = len(orders)

    for order in orders:
        if not is_cancelled(order[1]):
            orders[write_index] = order
            write_index += 1

    # Xóa phần đuôi trong một lần, không tạo list mới.
    del orders[write_index:]
    return original_length - write_index


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ."""
    original_length = len(orders)
    keep_count = max(0, min(k, original_length))
    drop_count = original_length - keep_count

    # Nguồn bắt đầu ở drop_count, luôn nằm sau hoặc trùng vị trí đích.
    for source_index in range(drop_count, original_length):
        orders[source_index - drop_count] = orders[source_index]

    del orders[keep_count:]
    return drop_count


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    cancelled_count = remove_cancelled(orders)
    dropped_count = keep_last(orders, k)
    return (
        f"Đã xóa {cancelled_count} đơn hủy, bỏ {dropped_count} đơn cũ, "
        f"còn {len(orders)} đơn."
    )


if __name__ == "__main__":
    import sys

    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])