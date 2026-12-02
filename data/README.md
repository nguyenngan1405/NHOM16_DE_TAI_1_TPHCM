# Dữ liệu nghiên cứu PM2.5 TP. Hồ Chí Minh

Bản chụp từ Git V6 rút gọn (nguồn nghiên cứu 02/12/2026), không tải mới và không thay đổi giá trị.

- `raw/`: sáu tệp FIRMS, nhật ký và lưới lúa gốc giữ nguyên vị trí để tương thích tập lệnh; `raw/pm25/` và `raw/meteorology/` chứa bảng quan trắc gốc.
- `logs/D1/`: danh sách trạm, nhật ký truy xuất, độ phủ, khoảng chưa tải được và chính sách cảm biến.
- `processed/D2/`: dữ liệu sạch, tổng hợp ngày, VN_AQI, kiểm tra tiền xử lý.
- `features/D3/`: bảng đặc trưng và các bảng FIRMS/đốt rơm rạ.
- `snapshots/D4_08/`: cache PM2.5, ERA5, khí tượng hiển thị và nhật ký cập nhật. Đây là bản chụp vận hành, không thay thế dữ liệu huấn luyện D1–D3.
- `splits/`: bảng phạm vi dữ liệu và gốc thời gian/nhãn đã biết.
- `NGUON_FILE.csv`: ánh xạ các bản sao bổ sung tới tệp kết quả gốc và SHA256.

Các bản sao trong `data/` được giữ đồng thời với `results/part_D/` để không phá đường dẫn và minh chứng cũ. Khi tái lập, dùng quy trình hiện có; không tự động đồng bộ hai bản. Phần A–C tạo dữ liệu thí nghiệm bằng mã notebook.

Xem `../docs/DATASHEET_TPHCM.md` và `../docs/DAO_DUC_PHAP_LY_DU_LIEU.md`. Phạm vi đầy đủ là các tệp hiện có trong nghiên cứu, không có nghĩa mọi giờ quan trắc đều đầy đủ hoặc quyền phân phối đã xác minh. Chỉ sử dụng nội bộ theo quyền nguồn dữ liệu.

- `stations/`: [tổng quan trạm](stations/TONG_QUAN_CAC_TRAM.md), danh sách chọn/loại, thời gian và dữ liệu giờ/ngày tách theo hai trạm nghiên cứu.
