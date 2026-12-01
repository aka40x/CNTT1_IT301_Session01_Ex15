"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, xếp tăng dần theo mã."""
    # Tạo list mới đã chuẩn hóa, không sửa list đầu vào: bộ nhớ phụ O(n)
    codes = [buyer.strip().upper() for buyer in buyers]
    result = []
    # count() và "not in" đều duyệt list, nên tổng thời gian là O(n^2)
    for code in codes:
        if codes.count(code) >= min_orders and code not in result:
            result.append(code)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai do bạn đề xuất: cùng kết quả với loyal_customers nhưng nhanh hơn khi danh sách dài."""
    codes = [buyer.strip().upper() for buyer in buyers]
    # Sắp xếp O(n log n) để các đơn của cùng một khách nằm cạnh nhau
    codes.sort()
    result = []
    count = 0
    # Duyệt một lần O(n) để đếm từng nhóm
    for i in range(len(codes)):
        count += 1
        if i == len(codes) - 1 or codes[i] != codes[i + 1]:
            if count >= min_orders:
                result.append(codes[i])
            count = 0
    return result


if __name__ == "__main__":
    # Đoạn chạy thử: đổi dãy mã khách và ngưỡng dưới đây để thử các bộ dữ liệu của bạn
    buyers = ["KH01", "KH02", "KH01", "KH03", "KH01"]
    min_orders = 2
    print("Danh sách đơn:", buyers)
    print(f"Khách có từ {min_orders} đơn:", loyal_customers(buyers, min_orders))