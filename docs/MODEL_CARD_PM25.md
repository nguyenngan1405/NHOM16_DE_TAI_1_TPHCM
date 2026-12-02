# Thẻ mô hình (Model Card) — Dự báo PM2.5 tại TP. Hồ Chí Minh

## 1. Mục đích
Dự báo PM2.5 trung bình ngày kế tiếp (t+1) phục vụ nghiên cứu và học tập; không dùng làm cảnh báo sức khỏe hoặc quyết định y tế chính thức.

## 2. Dữ liệu và nhãn
PM2.5 theo giờ lấy từ OpenAQ v3; khí tượng lấy từ Open-Meteo Historical API với mô hình copernicus_era5. Địa bàn TP. Hồ Chí Minh, đánh giá riêng trạm 7440 và trạm CMT8 (3276359). Nhãn là trung bình các phép đo PM2.5 hợp lệ trong ngày; ngày thiếu giờ được gắn cờ và ngày đủ 24 giờ được báo cáo riêng. VN_AQI chỉ là phân mức theo thành phần PM2.5, không phải chỉ số tổng hợp nhiều chất.

## 3. Đặc trưng và tiền xử lý
Sử dụng biến trễ, thống kê trượt, biến thời gian và đặc trưng khí tượng. ERA5 được lấy với độ trễ 7 ngày; đây là dữ liệu tái phân tích lịch sử, không phải dự báo khí tượng vận hành. Việc điền thiếu đặc trưng chỉ dùng thông tin quá khứ; scaler/imputer chỉ fit trên tập train của từng fold.

## 4. Mô hình
OLS, Ridge, Lasso, ElasticNet; mốc cơ sở Persistence và Climatology. Chọn lambda bằng rolling-origin cross-validation lồng nhau.

## 5. Đánh giá
Báo cáo trung bình ± độ lệch chuẩn qua 5 khối rolling-origin ngoài. MAE/RMSE đo sai số PM2.5; Skill Score so với Persistence; AQI Accuracy đo độ chính xác phân mức PM2.5. Bảng dưới lấy từ kết quả chạy thực D5_07, không dùng số liệu giả lập.

|   station_id | model       |   n_folds |   total_test_predictions |   mae_mean |   mae_sd |   rmse_mean |   rmse_sd |   skill_mean |   skill_sd |   aqi_accuracy_mean |   aqi_accuracy_sd |   aqi_full24_accuracy_mean |   aqi_full24_accuracy_sd |   total_full24_test_days |
|-------------:|:------------|----------:|-------------------------:|-----------:|---------:|------------:|----------:|-------------:|-----------:|--------------------:|------------------:|---------------------------:|-------------------------:|-------------------------:|
|         7440 | Climatology |         5 |                      770 |      8.096 |    1.247 |       9.866 |     1.674 |       -0.262 |      0.098 |               0.699 |             0.115 |                      0.718 |                    0.097 |                      496 |
|         7440 | ElasticNet  |         5 |                      770 |      5.387 |    1.073 |       7.068 |     1.359 |        0.103 |      0.029 |               0.797 |             0.06  |                      0.787 |                    0.071 |                      496 |
|         7440 | Lasso       |         5 |                      770 |      5.411 |    0.908 |       7.083 |     1.232 |        0.098 |      0.023 |               0.8   |             0.059 |                      0.79  |                    0.069 |                      496 |
|         7440 | OLS         |         5 |                      770 |      5.364 |    1.048 |       7.077 |     1.337 |        0.101 |      0.028 |               0.795 |             0.051 |                      0.787 |                    0.06  |                      496 |
|         7440 | Persistence |         5 |                      770 |      5.792 |    1.093 |       7.864 |     1.432 |        0     |      0     |               0.796 |             0.06  |                      0.791 |                    0.066 |                      496 |
|         7440 | Ridge       |         5 |                      770 |      5.377 |    1.069 |       7.062 |     1.347 |        0.103 |      0.031 |               0.79  |             0.061 |                      0.782 |                    0.072 |                      496 |
|      3276359 | Climatology |         5 |                      255 |      8.025 |    2.043 |      10.253 |     2.671 |       -0.394 |      0.341 |               0.647 |             0.227 |                      0.649 |                    0.228 |                      247 |
|      3276359 | ElasticNet  |         5 |                      255 |      5.621 |    0.86  |       7.377 |     1.804 |        0.005 |      0.075 |               0.737 |             0.113 |                      0.733 |                    0.121 |                      247 |
|      3276359 | Lasso       |         5 |                      255 |      5.582 |    0.849 |       7.352 |     1.808 |        0.009 |      0.061 |               0.757 |             0.086 |                      0.753 |                    0.093 |                      247 |
|      3276359 | OLS         |         5 |                      255 |      6.143 |    1.243 |       7.876 |     1.994 |       -0.061 |      0.096 |               0.745 |             0.089 |                      0.745 |                    0.088 |                      247 |
|      3276359 | Persistence |         5 |                      255 |      5.656 |    1.688 |       7.507 |     2.146 |        0     |      0     |               0.722 |             0.064 |                      0.721 |                    0.071 |                      247 |
|      3276359 | Ridge       |         5 |                      255 |      5.703 |    1.033 |       7.501 |     1.969 |       -0.007 |      0.075 |               0.733 |             0.117 |                      0.729 |                    0.126 |                      247 |

## 6. Chức năng dự báo mở rộng

D4.8 chọn nguồn có dữ liệu phù hợp, sử dụng ngày thực đo gần nhất `s` và dự báo đệ quy đến `t+1`. Số bước bằng `(t-s)+1`, tối đa 8 khi cho phép thiếu 7 ngày. Ngưỡng mặc định 12/24 giờ chưa được chứng minh tối ưu. Các giá trị dự báo trung gian không phải nhãn thực đo. FIRMS thiếu thời điểm công bố được thay bằng trung vị huấn luyện; khí tượng dự báo chỉ hiển thị tham khảo.

Lượt chạy mới nhất: nhập 22/11/2026, dự báo 23/11/2026 (đối chiếu hồi cứu, phát hành 02/12/2026). Lasso: 30,630385 µg/m³; thực đo 33,591667 µg/m³; sai số tuyệt đối 2,961282 µg/m³ (8,815525%). Bảng đối chiếu tích lũy vẫn lưu dự báo 06/12/2026 là 36,196130 µg/m³. Xem [CSV dự báo](../results/part_D/D4/D4_08_DU_BAO/). D5.9 chưa có kết quả đầy đủ, không suy rộng RMSE một bước cho nhiều bước.

## 7. Giới hạn
- Backtest hồi cứu; chưa xác minh độc lập snapshot/as-of và thời điểm công bố/hiệu chỉnh từng bản ghi OpenAQ hoặc ERA5.
- ERA5 không đại diện cho dự báo khí tượng có sẵn trong vận hành thực tế.
- Trạm CMT8 (3276359) có lịch sử ngắn hơn 3 năm và chỉ là dữ liệu bổ sung; kết quả hai trạm không nên gộp làm một chỉ số duy nhất.
- Chỉ số AQI trong báo cáo dựa trên PM2.5, không đại diện toàn bộ chất ô nhiễm.
- Điểm cháy FIRMS trên đất lúa là chỉ báo gián tiếp, không xác nhận từng vụ đốt.

## 8. Tái lập
Tham chiếu Notebook Phần D, DATASHEET_TPHCM.md, PHAM_VI_NGHIEN_CUU.txt, MOI_TRUONG.json, requirements.txt và các bảng D1–D5. Các số liệu trong thẻ được lấy từ kết quả đã lưu; nếu chạy lại notebook, thẻ sẽ được tạo lại từ bảng kết quả mới.
