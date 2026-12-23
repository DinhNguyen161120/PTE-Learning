# PTE Learning

## Bắt đầu học (từ 23/12/2026)
- [Lịch học hằng ngày](06_Study_Plans/Weekly_Schedule.md) — mỗi ngày một Essay APEUni, Reading FIB, chính tả; chỉ chữa WFD khi người học gửi.
- [Bộ 5 template Essay](02_Writing/Essay_Templates.md) — T01–T05, khung PEEL, checklist lỗi.
- [Sổ đề Essay](02_Writing/Essay_Bank/README.md) · [Tiến độ từng đề](02_Writing/Essay_Bank/Essay_Progress.csv).
- [Tiến độ ngữ pháp hiện tại](02_Writing/Grammar_Progress.md) · [Sổ lỗi Writing](02_Writing/Grammar_Errors.csv) · [Điểm Writing](02_Writing/Progress.csv).
- [Lịch ôn](05_Vocabulary/Review_Schedule.csv) · [Sổ chính tả](05_Vocabulary/Spelling_Errors.csv) · [Reading](03_Reading/).
- [Lộ trình tổng thể](ROADMAP.md) · [Dashboard](Dashboard.html).

## Lịch sử và tài liệu tham khảo
- [Bài luyện Writing cũ](02_Writing/Exercises) · [Lịch sử ngữ pháp chi tiết lưu trữ](02_Writing/Archive/Grammar_Progress_Through_2026-12-23.md).
- [Phân tích ngữ pháp WFD tự nộp](02_Writing/WFD_Grammar_Progress.csv).
- [Speaking](01_Speaking/) · [Listening](04_Listening/) · [Từ vựng học thuật](05_Vocabulary/). Không giao luyện Speaking/Listening trong lịch gia sư hiện tại.
- [Kế hoạch cũ lưu trữ](06_Study_Plans/Archive/). CSV lịch sử và lịch ôn là dữ liệu chuẩn, giữ đủ hàng và trạng thái. Không sao chép chúng vào nhiều file tổng quan.

Phiếu điểm Pearson, ghi âm, nhật ký Writing cá nhân và dữ liệu Dashboard sinh từ hồ sơ riêng được giữ cục bộ. Xem quy tắc trong [.gitignore](.gitignore).

## Dashboard trên máy học

Khi có dữ liệu cục bộ, Dashboard hiển thị kế hoạch, điểm và bản thu. Dấu tích nằm trong trình duyệt và cần được ghi vào bảng theo dõi nếu muốn lưu cùng tiến độ.

## Cập nhật sau buổi học
Trên GitHub: cập nhật sổ đề Essay, điểm, lỗi/thời hạn ôn và tổng quan ngắn theo AGENTS.md; không đưa dữ liệu riêng lên repo. Các bước dưới đây dành cho bản cục bộ đầy đủ trên máy học, không giả định các tệp riêng có sẵn trên GitHub.

1. Lưu tệp gốc vào thư mục kỹ năng. Thêm hàng vào CSV tương ứng theo đúng thứ tự cột. Dùng ngày YYYY-MM-DD, bỏ trống dữ liệu chưa có. Thêm điểm Pearson đầy đủ theo thứ tự thời gian. Ghi phút thực học và trạng thái ở 06_Study_Plans/Daily_Study.csv.
2. Cập nhật CURRENT_STATUS.md, LEARNING_HISTORY.md và tóm tắt trong 10_Chat_History. Nhật ký Writing cục bộ được nhập ngày 16/12, không tự đồng bộ Google Docs.
3. Đóng Excel rồi chạy từ thư mục dự án trên máy Đình bằng lệnh dưới. Báo cáo Excel và dữ liệu cho Dashboard được tạo lại từ CSV. Chỉnh trực tiếp Excel chỉ có hiệu lực trong bản đó. Bản Excel trước được giữ ở 99_Archive/Backups. Đồ thị số câu tháng 12 và các bản thu mẫu được cố định trong HTML.

    ~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 tools/refresh.py

Báo cáo đọc kết quả gần nhất từ dòng cuối của 07_Tests/Test_History.csv. Hai nguồn luyện và thi thật được trình bày riêng. Hồ sơ có bản ghi giọng nói và phiếu điểm cá nhân. Giữ riêng tư khi chia sẻ thư mục. Bản sao cùng máy không bảo vệ khi mất máy.
