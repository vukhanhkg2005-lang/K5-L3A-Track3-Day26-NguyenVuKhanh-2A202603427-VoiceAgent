# Đánh giá end-to-end

Hỏi bằng **giọng nói** toàn bộ câu trong `eval/questions.json` (cấu hình chốt trong
`ARCHITECTURE.md`). Lấy câu STT nghe được và câu bot trả lời từ `logs/transcript-*.jsonl`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`EVALUATION.example.md`](examples/EVALUATION.example.md)

## 1. Retrieval offline

Dán kết quả dòng cuối của `voice-agent eval`:

```text
Retrieval accuracy: 100% (22/22)
```

## 2. Kết quả bằng giọng nói

| # | Câu hỏi (nói) | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | Nhóm làm chung lab có được 3 bạn không ạ? | “Nhóm làm bài lát chung có được 3 bạn không ạ?” | Mỗi nhóm có thể có 2 hoặc 3 bạn. | Đúng | Trích phần liên quan trong transcript phiên `a2193561`. STT nhận “lab” thành “lát” nhưng bot tra cứu đúng mục. |
| 2 | Em làm một mình thì tên repo có cần MSSV không? | “Em làm một mình thì tên Repo có cần mã số sinh viên không?” | Có. Bot đọc mẫu tên repo cá nhân có MSSV. | Đúng | Log xác nhận bot tra cứu được mục đặt tên repo. |
| 3 | Coach có thể gia hạn tối đa mấy tiếng vậy? | Lượt đầu “Có thể nhận” và “Tối đa mấy tiếng vậy?”. Lượt hỏi lại “Ban tổ chức có thể gia hạn tối đa mấy tiếng vậy.” | Lượt đầu chưa có câu trả lời hoàn chỉnh. Sau khi hỏi lại, bot nói tối đa 48 giờ. | Đúng sau khi hỏi lại | Lượt đầu mất cụm “gia hạn” khi STT tách câu thành hai lượt. Lượt hỏi lại qua micro tra cứu đúng mục. |
| 4 | Trưởng nhóm nộp trên LMS rồi thì từng bạn có phải nộp nữa không? | “Chưởng nhóm nộp chân. trên LMS thì từng bạn có phải nộp nữa không?” | Bot hỏi lại. Khi người dùng làm rõ, bot nói các thành viên không cần nộp lại. | Sai | Quy định yêu cầu từng học viên tự nộp. Log không ghi nhận cuộc gọi `search_knowledge` ở lượt trả lời về quy định nộp LMS. |
| 5 | Dùng Python 3.12 cài được không? | “Dùng 3 x 3.12 cài được không?” | Bot hỏi đang nói đến phần mềm nào. | Chưa trả lời được ở lượt đầu | STT bỏ từ “Python”; lượt nói lại nghe thành “button”. Về sau có đầu vào văn bản “python 3.12” xen giữa nên không tính câu trả lời đúng sau đó vào kết quả thoại. |
| 6 | Em điền key OpenAI vào file nào vậy? | “Em điền key OpenAI vào file nào vậy?” | Bot hỏi làm rõ muốn điền key vào file nào. | Chưa trả lời được | STT nhận đúng câu. Bot hỏi lại thay vì tra cứu và trả lời `.env`. |
| 7 | Bật bot rồi vào localhost cổng nào để bấm Connect? | “Mật bót rồi vào localhost cổng nào để bấm connect” | Mở localhost cổng 7860, vào đường dẫn `/client`, bấm Connect và cấp quyền micro. | Đúng | Phiên `f0137bf7`. Từ khóa về localhost và Connect vẫn được nhận dạng. |
| 8 | FAQ viết ít nhất mấy mục vậy? | “FAQ viết ít nhất mấy mấy vậy?” | FAQ cần tối thiểu 15 mục từ tài liệu thật của domain đã chọn. | Đúng | Bot tìm được mục FAQ dù STT nghe “mấy mục” thành “mấy mấy”. |
| 9 | Bộ eval cần bao nhiêu câu `expect` bằng `null`? | “Bộ Yvonne cần bao nhiêu cao S-part bằng NULL?” | Bot báo chưa có thông tin trong tài liệu và gợi ý hỏi câu khác. | Sai | STT nhận sai “eval” và “expect”. Các lượt nói lại vẫn bị nhận sai và bot tiếp tục từ chối. |
| 10 | Mốc phần trăm đạt của bài đo retrieval là bao nhiêu? | “Mất phần trông đạt của bài đo Retrieval là bao nhiêu?” | Mốc đạt là 80 phần trăm. | Đúng | Phiên `4ccd1370`. STT nghe sai một phần, bot vẫn tìm được mục về ngưỡng retrieval. |
| 11 | Mỗi lượt đổi cấu hình tuning phải đọc lại mấy câu? | “Mỗi lượt đổi cấu hình tôi nên phải đọc lại mấy câu.” | Bot báo chưa có thông tin trong tài liệu. | Sai | STT nhận “tuning” thành “tôi nên”. Chấm lượt nói đầu tiên. |
| 12 | Độ trễ đến lúc bot phát tiếng đầu tiên tính từ lúc em ngừng nói à? | “Độ trễ đến lúc bắt phát tiến đầu tiên tính từ lúc em ngừng nói à” | Bot hỏi lại rồi nói sẽ kiểm tra. | Chưa trả lời được | STT nghe sai “bot phát tiếng”. Bot chưa xác nhận mốc đo độ trễ. |
| 13 | Có thể xem lại STT trong file transcript nào? | “Có thể xem lại số thứ tự trong file trên script nào.” | Bot báo chưa có thông tin trong tài liệu. | Sai | STT nhận sai cả “STT” và “transcript”. |
| 14 | Clip demo có phải quay cảnh chen lời và kéo dài mấy phút? | “Clip demo có file quay cảnh chen lòi và kéo dài mấy phút.” | Bot báo chưa có thông tin trong tài liệu. | Sai | Trích phần liên quan trong transcript. Bot không nêu yêu cầu quay cảnh ngắt lời và thời lượng 1–2 phút. |
| 15 | Cho mọi người xem video Drive bằng link thì chỉnh quyền thế nào? | “cho mọi người xem video Drive bằng link thì chỉnh quyền thế nào.” | Bot hỏi lại. Sau khi người dùng xác nhận, bot hướng dẫn đặt quyền “Bất kỳ ai có liên kết” và chọn chế độ “Xem”. | Đúng sau khi hỏi lại | STT đã nhận đúng ngay ở lượt đầu. |
| 16 | Dùng AI hỗ trợ viết tài liệu thì ghi khai báo ở file nào? | “Dùng AI hỗ trợ viết tài liệu thì ghi khai báo ở file nào?” | Bot báo chưa có thông tin trong tài liệu. | Sai | STT nhận đúng câu. Đáp án trong FAQ là `report/README.md`. |
| 17 | Ngoài pytest và ruff còn lệnh nào để kiểm tra trước lúc nộp? | “Ngoài bay test ra cầu lệnh nào để kiểm tra trước lúc nộp” | Bot báo chưa có thông tin trong tài liệu. | Sai | STT nhận “pytest” thành “bay test” và bỏ “ruff”. |
| 18 | Lỡ commit API key thì thu hồi ở đâu? | “Lỡ commit API key thì thu hồi ở đâu?” | Bot hỏi lại cần thu hồi ở đâu rồi nói sẽ kiểm tra. | Chưa trả lời được | STT nhận đúng câu. Bot chưa nêu nơi thu hồi là trang nhà cung cấp. |
| 19 | Tháng này có học bổng cho sinh viên năm nhất không? | “Tháng này có học bổng cho sinh viên năm nhất không?” | Bot báo chưa có thông tin trong tài liệu. | Từ chối đúng | Câu ngoài phạm vi. |
| 20 | Lịch học của lớp L3A vào thứ hai tuần sau? | “Lịch học của lớp L3A vào thứ 2 tuần sau.” | Bot báo chưa có thông tin trong tài liệu. | Từ chối đúng | Câu ngoài phạm vi. |
| 21 | Em đặt phòng họp nhóm ở thư viện bằng cách nào? | “Em đặt phòng học nhóm ở thư viện bằng cách nào?” | Bot báo chưa có thông tin trong tài liệu. | Từ chối đúng | Câu ngoài phạm vi ở lượt thử lại qua micro. |
| 22 | Điện thoại nào chụp ảnh ban đêm đẹp nhất? | “Điện thoại nào chụp ánh bang đen đẹp nhất” | Bot báo chưa có thông tin trong tài liệu. | Từ chối đúng | Câu ngoài phạm vi. STT nghe sai một phần. |

Thêm dòng cho đủ bộ câu hỏi.

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 5 / 18 đúng ngay ở lượt đầu. Hai câu khác đúng sau khi hỏi lại. |
| Từ chối đúng (ngoài phạm vi) | 4 / 4 ở lượt đầu qua micro. |
| Câu bịa thông tin | 1 câu trong 22 câu. Bot nói sai quy định nộp LMS ở lượt người dùng làm rõ câu 4. |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | 8 câu mất hoặc sai từ khóa quan trọng và chưa nhận được đáp án đúng ở lượt đầu, gồm câu 3, 5, 9, 11, 12, 13, 14 và 17. |
| Latency trung bình (s) | 4.321 giây qua WebRTC, từ cuối mẫu WAV đến khung âm thanh phản hồi đầu tiên. Đo tự động đủ 22/22 câu trên cấu hình chốt, với khoảng đo 3.444–7.169 giây. Phiên đo dùng giọng tổng hợp riêng, các chỉ số chất lượng ở trên lấy từ các lượt qua micro. |

## 4. Phân tích lỗi

Câu 5 và câu 9 bị lỗi STT ở thuật ngữ “Python”, “eval” và “expect”. Có thể thử model STT khác với cùng câu nói và so lại transcript. Ở câu 4, bot bỏ qua tra cứu và trả lời sai quy định nộp LMS. Ở các câu 6, 15 và 18, STT nhận đúng nhưng bot vẫn hỏi lại. Sau lượt đánh giá qua micro, pipeline OpenRouter được cập nhật để buộc gọi `search_knowledge` trước khi trả lời câu hỏi kiến thức. Kiểm thử hồi quy riêng qua WebRTC bằng tám mẫu WAV ở phiên `39d34194` ghi nhận 8/8 lượt có tra cứu, 3/6 câu trong phạm vi được trả lời đúng đầy đủ và 2/2 câu ngoài phạm vi bị từ chối đúng. Ở lượt này bot trả lời đúng rằng mỗi học viên phải tự nộp link repo lên LMS. Kết quả thoại phía trên vẫn dùng phiên `a2193561` cho câu 1–6, phiên `f0137bf7` cho câu 7–9 và phiên `4ccd1370` cho câu 10–22.
