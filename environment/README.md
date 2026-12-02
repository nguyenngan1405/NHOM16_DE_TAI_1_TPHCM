# Môi trường thực nghiệm

## Tham chiếu

Xem [thông tin môi trường](../docs/MOI_TRUONG.json), [danh sách thư viện](../docs/requirements.txt) và [phiên bản đã ghi nhận](../docs/requirements_versioned_runtime.txt). Colab có thể thay đổi phiên bản Python và thư viện theo thời gian.

## Cài đặt

Từ thư mục gốc repository:

```bash
python -m venv .venv
python -m pip install -r docs/requirements.txt
```

Kích hoạt môi trường ảo trước khi cài. Phần D cần OpenAQ API key được cấp riêng và dữ liệu FIRMS/lưới lúa. Không lưu khóa trong Git. Xem [hướng dẫn tái lập](../docs/HUONG_DAN_TAI_LAP.md).
