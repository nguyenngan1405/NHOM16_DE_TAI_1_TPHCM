# Trạng thái kiểm thử tái lập

## 1. Bằng chứng tái lập phiên bản trước

Nguồn: KET_QUA_TAI_LAP.zip do nhóm cung cấp; SHA256: 7e42829fe8c268a9aedd429873d89f1f9811420c8b582cf8d7ce5bb4856a5f26.

Cả A–D có returncode 0 trong nhật ký Colab. Kiểm tra notebook đã thực thi: xem `reproduction/evidence/NOTEBOOK_EXECUTION_CHECK.json`. Không chạy lại mô hình trong lần cập nhật tài liệu này.

Đối chiếu lại theo đường dẫn tương đối trong colab_out (không ghép theo tên tệp):

```
part  status   
A     EXACT         7
B     EXACT         9
C     EXACT         4
D     DIFFERENT    16
      EXACT        69
```

Chi tiết cột và số ô khác biệt: `reproduction/evidence/CSV_COMPARISON_BY_PATH.csv`. Các khác biệt được giữ nguyên, không sửa dữ liệu để ép khớp. Không khẳng định tái lập tuyệt đối hoặc nguyên nhân của mọi khác biệt. Kết quả nghiệm thu gốc giữ nguyên.

Bản ZIP kiểm thử gốc do nhóm giữ riêng; kho Git chứa báo cáo kiểm thử và mã đối chiếu, không chứa toàn bộ cache/API hoặc notebook chạy lại.

## 2. Phân tích khác biệt
89/105 CSV khớp theo pandas; 16 CSV khác ở D1, D2 và DOI_CHIEU_THAY. Không còn trường hợp trùng tên chưa xác định. Các cột khác biệt thuộc thời điểm truy xuất/xuất, metadata thời gian trạm, số bản ghi nhật ký, giờ hợp lệ và hash snapshot. Các bảng D4, D5 đối chiếu đều khớp. Đây là quan sát trên hai bộ kết quả, không chứng minh API là nguyên nhân duy nhất. Không cần sửa thuật toán để ép khớp.

## 3. Trạng thái bản tích hợp

| Hạng mục | Trạng thái |
| --- | --- |
| A1 V6 | 25 bộ dữ liệu, 5 seed mỗi mức; kiểm tra lại Mean và SD mẫu từ CSV nhóm cung cấp, tất cả khớp; không chạy lại notebook trong lần tích hợp |
| D4/D5 đánh giá chính | Kết quả đã lưu Hai bảng D4_01 và D5_07 khớp V4 khi đọc CSV |
| D4.8 nhiều bước | Có CSV lượt mới nhất và bảng đối chiếu tích lũy 114 dòng |
| D5.9 | Chưa có kết quả đầy đủ |
| Tái lập toàn bộ D sau hợp nhất | Chưa thực hiện |

Xem [kết quả D](../results/part_D/) và [hướng dẫn tái lập](HUONG_DAN_TAI_LAP.md).
