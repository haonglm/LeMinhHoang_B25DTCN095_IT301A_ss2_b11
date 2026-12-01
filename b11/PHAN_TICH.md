# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | `price: int`, `percent: int` | `int` (giá sau giảm làm tròn xuống đến `1.000đ`, tối thiểu `1.000đ`) | `percent` ngoài `1..90`: raise `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; làm tròn xuống (`84.150 -> 84.000`); nếu dưới `1.000đ` thì trả về `1000` |
| `apply_discount_in_place(prices, percent)` | `prices: list[int]`, `percent: int` | `None` (sửa trực tiếp trên `prices`) | `percent` sai: raise `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; trả về `None` (cẩn thận không gán đè mất list); list rỗng `[]` chạy bình thường |
| `discounted_copy(prices, percent)` | `prices: list[int]`, `percent: int` | `list[int]` mới theo đúng thứ tự, `prices` giữ nguyên | `percent` sai: raise `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; tạo list mới độc lập không làm hỏng list gốc; list rỗng `[]` trả về `[]` |
| `total_after_discount(prices, percent)` | `prices: list[int]`, `percent: int` | `int` (tổng giá sau giảm của các sản phẩm) | `percent` sai: raise `ValueError("Phần trăm giảm phải từ 1 đến 90.")`; list rỗng `[]` trả về `0`, không tạo list mới |

## 2. Công thức làm tròn xuống đến nghìn đồng

Công thức dùng số nguyên:
- Giá trước khi làm tròn: `after_raw = price * (100 - percent) // 100`
- Làm tròn xuống đến nghìn đồng: `rounded = (after_raw // 1000) * 1000`
- Áp sàn tối thiểu: nếu `rounded < 1000` thì lấy `1000`, ngược lại giữ `rounded`.

| Giá gốc | Giảm 15% | Sau làm tròn |
|---|---|---|
| 259.000 | 220.150 | 220.000 |
| 99.000 | 84.150 | 84.000 |
| 1.500 | 1.275 | 1.000 |

## 3. Hình các list trong bộ nhớ sau mỗi hàm

Giả sử trước khi gọi hàm có `prices` đang trỏ tới `List_A` (giá gốc):

- Sau `apply_discount_in_place(prices, percent)`: chỉ có **1 list** (`List_A`), `prices` vẫn trỏ tới `List_A` và các phần tử bên trong được sửa trực tiếp.
```text
prices ──► List_A [đã cập nhật giá mới tại chỗ]