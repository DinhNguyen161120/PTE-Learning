# PTE Learning

- [Bài luyện Writing](02_Writing/Exercises), gồm các bài ngữ pháp, dịch câu và viết đoạn PEEL.
- [Phân tích ngữ pháp WFD người học tự nộp](02_Writing/WFD_Grammar_Progress.csv).
- [Tiến độ Listening FIB](04_Listening/Listening_FIB/Progress.csv).
- [Tiến độ nghe từ vựng học thuật](05_Vocabulary/Academic_Listening_Progress.csv).
- [Lịch học mẫu](06_Study_Plans/Weekly_Schedule.md) và [từ vựng Read Aloud](05_Vocabulary/Vocabulary.csv).
- [Dashboard](Dashboard.html) dùng trong Chrome hoặc Safari. Mở bản tải về để sử dụng các liên kết và tính năng tương tác.

Phiếu điểm Pearson, ghi âm, nhật ký Writing cá nhân và dữ liệu Dashboard sinh từ hồ sơ riêng được giữ cục bộ. Xem quy tắc trong [.gitignore](.gitignore).

## Dashboard trên máy học

Khi có dữ liệu cục bộ, Dashboard hiển thị kế hoạch, điểm và bản thu. Dấu tích nằm trong trình duyệt và cần được ghi vào bảng theo dõi nếu muốn lưu cùng tiến độ.

## Cập nhật sau buổi học
1. Lưu tệp gốc vào thư mục kỹ năng. Thêm hàng vào CSV tương ứng theo đúng thứ tự cột. Dùng ngày YYYY-MM-DD, bỏ trống dữ liệu chưa có. Thêm điểm Pearson đầy đủ theo thứ tự thời gian. Ghi phút thực học và trạng thái ở 06_Study_Plans/Daily_Study.csv.
2. Cập nhật CURRENT_STATUS.md, LEARNING_HISTORY.md và tóm tắt trong 10_Chat_History. Nhật ký Writing cục bộ được nhập ngày 16/12, không tự đồng bộ Google Docs.
3. Đóng Excel rồi chạy từ thư mục dự án trên máy Đình bằng lệnh dưới. Báo cáo Excel và dữ liệu cho Dashboard được tạo lại từ CSV. Chỉnh trực tiếp Excel chỉ có hiệu lực trong bản đó. Bản Excel trước được giữ ở 99_Archive/Backups. Đồ thị số câu tháng 12 và các bản thu mẫu được cố định trong HTML.

    ~/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/bin/python3 tools/refresh.py

Báo cáo đọc kết quả gần nhất từ dòng cuối của 07_Tests/Test_History.csv. Hai nguồn luyện và thi thật được trình bày riêng. Hồ sơ có bản ghi giọng nói và phiếu điểm cá nhân. Giữ riêng tư khi chia sẻ thư mục. Bản sao cùng máy không bảo vệ khi mất máy.
