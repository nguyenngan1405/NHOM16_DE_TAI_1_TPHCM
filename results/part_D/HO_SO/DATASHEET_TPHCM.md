# DATASET DATASHEET – PM2.5 TP. HỒ CHÍ MINH

Nguồn PM2.5: OpenAQ v3, endpoint /sensors/{id}/hours. Nguồn khí tượng: Open-Meteo Historical API, models=copernicus_era5.

Địa bàn: TP. Hồ Chí Minh, hai trạm nghiên cứu 7440 và 3276359 (CMT8), không dùng trạm Hà Nội.

Múi giờ: dữ liệu từ UTC sang Asia/Ho_Chi_Minh. Nhóm trung bình ngày theo thời điểm BẮT ĐẦU giờ đo (00–23), tương đương thời điểm KẾT THÚC (01–00 ngày sau).

Kiểm soát: nhãn lấy trung bình các giờ đo hợp lệ trong ngày; QĐ 1459 không đặt số giờ tối thiểu nên không dùng ngưỡng tự đặt. Ngày thiếu giờ được gắn cờ; ngày đo đủ 24h dùng để đối chiếu riêng. D4.8 sử dụng ngưỡng vận hành mặc định 12 giờ, có thể chỉnh; D5.9 kiểm thử độ nhạy.

Thiếu dữ liệu: không làm giả giờ quan trắc; nhãn từ trung bình các số đo thực, không lấy từ nội suy; biến đầu vào có thể điền thiếu bằng quá khứ.

Hạn chế: phiên bản as-of/timestamp phát hành từng bản ghi OpenAQ hoặc ERA5 không được API này chứng minh; tập backtest là hồi cứu.

Thời gian tạo: 2026-12-02T10:33:04.917000+00:00

Bảng độ phủ 36 tháng theo NGÀY:

|   Mã trạm | Có khoảng 36 tháng   |   Số giờ trong 36 tháng tốt nhất | Khoảng được chọn   |   Độ phủ giờ (%) | Ghi chú                                                                      |
|----------:|:---------------------|---------------------------------:|:-------------------|-----------------:|:-----------------------------------------------------------------------------|
|      7440 | True                 |                            23714 | 2019-07 → 2022-06  |            90.15 | 36 tháng có ít nhất 1 giờ đo mỗi tháng; phải xem số giờ thiếu và ngày hợp lệ |
|   3276359 | False                |                                0 |                    |             0    | Chưa tìm được đủ 36 tháng có số đo ở mỗi tháng                               |

