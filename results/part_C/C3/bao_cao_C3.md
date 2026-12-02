# C3. Đa cộng tuyến và Hệ số phóng đại phương sai (VIF)

> Kết quả lưu từ notebook của nhóm; số liệu thực nghiệm được giữ nguyên trong lần chuẩn hóa tài liệu.

## 1. Kết quả thực nghiệm (5 seed, trung bình ± độ lệch chuẩn)
|   rho |      VIF |   theo_var_OLS |   emp_var_OLS_mean |   emp_var_OLS_std |   emp_var_Ridge_mean |   emp_var_Ridge_std |
|------:|---------:|---------------:|-------------------:|------------------:|---------------------:|--------------------:|
|  0    |  1       |      0.01      |          0.0102707 |        0.00109491 |           0.00932948 |         0.000986956 |
|  0.9  |  5.26316 |      0.0526316 |          0.0500739 |        0.00292945 |           0.0264015  |         0.00156459  |
|  0.99 | 50.2513  |      0.502513  |          0.522971  |        0.0415311  |           0.0184388  |         0.00259967  |
