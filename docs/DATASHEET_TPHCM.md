# Thẻ dữ liệu (Datasheet) — PM2.5 TP. Hồ Chí Minh

## 1. Nguồn và phạm vi

Nguồn PM2.5: OpenAQ v3, endpoint /sensors/{id}/hours. Nguồn khí tượng: Open-Meteo Historical API, models=copernicus_era5.

Địa bàn: TP. Hồ Chí Minh, hai trạm nghiên cứu 7440 và 3276359 (CMT8), không dùng trạm Hà Nội.

Múi giờ: dữ liệu từ UTC sang Asia/Ho_Chi_Minh. Nhóm trung bình ngày theo thời điểm BẮT ĐẦU giờ đo (00–23), tương đương thời điểm KẾT THÚC (01–00 ngày sau).

## 2. Chất lượng và quy ước nhãn

Nghiên cứu gốc sử dụng trung bình các giờ đo hợp lệ, tối thiểu một giờ; đây là lựa chọn nghiên cứu, không phải bảo đảm đại diện cả ngày. D4.8 sử dụng ngưỡng ứng dụng mặc định 12/24 giờ, có thể chỉnh; ngày chưa kết thúc không dùng làm nhãn cả ngày. Ngày thiếu giờ được gắn cờ; ngày đo đủ 24h dùng để đối chiếu riêng.

Thiếu dữ liệu: không làm giả giờ quan trắc; nhãn từ trung bình các số đo thực, không lấy từ nội suy; biến đầu vào có thể điền thiếu bằng quá khứ.

Hạn chế: phiên bản as-of/timestamp phát hành từng bản ghi OpenAQ hoặc ERA5 không được API này chứng minh; tập backtest là hồi cứu.

## 3. Độ phủ dữ liệu

Bảng độ phủ dưới đây là kết quả nghiên cứu đã lưu.

Bảng độ phủ 36 tháng theo NGÀY:

|   Mã trạm | Có khoảng 36 tháng   |   Số giờ trong 36 tháng tốt nhất | Khoảng được chọn   |   Độ phủ giờ (%) | Ghi chú                                                                      |
|----------:|:---------------------|---------------------------------:|:-------------------|-----------------:|:-----------------------------------------------------------------------------|
|      7440 | True                 |                            23714 | 2019-07 → 2022-06  |            90.15 | 36 tháng có ít nhất 1 giờ đo mỗi tháng; phải xem số giờ thiếu và ngày hợp lệ |
|   3276359 | False                |                                0 |                    |             0    | Chưa tìm được đủ 36 tháng có số đo ở mỗi tháng                               |


## Đạo đức và pháp lý dữ liệu

Xem [hồ sơ nguồn, giấy phép, giới hạn truy cập và điều kiện công bố](DAO_DUC_PHAP_LY_DU_LIEU.md). Giấy phép riêng của các trạm OpenAQ và nguồn gốc/giấy phép lưới lúa chưa được xác minh; không mặc định quyền tái phân phối.

## Phạm vi kiểm tra quyền chia sẻ

Tệp PM2.5 giờ tại D1 lưu ngày UTC từ 2016-11-09 đến 2023-11-02 cho trạm 7440 và từ 2024-11-19 đến 2026-12-01 cho trạm 3276359. Dùng khoảng ngày của từng tệp khi đối chiếu giấy phép, kể cả các bản ghi nằm ngoài cửa sổ thí nghiệm 36 tháng.

Hồ sơ giấy phép theo thời kỳ của hai trạm và giấy phép nguồn GeoTIFF vẫn đang chờ xác minh. Xem [bằng chứng hiện có và quy trình bổ sung](KIEM_TRA_TRUOC_CONG_BO.md).

Client tải OpenAQ trong Phần D đã bổ sung giới hạn theo phút và giờ. Dữ liệu và kết quả lưu theo bản tích hợp V5 (nguồn 104358Z); chưa tái lập toàn bộ sau hợp nhất client. Xem kết quả kiểm thử và bằng chứng truy xuất trong [checklist](KIEM_TRA_TRUOC_CONG_BO.md).

## 4. Dữ liệu PM2.5 theo giờ trong bản tích hợp

| Mã trạm | Ngày UTC đầu | Ngày UTC cuối | Số bản ghi |
| --- | --- | --- | ---: |
| 7440 | 2016-11-09 | 2023-11-02 | 54,039 |
| 3276359 | 2024-11-19 | 2026-12-01 | 16,472 |

Nguồn: [CSV D1](../results/part_D/D1/D1_04_PM25_THEO_GIO_DU_LIEU_GOC.csv). Số bản ghi không đồng nghĩa số giờ hợp lệ sau lọc. Bản xuất notebook được lưu trong [HO_SO](../results/part_D/HO_SO/).
