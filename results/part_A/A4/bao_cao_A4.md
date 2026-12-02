# A4. Gradient Descent (bước 1/L), Mini-batch SGD và Rolling-Origin CV

> Kết quả lưu từ notebook của nhóm; số liệu thực nghiệm được giữ nguyên trong lần chuẩn hóa tài liệu.

## 1. Kết quả đối chiếu trên dữ liệu chuẩn hóa
- Chuẩn đối chiếu: scikit-learn LinearRegression
- Sai lệch tối đa của Batch GD (bước $1/L$): 5.422e-13 (đạt ngưỡng $< 10^{-6}$: True)
- Sai lệch của mini-batch SGD THUẦN qua 5 seed (600000 epoch): max = 7.767e-07; mean ± SD = 6.919e-07 ± 1.020e-07; từng seed: ['7.10e-07', '5.17e-07', '7.51e-07', '7.04e-07', '7.77e-07']
- Sai lệch sau SGD + GD hiệu chỉnh (không gọi là SGD thuần): 7.114e-13; số vòng GD thêm: 13.
- Nếu SGD thuần không đạt 1e-6 thì báo CHƯA ĐẠT cho tiêu chí đối chiếu SGD; không được lấy kết quả GD hiệu chỉnh để hợp thức hóa nó.

## 2. Kiểm định chéo gốc thời gian trượt (Rolling-Origin CV)
|   fold |   train_start |   train_end |   val_start |   val_end |
|-------:|--------------:|------------:|------------:|----------:|
|      1 |             0 |          29 |          30 |        34 |
|      2 |             0 |          34 |          35 |        39 |
|      3 |             0 |          39 |          40 |        44 |
|      4 |             0 |          44 |          45 |        49 |
|      5 |             0 |          49 |          50 |        54 |
|      6 |             0 |          54 |          55 |        59 |

## 3. Đối chiếu Ridge (λ>0) với scikit-learn trên dữ liệu chuẩn hóa
| phương pháp                        |   lambda |   sai lệch so với sklearn Ridge |
|:-----------------------------------|---------:|--------------------------------:|
| GD bước 1/L (Ridge)                |     0.01 |                     5.92859e-14 |
| GD bước 1/L (Ridge)                |     0.1  |                     4.88498e-14 |
| GD bước 1/L (Ridge)                |     1    |                     9.21485e-15 |
| mini-batch SGD (Ridge), max 5 seed |     0.1  |                     8.3016e-07  |

## 4. Rolling-origin CV chọn λ bằng GD bước 1/L (5 fold, tập huấn luyện mở rộng, không rò rỉ: True)
|   lambda |   mse_val_trung_binh |   mse_val_do_lech_chuan |
|---------:|---------------------:|------------------------:|
|     0    |             0.944701 |                0.248319 |
|     0.01 |             0.940193 |                0.245386 |
|     0.1  |             0.944388 |                0.224992 |
|     1    |             1.27714  |                0.342394 |
|    10    |             1.72913  |                0.58627  |
- λ tốt nhất theo CV: 0.01; sai lệch hệ số GD so với sklearn trong mọi fold và mọi λ: 2.409e-13
