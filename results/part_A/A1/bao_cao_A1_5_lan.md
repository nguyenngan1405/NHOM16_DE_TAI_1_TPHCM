# A1 – Thực nghiệm lặp 5 lần

Seed: 42, 43, 44, 45, 46. Mỗi mức số điều kiện có 5 bộ dữ liệu; hai thuật toán dùng cùng bộ dữ liệu. SD mẫu (ddof=1), chỉ tính trên kết quả hữu hạn.

|   Số điều kiện | QR (Mean ± SD)        | PT chuẩn (Mean ± SD)   |   QR thành công |   PT chuẩn thành công |
|---------------:|:----------------------|:-----------------------|----------------:|----------------------:|
|         10     | 1.250e-09 ± 8.831e-10 | 1.250e-09 ± 8.831e-10  |               5 |                     5 |
|       1000     | 1.036e-07 ± 5.042e-08 | 1.035e-07 ± 5.046e-08  |               5 |                     5 |
|     100000     | 5.967e-06 ± 4.477e-06 | 6.302e-06 ± 4.567e-06  |               5 |                     5 |
|          1e+07 | 8.223e-04 ± 9.693e-04 | 1.391e-02 ± 9.978e-03  |               5 |                     5 |
|          1e+08 | 1.434e-02 ± 1.202e-02 | 1.181e+00 ± 7.486e-01  |               5 |                     5 |

Sai số gồm nhiễu dữ liệu và sai số số học. Không thay kết quả thất bại bằng 0. Bảng chi tiết và bảng thống kê CSV là minh chứng. Thanh sai số dưới trên biểu đồ log được cắt nếu Mean − SD ≤ 0.
