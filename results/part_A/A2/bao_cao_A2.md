# A2. Hồi quy Ridge qua phân rã SVD

> Kết quả lưu từ notebook của nhóm; số liệu thực nghiệm được giữ nguyên trong lần chuẩn hóa tài liệu.

## 1. Kiểm chứng đối chiếu
- Chuẩn đối chiếu: scikit-learn Ridge
- Sai lệch tối đa trên toàn bộ 50 giá trị $\lambda \in [10^-3, 10^4]$: 3.109e-15
- Hệ số chặn không bị phạt: khi $\lambda \to \infty$, các $\hat{\beta}_j \to 0$ còn hệ số chặn tiến về $\bar{y} = 4.9441$ (giá trị tại $\lambda=10^4$: 4.9441).

## 2. Phân tích tác động của $\lambda$
Khi $\lambda$ tăng, nhân tử co $d_j^2/(d_j^2 + \lambda)$ giảm dần, đặc biệt co mạnh các phương có giá trị kỳ dị $d_j$ nhỏ (phương đa cộng tuyến), giúp giảm phương sai ước lượng nhưng làm tăng độ chệch.
