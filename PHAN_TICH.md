# Phân tích lỗi: chia lô đơn hàng cho kho

## 1. Kiểu dữ liệu của `batch / 2` và biểu thức chia đôi làm tròn lên
- Phép `batch / 2` trả về kiểu số thực (**`float`**) nên xuất hiện số lẻ thập phân (ví dụ `312.5`).
- Biểu thức chia đôi làm tròn lên chỉ dùng số nguyên:
  `batch = (batch + 1) // 2`
- Kiểm tra với `625` đơn: `(625 + 1) // 2 = 626 // 2 = 313` (nửa lớn hơn 313, nửa nhỏ hơn 312, tổng 625 — không mất đơn).

## 2. Chạy tay với 1.000 đơn, sức chứa 500
- Trước vòng lặp: `batch = 1000`, `splits = 0`.
- Lượt 1: `1000 >= 500` (Đúng) → `batch = 500`, `splits = 1`.
- Lượt 2: `500 >= 500` (Đúng) → `batch = 250`, `splits = 2` (dừng ở lượt kế tiếp vì `250 < 500`).
- **Nguyên nhân chia thừa 1 lần:** Điều kiện `batch >= capacity` vẫn cho phép chia tiếp khi `batch == capacity` (`500 == 500`), trái quy tắc "lô có đúng `capacity` đơn thì không chia nữa".
- **Cách sửa:** Đổi điều kiện thành `while batch > capacity:`.

## 3. Vòng lặp vô hạn khi `capacity = 0`

| Lượt | `batch` (dùng `/`) | `batch` (dùng `//` làm tròn lên) | Điều kiện `batch >= 0` |
|---|---|---|---|
| 1 | `50.0` | `50` | Đúng |
| 2 | `25.0` | `25` | Đúng |
| 3 | `12.5` | `13` | Đúng |
| ... | tiến dần về `0.0` | dừng ở `1` (`(1+1)//2 = 1`) | Luôn Đúng |

- **Vì sao không bao giờ dừng:** Số đơn `batch` sau mỗi lần chia đôi luôn không âm (`batch >= 0`: tiến dần về `0` với `/`, hoặc giữ mãi ở `1` với `(batch + 1) // 2`), nên điều kiện `batch >= 0` (kể cả `batch > 0`) luôn đúng mãi mãi.
- **Cần kiểm tra trước vòng lặp:** Kiểm tra `if capacity <= 0: return None`.

## 4. Bảng số lần chia đôi theo `n` (`capacity = 500`)

| `n` (số đơn) | Số lần chia đôi | Kích thước lô lớn nhất |
|---|---|---|
| `1.000` | `1` | `500` |
| `10.000` | `5` | `313` |
| `100.000` | `8` | `391` |
| `1.000.000` | `11` | `489` |

- Khi `n` tăng **10 lần**, số lần chia tăng thêm khoảng **3 đến 4 lần** (do $\log_2(10) \approx 3{,}32$).

## 5. Vì sao Big-O là `O(log n)` và không cần ghi cơ số
- Mỗi bước lặp kích thước lô giảm đi một nửa ($n \to n/2 \to n/4 \dots \le \text{capacity}$), nên số bước lặp tối đa tỉ lệ với $\log_2(n)$ chứ không tỉ lệ tuyến tính với $n$.
- Không cần ghi cơ số vì theo quy tắc đổi cơ số logarit: $\log_a n = \frac{\log_b n}{\log_b a}$; các cơ số chỉ sai khác nhau một hằng số nhân $\frac{1}{\log_b a}$, mà ký hiệu Big-O bỏ qua hằng số.

## 6. Ước lượng và kiểm chứng với 8.000.000 đơn (`capacity = 500`)
- **Ước lượng:** `8.000.000 = 1.000.000 * 8 = 1.000.000 * 2^3`. Với `1.000.000` đơn đã chia `11` lần (ra lô `489`), nhân thêm $2^3$ sẽ chia thêm `3` lần → ước lượng **`14` lần**.
- **Kiểm chứng:** Chạy `split_batches(8000000, 500)` trả về `(14, 489)` — khớp với ước lượng (`14` lần chia).