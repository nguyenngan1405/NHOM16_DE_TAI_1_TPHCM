# Đạo đức, pháp lý và quyền sử dụng dữ liệu

Rà soát tài liệu nguồn ngày 2026-12-01. Phạm vi: nghiên cứu học thuật dự báo PM2.5 TP.HCM; không phải dịch vụ thương mại hay cảnh báo sức khỏe vận hành.

## 1. Nguồn và ghi công

| Nguồn | Điều kiện và tình trạng xác minh |
|---|---|
| OpenAQ v3 | Ghi công OpenAQ và nhà cung cấp gốc; giấy phép phụ thuộc từng nguồn, không mặc định tất cả là CC BY. Metadata lưu trong D1 cho thấy trạm 7440 (sensor 21631) là US Diplomatic Post: Ho Chi Minh City, provider Ho Chi Minh City; trạm 3276359 (sensor 11357424) là CMT8, provider AirGradient. Chưa xác minh giấy phép cụ thể của từng trạm và quyền tái phân phối. |
| Open-Meteo Historical API / Copernicus ERA5 | Dữ liệu API CC BY 4.0; ghi công Open-Meteo và Copernicus Climate Change Service, nêu biến đổi (tổng hợp giờ/ngày, ghép đặc trưng). API miễn phí chỉ dành cho phi thương mại. |
| NASA FIRMS | VIIRS Suomi-NPP 375 m, SP/NRT theo notebook D3.0; ghi công NASA FIRMS/LANCE/ESDIS và dẫn trang nguồn, tuyên bố miễn trừ. Điểm nóng không chứng minh chắc chắn đốt rơm rạ. |
| Lưới đất lúa | `data/raw/rice_grid_HCM.npz`, dẫn xuất từ GeoTIFF 10 m thành lưới 0,005 độ theo notebook D3.0. Chưa có tên sản phẩm, DOI/URL gốc, giấy phép hoặc script build_rice_grid.py trong kho này; 2017–2018 khác nguồn theo notebook. Không suy đoán giấy phép. Nhóm cần bổ sung hồ sơ gốc và xác nhận quyền chia sẻ trước khi công khai. |

## 2. Tài liệu chính thức

- OpenAQ Terms: https://docs.openaq.org/about/terms
- OpenAQ Licenses: https://docs.openaq.org/resources/licenses — kiểm tra giấy phép của nguồn gốc, quyền sửa đổi và tái phân phối trước khi công bố.
- OpenAQ rate limits: https://docs.openaq.org/using-the-api/rate-limits
- OpenAQ API key: https://docs.openaq.org/using-the-api/api-key
- Open-Meteo Terms: https://open-meteo.com/en/terms
- Open-Meteo Licence: https://open-meteo.com/en/licence
- CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Open-Meteo citation: Zippenfenig, P. (2023), Open-Meteo.com Weather API, https://doi.org/10.5281/ZENODO.7970649
- NASA FIRMS: https://www.earthdata.nasa.gov/data/tools/firms — xem mục ghi công và disclaimer.
- NASA FIRMS API: https://firms.modaps.eosdis.nasa.gov/api/

## 3. Truy cập có trách nhiệm

OpenAQ công bố 60 yêu cầu/phút và 2.000/giờ cho gói thông thường. Client Phần D duy trì khoảng cách 1,25 giây và hai cửa sổ trượt 60 lần thử/phút, 2.000 lần thử/giờ cho một đối tượng client. HTTP 429 kích hoạt thời gian chờ theo Retry-After và x-ratelimit-reset nếu có. Không chạy đồng thời nhiều phiên bằng cùng khóa; theo dõi header hạn mức, dừng khi hết quota và không lách giới hạn. Open-Meteo công bố giới hạn miễn phí dưới 600/phút, 5.000/giờ, 10.000/ngày; cách tính có thể phụ thuộc độ dài truy vấn và số biến. FIRMS dùng cache và nhật ký; notebook mô tả hạn mức 5.000 giao dịch/10 phút, cần kiểm tra quota hiện hành trước khi tải mới. Không khẳng định đã kiểm toán đầy đủ mọi request lịch sử.

Quy trình dùng API chính thức, không thu thập bằng scraping giao diện web. robots.txt cần kiểm tra nếu bổ sung crawler; không dùng robots.txt thay cho điều khoản API hoặc giấy phép. Lần truy xuất mới được ghi trong reproduction/evidence/ROBOTS_API.json, gồm mã HTTP và nội dung nếu lấy được.

## 4. Quyền riêng tư và bảo mật

Dữ liệu nghiên cứu là đo môi trường, tọa độ trạm, khí tượng, điểm nóng vệ tinh và lưới đất lúa; không chủ đích thu thập giọng nói, tin nhắn, ảnh người hoặc hồ sơ cá nhân. Không suy luận danh tính/chủ sở hữu từ tọa độ; nếu bổ sung dữ liệu cá nhân phải đánh giá quy định hiện hành, cơ sở xử lý, đồng ý và ẩn danh phù hợp yêu cầu đề bài. Không có thí nghiệm vật lý hoặc ghi hình người trong phạm vi này.

Dùng Colab Secrets hoặc biến môi trường cho OPENAQ_API_KEY và FIRMS MAP_KEY; không chia sẻ khóa, không commit, không ghi log URL chứa khóa. Đổi khóa đã từng chia sẻ. Mỗi người chạy dùng khóa được cấp cho chính mình.

## 5. Điều kiện trước khi đưa lên GitHub

Kho này giữ nguyên dữ liệu nghiệm thu để kiểm chứng nội bộ. Chưa xác nhận quyền công khai toàn bộ dữ liệu nguồn/dẫn xuất, nhất là lưới lúa và dữ liệu từng trạm OpenAQ. Không công khai ZIP hoặc push lên repository công khai cho đến khi xác minh quyền; nếu không có quyền phân phối, phải loại dữ liệu liên quan khỏi cả lịch sử Git công khai và thay bằng hướng dẫn/tập lệnh thu thập hợp lệ. Repository riêng tư cũng không tự động thay thế quyền chia sẻ. Báo cáo LaTeX có thể dẫn URL kho được cấp quyền cho giảng viên sau khi nhóm hoàn tất bước này.

## 6. Hồ sơ rà soát bổ sung

[Bảng kiểm tra trước khi công bố](KIEM_TRA_TRUOC_CONG_BO.md) ghi rõ phạm vi dữ liệu lưu trữ, vị trí các dữ liệu còn trong lịch sử, kết quả đối chiếu hạn mức từng dịch vụ và tình trạng truy xuất robots.txt. [Notebook OpenAQ](../XAC_MINH_GIAY_PHEP_OPENAQ.ipynb) xuất hồ sơ API của hai trạm để đối chiếu giấy phép theo đúng thời kỳ.
