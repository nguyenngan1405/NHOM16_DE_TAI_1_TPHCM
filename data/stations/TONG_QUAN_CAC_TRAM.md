# Tổng quan các trạm PM2.5

Nguồn: bản chụp D1 ngày 02/12/2026, danh sách D1_01 và bảng sàng lọc D1_21 trong `../logs/D1/`. Không tải thêm dữ liệu.

- Tổng số: 20 trạm.
- Sử dụng chính: 7440 (US Diplomatic Post), đủ 36 tháng liên tục.
- Sử dụng bổ sung: 3276359 (CMT8), chưa đủ 36 tháng.
- Loại: 18 trạm (11 chưa đủ 36 tháng, 7 không có số đo hợp lệ).

Các bảng CSV tổng hợp phân biệt thời gian metadata UTC với thời gian số đo thực tế theo giờ Việt Nam. Các cột thống kê giữ nguyên từ D1_21. Không coi số giờ hợp lệ trước tiền xử lý là số giờ sau làm sạch.

## Dữ liệu chi tiết

`raw_hourly/`, `cleaned_hourly/`, `daily/` lần lượt tách theo mã trạm từ D1_04, D2_01 và D2_03 trong `../raw/pm25/` và `../processed/D2/`. Giữ nguyên cột, giá trị và thứ tự dòng. Dữ liệu ngày gồm cả ngày thiếu quan trắc; không phải mọi dòng đều có PM2.5 hợp lệ.

| Loại | Mã trạm | Số dòng |
|---|---|---:|
| raw_hourly | 7440 | 54039 |
| raw_hourly | 3276359 | 16472 |
| cleaned_hourly | 7440 | 70128 |
| cleaned_hourly | 3276359 | 17814 |
| daily | 7440 | 2922 |
| daily | 3276359 | 743 |

18 trạm bị loại có hồ sơ sàng lọc, không có đầy đủ chuỗi số đo lưu trong bản nghiên cứu này. Không suy diễn hoặc tạo số đo thiếu. Các bảng gốc vẫn giữ nguyên để tái lập.
