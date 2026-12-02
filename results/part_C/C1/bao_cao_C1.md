# C1. Bài tập bốn điểm: (1,2), (2,3), (3,5), (4,4)

> Kết quả lưu từ notebook của nhóm; số liệu thực nghiệm được giữ nguyên trong lần chuẩn hóa tài liệu.

## 1. Lời giải tay từng bước
- Trung bình mẫu: $\bar{x} = 2.5$, $\bar{y} = 3.5$.
- Dữ liệu quy tâm: $x_c = (-1.5, -0.5, 0.5, 1.5)$, $y_c = (-1.5, -0.5, 1.5, 0.5)$.
- $\sum x_c^2 = 5$, $\sum x_c y_c = 4$.
- **OLS**: $b = 4/5 = 0.8$; $a = 3.5 - 0.8 \times 2.5 = 1.5$.
- **Ridge ($\lambda=1$)**: $(5+1)b = 4 \implies b = 2/3$; $a = 3.5 - \frac{2}{3}(2.5) = 11/6$.
- **Lasso ($\lambda=1$)**: $b = \frac{(4 - 1)_+}{5} = 0.6$; $a = 3.5 - 0.6 \times 2.5 = 2.0$.

## 2. Kết quả kiểm chứng Python
| Mô hình     |   a (hệ số chặn) |   b (hệ số góc) |
|:------------|-----------------:|----------------:|
| OLS         |          1.5     |        0.8      |
| Ridge (λ=1) |          1.83333 |        0.666667 |
| Lasso (λ=1) |          2       |        0.6      |
