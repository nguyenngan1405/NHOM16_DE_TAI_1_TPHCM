# Kiểm tra trước khi công bố kho Git

Gói dùng để kiểm tra nội bộ. Tình trạng dưới đây áp dụng cho kho và toàn bộ phạm vi dữ liệu được lưu. Đã cập nhật client OpenAQ trong notebook D. Kết quả nghiệm thu là kết quả đã lưu trước lần cập nhật client.

| Mục trong PDF | Tình trạng và bằng chứng |
| --- | --- |
| OpenAQ 7440 và 3276359 | Đã có notebook xác minh riêng. Chờ kết quả API có xác thực cho cả hai trạm. |
| Nguồn, giấy phép và script lưới lúa | Đã ghi nhận dấu vết trong kho và lập hướng dẫn truy tìm. Chờ GeoTIFF hoặc hồ sơ nguồn và điều khoản tương ứng. |
| Hạn mức API | Đã sửa và kiểm thử limiter OpenAQ trong Phần D theo hai cửa sổ trượt. Nhật ký hiện có chưa đủ để kiểm toán toàn bộ yêu cầu HTTP lịch sử. |
| robots.txt | Đã rà soát các hostname trong Phần D và thử truy xuất. Xem hồ sơ lần truy xuất mới trong `reproduction/evidence/ROBOTS_API.json`; trạng thái thiếu mã HTTP là chưa có phản hồi xác minh. |
| Đổi API key đã chia sẻ | Chủ tài khoản thực hiện nếu key từng bị lộ. Tạo key mới trong tài khoản và cập nhật Colab Secrets. |
| Datasheet và tài liệu pháp lý | Đã cập nhật phạm vi ngày và liên kết hồ sơ xác minh. |
| Dữ liệu trong lịch sử Git | Đã kiểm tra đường dẫn qua các refs của bản trước; bản rút gọn không chứa lịch sử Git cũ. Kho chứa dữ liệu gốc và tệp dẫn xuất đang chờ xác nhận quyền chia sẻ. |
| Đóng gói | Bản rút gọn dùng nội bộ không kèm lịch sử Git cũ. |
| GitHub và URL cho LaTeX | Kho đầu vào chưa có remote. Chờ xác nhận quyền chia sẻ và đích xuất bản. URL chính thức được bổ sung vào báo cáo LaTeX riêng sau khi có đích. |

## OpenAQ

| Trạm | Cảm biến | Ngày UTC đầu–cuối trong CSV PM2.5 giờ đã lưu | Số dòng |
| --- | --- | --- | ---: |
| 7440, US Diplomatic Post: Ho Chi Minh City | 21631 | 2016-11-09 đến 2023-11-02 | 54.039 |
| 3276359, CMT8 | 11357424 | 2024-11-19 đến 2026-12-01 | 16.472 |

Nguồn số đếm là cột thời điểm bắt đầu UTC trong `results/part_D/D1/D1_04_PM25_THEO_GIO_DU_LIEU_GOC.csv`. Đây là biên của tệp đã lưu. Dữ liệu có thể có khoảng trống.

Mở [notebook xác minh](../XAC_MINH_GIAY_PHEP_OPENAQ.ipynb) trong Colab, cấp quyền Secret `OPENAQ_API_KEY` và chạy để lấy JSON. Đối chiếu `provider`, `sensor`, `dateFrom` và `dateTo` với thời kỳ của từng tệp định chia sẻ. Đọc `redistributionAllowed`, `modificationAllowed`, `attributionRequired`, `shareAlikeRequired`, `sourceUrl` và điều khoản gốc. Nếu API thiếu giấy phép hoặc thiếu khoảng thời gian, yêu cầu xác nhận từ nhà cung cấp trước khi chia sẻ phần tương ứng.

## Lưới đất lúa

Tệp `data/raw/rice_grid_HCM.npz` chứa `years`, `frac`, `intensity_x10`, `lon0`, `lat0`, `half` và `step`. Notebook D3.0 nhắc đến GeoTIFF 10 m, lưới 0,005° và tên `scripts/build_rice_grid.py`. Chưa tìm thấy GeoTIFF hay script đó trong kho và các thư mục bàn giao cục bộ đã kiểm tra.

1. Tìm GeoTIFF, tên bộ dữ liệu, phiên bản, năm, đơn vị phát hành, URL/DOI và script hoặc notebook gốc từ thành viên phụ trách, thư mục Drive hoặc lịch sử tải.
2. Xác minh điều khoản cho từng sản phẩm/năm, kể cả nguồn khác được nhắc cho 2017–2018. Ghi lại quyền biến đổi và phân phối lưới dẫn xuất, cùng yêu cầu ghi công.
3. Lấy dữ liệu và mã qua nguồn có quyền truy cập. Ghi nhận checksum của dữ liệu đầu vào, hệ tọa độ, mã lớp, vùng cắt, thứ tự trục, lưới đích và cách xử lý giá trị thiếu. Đối chiếu mảng đầu ra và đặc trưng D3 với bản nghiệm thu trước khi dùng lưới dựng lại. Nếu thay nguồn, mã hoặc dữ liệu, chạy lại các bước D bị ảnh hưởng.

## Hạn mức và phạm vi robots.txt

| Dịch vụ | Mã Phần D | Kết quả rà soát |
| --- | --- | --- |
| OpenAQ v3 | Cache, khoảng cách 1,25 giây/request, retry và đọc `Retry-After` | Hạn mức thông thường 60/phút, 2.000/giờ trên mỗi key. Client mới tính tất cả lần thử GET, kể cả thử lại, trong hai cửa sổ trượt 60 giây và 3.600 giây. HTTP 429 áp dụng thời gian chờ theo header cho cả lần thử lại và lần gọi kế tiếp. Bộ đếm áp dụng cho một đối tượng client trong phiên D1. Các phiên chạy đồng thời với cùng một key có quota chung ở máy chủ. [Tài liệu](https://docs.openaq.org/using-the-api/rate-limits) |
| Open-Meteo | API archive và forecast. Client archive có retry | Gói miễn phí công bố 600/phút, 5.000/giờ, 10.000/ngày và 300.000/tháng. Retry của client archive giới hạn thời gian chờ ở 120 giây, nên cần theo dõi phản hồi và dừng phiên nếu quota yêu cầu chờ lâu hơn. [Điều khoản](https://open-meteo.com/en/terms) |
| NASA FIRMS | Cache, retry khi gặp 429/503, nghỉ 0,2 giây trong vòng lặp | Hạn mức MAP_KEY là 5.000 giao dịch/10 phút. Một yêu cầu lớn có thể tính nhiều giao dịch. Theo dõi `current_transactions` qua API kiểm tra MAP_KEY và bảo mật key. [Tài liệu](https://firms.modaps.eosdis.nasa.gov/api/map_key/) |

Các nhật ký D1 và `data/raw/` phục vụ truy vết dữ liệu. Chúng chưa cho thấy đầy đủ từng lần retry, thời điểm gửi yêu cầu và quota còn lại. Nếu cần kiểm toán phiên mới, lưu thời gian UTC, tên dịch vụ, đường dẫn endpoint đã bỏ thông tin bí mật, mã HTTP, số lần thử, thời gian chờ và header quota có sẵn.

Trong Phần D, các kết nối đã rà soát dùng API chính thức. Phạm vi kiểm tra robots.txt gồm bốn hostname dưới đây. Hồ sơ mới lưu URL, thời gian UTC, mã HTTP và nội dung khi tải được. Có thể chạy `python scripts/check_robots_api.py --output ROBOTS_API.json` trên máy có kết nối tới các máy chủ nguồn. Theo [RFC 9309](https://www.rfc-editor.org/rfc/rfc9309), robots.txt nêu quy tắc cho crawler trên máy chủ tương ứng. Mã Phần D dùng các endpoint API công bố. Nếu bổ sung crawler, lưu bản robots.txt theo đúng hostname, thời gian UTC, mã HTTP và nội dung. Áp dụng điều khoản API và giấy phép dữ liệu độc lập với robots.txt.

- https://api.openaq.org/robots.txt
- https://archive-api.open-meteo.com/robots.txt
- https://api.open-meteo.com/robots.txt
- https://firms.modaps.eosdis.nasa.gov/robots.txt

## Dữ liệu trong lịch sử Git

Rà soát danh mục bằng `git log --all --name-only --format=`. NPZ xuất hiện trong lịch sử. Cần kiểm tra cả `data/raw/`, CSV PM2.5 theo giờ trong D1, các bản sao/đầu ra D2–D5 có chứa số đo, hình, và dữ liệu nhúng trong đầu ra notebook. Kiểm tra theo tên không đủ để phát hiện bí mật nhúng trong nội dung. Xóa tệp ở commit mới nhất vẫn để lại bản cũ trong lịch sử.

Nếu quyền phân phối chưa được xác nhận, giữ gói này riêng. Để tạo kho công khai chỉ chứa mã, tạo lịch sử mới từ danh sách tệp đã duyệt và kiểm tra cả tệp đính kèm, đầu ra notebook, manifest, dữ liệu dẫn xuất và bí mật trước khi push. Thay dữ liệu không được phân phối bằng hướng dẫn lấy dữ liệu hợp lệ.

## Kiểm thử và rà soát khóa

- `python scripts/test_openaq_limits.py` kiểm tra lần thứ 61 trong một phút, lần thứ 2.001 trong một giờ, retry HTTP 429, thời gian hoãn sau khi hết lượt retry và redirect. Dùng đồng hồ và HTTP mô phỏng. Không gọi OpenAQ và chưa chạy lại toàn bộ A–D.
- Đã quét 153 blob văn bản có thể truy cập từ mọi refs của kho đầu vào, gồm notebook nguyên bản và đầu ra, với các mẫu gán khóa OpenAQ/FIRMS và URL FIRMS. Không ghi nhận ứng viên theo mẫu đã kiểm tra. Khóa ở định dạng khác hoặc dữ liệu ngoài kho nằm ngoài kết quả quét này.
- Chủ tài khoản cần cấp lại khóa OpenAQ nếu khóa cũ từng được chia sẻ. Phiên kiểm tra chưa có khóa hợp lệ hoặc quyền truy cập tài khoản để đổi khóa.

Nếu cần bản Git công khai chỉ chứa mã, tạo một lịch sử mới. Tệp dữ liệu gốc, kết quả dẫn xuất, đầu ra notebook và lịch sử kho nội bộ được bỏ khỏi bản này. Dùng bản nội bộ để xem kết quả nghiệm thu trước đó.

## Kết quả robots.txt đã lưu

| Máy chủ | HTTP | Nội dung liên quan |
| --- | ---: | --- |
| api.openaq.org | 404 | Không tìm thấy robots.txt tại đường dẫn đã kiểm tra. |
| archive-api.open-meteo.com | 200 | `User-agent: *` và `Disallow: /`. |
| api.open-meteo.com | 200 | `User-agent: *` và `Disallow: /`. |
| firms.modaps.eosdis.nasa.gov | 200 | Có `Allow: /api/` và các quy tắc cụ thể khác. |

Tuân thủ quy tắc crawler khi xây dựng crawler trên các host này. Việc gọi API chính thức và chia sẻ dữ liệu vẫn phải theo điều khoản của dịch vụ và giấy phép dữ liệu. Xem JSON bằng chứng để đọc toàn bộ nội dung.
