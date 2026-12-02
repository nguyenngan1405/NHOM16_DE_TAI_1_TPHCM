# Hướng dẫn tái lập thực nghiệm

## 1. Yêu cầu

- Python 3.10 trở lên (khuyến nghị dùng môi trường ảo).
- Các thư viện trong `docs/requirements.txt`.
- Phần D cần `OPENAQ_API_KEY` hợp lệ để truy vấn OpenAQ v3.
- Phần D cần hai dữ liệu có sẵn trong kho mã: `data/raw/rice_grid_HCM.npz` và `data/raw/FIRMS_DIEM_NHIET_GOC_CO_TOA_DO.csv`. Nếu thiếu cache FIRMS, cần bổ sung từ nguồn dữ liệu đã thu thập; tập lệnh không tự tải hàng chục phút dữ liệu FIRMS ngoài ý muốn.

## 2. Cài đặt môi trường

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -r docs/requirements.txt
```

## 3. Chạy lại

Chạy tất cả A–D:

```bash
# macOS/Linux
export OPENAQ_API_KEY='YOUR_OPENAQ_API_KEY'
bash scripts/reproduce.sh

# Windows PowerShell
$env:OPENAQ_API_KEY='YOUR_OPENAQ_API_KEY'
python scripts/run_notebooks.py
```

Chỉ chạy từng phần:

```bash
bash scripts/reproduce.sh --part A
bash scripts/reproduce.sh --part B
bash scripts/reproduce.sh --part C
bash scripts/reproduce.sh --part D
```

Kiểm tra điều kiện mà chưa chạy notebook:

```bash
bash scripts/reproduce.sh --check-only
```

Có thể tăng thời gian tối đa cho mỗi notebook, ví dụ 3 giờ:

```bash
bash scripts/reproduce.sh --timeout 10800
```

## 4. Kết quả ở đâu?

Mỗi lần chạy tạo thư mục riêng tại `reproduction/runs/<thời_gian>/`:
- `part_A/` ... `part_D/`: dữ liệu đầu ra do notebook sinh ra.
- `executed_notebooks/`: notebook sau khi thực thi, có output và execution count.
- `execution.log`: nhật ký chạy để truy lỗi.

Kết quả chạy mới không ghi đè các CSV/kết quả nghiệm thu đã lưu trong `results/`.

## 5. Điều kiện và giới hạn

- `verify_repository.py` chỉ kiểm tra cấu trúc, notebook và một số CSV; nó không thay thế việc chạy thực nghiệm.
- `run_notebooks.py` thực sự thực thi notebook bằng Jupyter nbconvert và dừng ngay khi một notebook lỗi.
- Phần D truy xuất dữ liệu OpenAQ mới tại thời điểm chạy; số dòng và chỉ số có thể khác kết quả đã nộp. Không thể đảm bảo tái tạo bit-for-bit nếu API thay đổi dữ liệu lịch sử hoặc dữ liệu nguồn không còn cùng phiên bản.
- ERA5 là dữ liệu tái phân tích lịch sử, không phải dự báo khí tượng vận hành.
- Không đưa API key vào notebook, tệp cấu hình được commit, log hoặc Git.

## 6. Google Colab
Dùng `KIEM_THU_TAI_LAP.ipynb` ở thư mục gốc. Timeout 7200 giây áp dụng mỗi cell, không phải toàn notebook. Bản sao thực thi bỏ thao tác tải ZIP qua giao diện và mount Drive; sử dụng dữ liệu và nhật ký FIRMS trong kho.


## 7. Sử dụng D4.8

Sau khi khởi tạo D1–D4, nhập ngày t và giới hạn thiếu 1–7 ngày trong biểu mẫu D4.8. Chạy lại ô này khi đổi ngày, không cần chạy lại A–C. Chương trình tự chọn nguồn phù hợp; ngưỡng giờ mặc định 12/24 có thể chỉnh. Chạy ô xuất ZIP cuối notebook để lưu. Nếu phiên Colab mất biến, chạy lại Phần D. D5.9 là kiểm thử tùy chọn chưa có kết quả đầy đủ.

## 8. Minh chứng kiểm thử
Xem `docs/TRANG_THAI_KIEM_THU.md` và `reproduction/evidence/`. Đối chiếu theo đường dẫn tương đối để phân biệt từng trạm; không yêu cầu dữ liệu API thay đổi phải khớp tuyệt đối.


Bằng chứng hiện có thuộc phiên bản trước khi tích hợp D mới. Chưa xác nhận chạy không tương tác toàn bộ bản tích hợp trên máy cục bộ.
