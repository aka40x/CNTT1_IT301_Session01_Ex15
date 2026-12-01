# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | `["KH01","KH01","KH02"], 2` | `['KH01']` | `[]` | Sai | `['KH01']` / `['KH01']` |
| 2 | `["KH01","KH01","KH01","kh01 ","kh01 ","kh01 "], 2` | `['KH01']` | `['KH01', 'kh01 ']` | Sai | `['KH01']` / `['KH01']` |
| 3 | `["KH09","KH09","KH09","KH02","KH02","KH02"], 2` | `['KH02', 'KH09']` | `['KH09', 'KH02']` | Sai | `['KH02', 'KH09']` / `['KH02', 'KH09']` |
| 4 | `["KH03","KH01","kh03 ","KH02"," kh01","KH03"], 2` | `['KH01', 'KH03']` | `[]` | Sai | `['KH01', 'KH03']` / `['KH01', 'KH03']` |
| 5 | `["KH03","kh03 "," Kh03"], 2` | `['KH03']` | `[]` | Sai | `['KH03']` / `['KH03']` |
| 6 | `["KH01","KH01","kh01","kh01"], 1` | `['KH01']` | `['KH01', 'kh01']` | Sai | `['KH01']` / `['KH01']` |

## 2. Các lỗi tìm được

| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | 1 | `buyers.count(b) > min_orders` | Dùng `>` nên bỏ sót khách có đúng `min_orders` đơn |
| 2 | 2, 4, 5, 6 | `for b in buyers`, `buyers.count(b)` | So sánh chuỗi thô, không `strip()` và `upper()` |
| 3 | 3 | `return result` | Không sắp xếp, giữ thứ tự xuất hiện |

### Chạy tay lỗi 1
Dữ liệu: `["KH01"], 1`. Đúng: `['KH01']`.

| b | count | count > 1 | result |
|---|---|---|---|
| KH01 | 1 | False | [] |

### Chạy tay lỗi 2
Dữ liệu: `["KH01","KH01","kh01","kh01"], 1`. Đúng: `['KH01']`.

| b | count | count > 1 | b not in result | result |
|---|---|---|---|---|
| KH01 | 2 | True | True | ['KH01'] |
| KH01 | 2 | True | False | ['KH01'] |
| kh01 | 2 | True | True | ['KH01', 'kh01'] |
| kh01 | 2 | True | False | ['KH01', 'kh01'] |

### Chạy tay lỗi 3
Dữ liệu: `["KH02","KH02","KH01","KH01"], 1`. Đúng: `['KH01', 'KH02']`.

| b | count | count > 1 | b not in result | result |
|---|---|---|---|---|
| KH02 | 2 | True | True | ['KH02'] |
| KH02 | 2 | True | False | ['KH02'] |
| KH01 | 2 | True | True | ['KH02', 'KH01'] |
| KH01 | 2 | True | False | ['KH02', 'KH01'] |

## 3. Độ phức tạp thật của mã AI

Số lần so sánh của count() với n đơn của n khách khác nhau: gọi n lần, mỗi lần duyệt n phần tử, tổng n × n = n².

Số lần so sánh của `in result`: với `min_orders >= 1`, mã AI cho `count > min_orders` là False nên `and` bỏ qua `in result`, tức 0 lần. Trường hợp xấu nhất (mọi khách đều lọt điều kiện, ví dụ ngưỡng 0): 0 + 1 + ... + (n-1) = n(n-1)/2 lần.

Big-O thời gian: O(n²); bộ nhớ phụ: O(n) trong trường hợp xấu nhất (list `result`), không phải O(1).

Thời gian đo với 50.000 đơn (25.000 khách, mỗi khách 2 đơn, ngưỡng 2): 27,5 giây (Python 3.13.18, máy Linux trên cloud). Mã AI trả về 0 khách, trong khi đúng là 25.000.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp `for b in buyers` | Sửa | Phải duyệt list đã chuẩn hóa |
| `buyers.count(b) > min_orders` | Sửa | Đổi thành `>=`, đếm trên list đã chuẩn hóa |
| `b not in result` và `append` | Giữ | Tránh trùng khách trong kết quả |
| Giá trị trả về `result` | Sửa | Phải sắp xếp tăng dần trước khi trả về |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | Loại bỏ | Sai: `count()` duyệt cả list mỗi lần gọi |

## 5. Giải pháp thứ hai

Ý tưởng: chuẩn hóa, sắp xếp để các mã giống nhau nằm cạnh nhau, rồi đếm từng nhóm trong một lượt duyệt.

Mã giả:

    codes = chuẩn hóa buyers (list mới)
    sắp xếp codes
    count = 0
    với mỗi vị trí i trong codes:
        count tăng 1
        nếu i là cuối list hoặc codes[i] khác codes[i+1]:
            nếu count >= min_orders: thêm codes[i] vào result
            count = 0
    trả về result

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 34,5 giây | 0,012 giây |
| Dễ đọc | Dễ hơn, ngắn | Phải hiểu cách đếm theo nhóm |
| Phù hợp với 100 đơn / 50.000 đơn | Phù hợp / không phù hợp | Phù hợp / phù hợp |

Giải pháp chọn cho báo cáo quý và lý do: chọn `loyal_customers_fast`, vì gian hàng có tới 50.000 đơn và hàm này chạy nhanh hơn nhiều mà cho cùng kết quả trên các bộ thử.