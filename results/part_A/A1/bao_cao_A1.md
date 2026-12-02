# A1. OLS bằng phân rã QR và phương trình chuẩn

> Kết quả lưu từ notebook của nhóm; số liệu thực nghiệm được giữ nguyên trong lần chuẩn hóa tài liệu.

## 1. Kết quả đối chiếu trên dữ liệu chuẩn hóa
- Phương pháp: QR (Householder)
- Sai lệch tối đa giữa QR tự cài đặt và thư viện chuẩn (scikit-learn/lstsq): 2.220e-15
- Sai lệch giữa QR và phương trình chuẩn trên dữ liệu tốt: 1.332e-15

## 2. Thực nghiệm số điều kiện lớn & kiểm chứng $\kappa_2(X^T X) = \kappa_2(X)^2$
|   target_cond |    kappa_X |   kappa_X_sq |     kappa_XtX |      err_QR |   err_NormalEq | method           |
|--------------:|-----------:|-------------:|--------------:|------------:|---------------:|:-----------------|
|        10     |     10     |      100     | 100           | 2.74922e-09 |    2.74924e-09 | QR (Householder) |
|      1000     |   1000     |        1e+06 |   1e+06       | 1.40009e-07 |    1.39951e-07 | QR (Householder) |
|    100000     | 100000     |        1e+10 |   9.99999e+09 | 2.10128e-06 |    1.96953e-07 | QR (Householder) |
|         1e+07 |      1e+07 |        1e+14 |   1.00332e+14 | 9.73194e-05 |    0.00224525  | QR (Householder) |
|         1e+08 |      1e+08 |        1e+16 |   4.84629e+15 | 0.0146104   |    1.81981     | QR (Householder) |

## 3. Kiểm chứng trường hợp thiếu hạng
- Phương pháp kích hoạt: SVD pseudoinverse (rank-deficient fallback)
- Hệ số chặn: 0.9936, Hệ số: [0.8085, 2.0422, 0.5959]

## 4. Kết luận
Phân rã QR giữ nguyên số điều kiện $\kappa_2(X)$, trong khi phương trình chuẩn bình phương số điều kiện thành $\kappa_2(X)^2$, gây mất chữ số có nghĩa nghiêm trọng khi $\kappa_2(X) \ge 10^7$.
