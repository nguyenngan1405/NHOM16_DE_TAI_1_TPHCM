# A3. Lasso và Elastic Net bằng hạ tọa độ (Coordinate Descent)

> Kết quả lưu từ notebook của nhóm; số liệu thực nghiệm được giữ nguyên trong lần chuẩn hóa tài liệu.

## 1. Kết quả kiểm chứng hội tụ & tối ưu
- Chuẩn đối chiếu: scikit-learn Lasso & ElasticNet
- Sai lệch / phần dư KKT tối đa (Lasso): 9.836e-10
- Sai lệch / phần dư KKT tối đa (Elastic Net): 9.015e-10
- Tổng số vòng lặp trung bình với warm start: Lasso = 5.6, Elastic Net = 6.0

## 2. Kết luận
Thuật toán hạ tọa độ kết hợp khởi động ấm (warm start) dọc lưới $\lambda$ giảm dần hội tụ rất nhanh (chỉ vài vòng lặp cho mỗi giá trị $\lambda$ kế tiếp) và thỏa mãn điều kiện tối ưu KKT dưới vi phân.
