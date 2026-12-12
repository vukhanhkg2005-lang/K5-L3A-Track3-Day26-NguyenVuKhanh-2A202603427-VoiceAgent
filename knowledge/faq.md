# Hỏi đáp quy trình làm và nộp lab Day 26

Dành cho học viên Track 3A và 3B. Nguồn: [README](../README.md), [Checkpoints](../CHECKPOINTS.md), [Hướng dẫn nộp](../SUBMISSION.md), [Quy định](../RULES.md) và [Tiêu chí chấm](../RUBRIC.md).

## Làm cá nhân hay lập nhóm mấy người?
Bạn có thể làm cá nhân. Nếu làm chung lab, mỗi nhóm có 2 hoặc 3 bạn. Nhóm dùng một repo của trưởng nhóm và điền đủ thông tin thành viên cùng phần việc trong TEAM.md.

## Đặt tên repo cá nhân và repo nhóm thế nào?
Repo cá nhân theo mẫu K5-L3A-Track3-Day26-HoTen-MSSV-VoiceAgent. Repo nhóm dùng TenNhom thay cho cụm HoTen-MSSV. Dùng mã lớp của bạn và viết họ tên hoặc tên nhóm không dấu, không khoảng trắng.

## Hạn chót và gia hạn nộp bài là khi nào?
Hạn nộp là 23 giờ 59 ngày làm lab theo giờ Việt Nam. Coach có thể gia hạn tối đa 48 giờ. Việc xử lý bài nộp muộn phụ thuộc quy định của coach và chương trình.

## Nộp link repo trên LMS ra sao?
Mỗi học viên tự nộp liên kết repo trên LMS. Các thành viên cùng nhóm nộp cùng một link. Ai chưa nộp trên LMS được tính là chưa nộp bài.

## Cài đặt môi trường cần Python phiên bản nào?
Repo yêu cầu Python từ 3.11 đến 3.14. Dùng trình duyệt Chrome hoặc Edge có micro để thử giọng nói. Trên Windows, dùng lệnh py để tạo môi trường ảo rồi chạy python -m pip install -e với đối số .[dev].

## Cấu hình OpenAI API key cho baseline ở đâu?
Sao chép .env.example thành .env, điền OpenAI API key thật vào OPENAI_API_KEY và giữ các thiết lập provider mặc định. Chạy voice-agent check --online để kiểm tra key trước khi chạy agent.

## Mở trình duyệt và kết nối micro thế nào?
Chạy voice-agent run rồi mở localhost cổng 7860, đường dẫn /client. Bấm Connect và cấp quyền micro để nói chuyện với bot. Ưu tiên localhost để trình duyệt cho phép WebRTC truy cập micro.

## Knowledge base FAQ cần tối thiểu bao nhiêu mục?
Viết ít nhất 15 mục từ tài liệu thật của domain đã chọn trong knowledge/faq.md. Mỗi mục bắt đầu bằng heading cấp hai dạng câu hỏi, sau đó là nội dung trả lời.

## Bộ câu hỏi eval và nhãn ngoài phạm vi cần gì?
File eval/questions.json cần ít nhất 15 câu, gồm ít nhất ba câu ngoài phạm vi. Câu trong phạm vi dùng đúng heading của mục FAQ làm expect, câu ngoài phạm vi đặt expect bằng null. Viết lời hỏi khác heading để kiểm tra các cách diễn đạt thực tế.

## Kiểm tra retrieval offline và ngưỡng đạt thế nào?
Chạy voice-agent eval để đo tỉ lệ lấy đúng mục FAQ đứng đầu hoặc không tìm thấy mục nào với câu ngoài phạm vi. Mốc đạt là 80 phần trăm. Có thể dùng voice-agent ask kèm một câu hỏi để xem chi tiết các kết quả truy xuất.

## Tuning cần thử mấy cấu hình và hỏi mấy câu?
Thử ít nhất ba cấu hình và dùng cùng ít nhất năm câu nói cho mỗi cấu hình. Hướng dẫn tuning đề nghị đổi từng tham số một. Ghi số đo thật và lý do chọn cấu hình vào bảng có sẵn trong ARCHITECTURE.md.

## Đo latency từ lúc nào đến lúc nào?
Đo từ lúc người dùng ngừng nói tới lúc nghe thấy âm thanh đầu tiên của bot. Có thể bấm giờ theo mốc này. Log terminal có TTFB theo từng dịch vụ để xem độ trễ đến dữ liệu đầu tiên của từng phần trong pipeline.

## Transcript đánh giá giọng nói lấy ở đâu?
Với cấu hình đã chốt, nói toàn bộ câu trong bộ eval. Xem lại STT và câu bot trả lời trong file transcript của phiên ở logs/transcript-*.jsonl để điền docs/EVALUATION.md. Chỉ đưa trích đoạn cần thiết và xóa thông tin cá nhân trước khi đưa vào báo cáo.

## Video demo dài bao lâu và cần quay tình huống nào?
Clip demo quay màn hình có tiếng và kéo dài một đến hai phút. Quay cảnh bot trả lời đúng theo tài liệu, từ chối câu hỏi ngoài phạm vi và dừng khi người dùng chen lời.

## Chia sẻ link Google Drive của video ở đâu?
Tải video lên Google Drive và đặt quyền để bất kỳ ai có đường liên kết đều xem được. Dán link file dạng drive.google.com/file/d vào report/README.md. Kiểm tra khả năng mở link trong cửa sổ ẩn danh.

## Khai báo công cụ AI trong báo cáo thế nào?
Trong report/README.md, ghi công cụ AI đã dùng và phần việc công cụ hỗ trợ. Được dùng AI để hỗ trợ code và tài liệu. Latency, transcript và kết quả đánh giá phải đến từ lần chạy hoặc lần đo thật.

## Trước khi nộp cần chạy lệnh kiểm tra nào?
Chạy ruff check ., pytest -q và voice-agent submission-check. Lệnh cuối kiểm tra các mục như số lượng câu, kết quả retrieval, TODO và dạng của link video. Xem riêng kết quả GitHub Actions và quyền xem video.

## File bí mật và bản ghi nào không được commit?
Giữ API key trong .env và để file này ngoài Git. Không commit file ghi âm hay video. Nếu lỡ commit key, thu hồi key ở trang nhà cung cấp.
