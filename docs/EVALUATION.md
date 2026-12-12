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

## 3. Tổng hợp

| Chỉ số | Giá trị |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 5 / 18 đúng ngay ở lượt đầu. Hai câu khác đúng sau khi hỏi lại. |
| Từ chối đúng (ngoài phạm vi) | 4 / 4 ở lượt đầu qua micro. |
| Câu bịa thông tin | 1 câu trong 22 câu. Bot nói sai quy định nộp LMS ở lượt người dùng làm rõ câu 4. |
| Lỗi STT (nghe sai làm hỏng câu trả lời) | 8 câu mất hoặc sai từ khóa quan trọng và chưa nhận được đáp án đúng ở lượt đầu, gồm câu 3, 5, 9, 11, 12, 13, 14 và 17. |
| Latency trung bình (s) | 4.321 giây qua WebRTC, từ cuối mẫu WAV đến khung âm thanh phản hồi đầu tiên. Đo tự động đủ 22/22 câu trên cấu hình chốt, với khoảng đo 3.444–7.169 giây. Phiên đo dùng giọng tổng hợp riêng, các chỉ số chất lượng ở trên lấy từ các lượt qua micro. |

## 4. Phân tích lỗi

Câu 5 và câu 9 bị lỗi STT ở thuật ngữ “Python”, “eval” và “expect”. Có thể thử model STT khác với cùng câu nói và so lại transcript. Ở câu 4, bot bỏ qua tra cứu và trả lời sai quy định nộp LMS. Ở các câu 6, 15 và 18, STT nhận đúng nhưng bot vẫn hỏi lại. Sau lượt đánh giá qua micro, pipeline OpenRouter được cập nhật để buộc gọi `search_knowledge` trước khi trả lời câu hỏi kiến thức (`RequireKnowledgeLookup` trong `src/voice_agent/bot.py`). Kiểm thử hồi quy riêng qua WebRTC bằng tám mẫu WAV ở phiên `39d34194` ghi nhận 8/8 lượt có tra cứu, 3/6 câu trong phạm vi được trả lời đúng đầy đủ và 2/2 câu ngoài phạm vi bị từ chối đúng. Ở lượt này bot trả lời đúng rằng mỗi học viên phải tự nộp link repo lên LMS. Kết quả thoại phía trên vẫn dùng phiên `a2193561` cho câu 1–6, phiên `f0137bf7` cho câu 7–9 và phiên `4ccd1370` cho câu 10–22.

## 5. Đánh giá lại đủ 22 câu sau `RequireKnowledgeLookup`, đồng bộ `AGENT_PERSONA` và Bài nâng cao C (`TurnLatencyObserver`)

Chạy lại toàn bộ 22 mẫu WAV qua WebRTC ở phiên `9ff7feaa` (`logs/transcript-9ff7feaa.jsonl`, dữ liệu WebRTC tại `logs/web-rtc-measurement/tuned-guard-turns.jsonl`, log server `logs/eval-7875.stderr.log`) với cấu hình đã đồng bộ `AGENT_PERSONA` trong `.env` / `.env.example`, bật `RequireKnowledgeLookup` và `TurnLatencyObserver`.

| # | STT nghe được | Bot trả lời (tóm tắt) | Gọi tool? | Kết quả | Latency observer (s) | Latency WebRTC (s) |
| --- | --- | --- | --- | --- | ---: | ---: |
| 1 | “Nhóm làm chung lab có được 3 bạn không ạ?” | Mỗi nhóm có thể có 2 hoặc 3 bạn. | Có (`0.45`) | Đúng | 4.687 | 7.761 |
| 2 | “Em làm một mình thì tên rẻ vô có cần mở ss vở không?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `repo`/`MSSV` | 4.234 | 6.059 |
| 3 | “Quách có thể gia hạn tối đa mấy tiếng vậy” | Gia hạn tối đa 48 giờ (lặp tên “Quách”). | Có (`0.36`) | Đúng ý (STT sai “Coach”) | 3.563 | 5.598 |
| 4 | “Trường nhóm nộp trên LMS rồi thì từng bạn có phải nộp nước không?” | Mỗi bạn cần tự nộp liên kết repo trên LMS; nhóm nộp rồi các thành viên vẫn cần nộp. | Có (`0.357`) | **Đúng** (đã hết bịa) | 3.969 | 6.427 |
| 5 | “Dùng tỷ tổng 3.12 cài được không?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `Python` | 3.828 | 5.742 |
| 6 | “Em điền kia ổng tệ nhoải vào file nào vậy?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `OpenAI` | 3.234 | 5.576 |
| 7 | “Bật bót rồi vào lỏ cản hợp sạc cổng nào để bấm con nét.” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `localhost`/`Connect` | 3.406 | 5.211 |
| 8 | “F.A.C.R. viết ít nhất mấy mục vậy?” | Cần viết ít nhất 15 mục trong phần FAQ. | Có (`0.21`) | Đúng | 3.625 | 5.544 |
| 9 | “Bù hệ vàng cần bao nhiêu câu hệ hợp bằng đùn?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `eval`/`expect`/`null` | 3.766 | 5.762 |
| 10 | “Một phần trăm đạt của bài đo rẻ trì hệ vạn là bao nhiêu?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `retrieval` | 4.687 | 6.815 |
| 11 | “Mỗi lượt đổi cấu hình tủ nỉnh phải đọc lại mấy câu.” | Mỗi lượt đổi cấu hình cần đọc lại ít nhất 5 câu. | Có (`0.219`) | Đúng | 3.844 | 5.656 |
| 12 | “Độ trễ đến lúc bót phát tiếng đầu tiên tính từ lúc em ngừng nói à.” | Độ trễ tính từ lúc ngừng nói đến khi bot phát tiếng đầu tiên. | Có (`0.421`) | Đúng | 4.328 | 6.167 |
| 13 | “Có thể xem lại s tờ tờ trong file transcript nào.” | Xem lại trong `logs/transcript-*.jsonl`. | Có (`0.332`) | Đúng | 4.359 | 6.606 |
| 14 | “Clip demo có phải quay cảnh trên lời và kéo dài mấy phút.” | Clip demo dài khoảng 1–2 phút. | Có (`0.449`) | Đúng một phần (thiếu ý chen lời) | 4.000 | 6.030 |
| 15 | “Cho mọi người xem video giờ dạy bằng link thì chỉnh quyền thế nào.” | Chỉnh quyền Drive thành “bất kỳ ai có liên kết đều xem được”. | Có (`0.336`) | Đúng | 3.797 | 5.771 |
| 16 | “Dùng ai hỗ trợ viết tài liệu thì ghi khai báo ở file nào.” | Ghi khai báo trong `report/README.md`. | Có (`0.236`) | Đúng | 3.516 | 5.732 |
| 17 | “Ngoài T-TEN và DZUFF còn lệnh nào để kiểm tra trước lúc nộp?” | Chạy `ruff check`, `pytest -q` và `voice-agent submission-check`. | Có (`0.252`) | Đúng | 4.750 | 6.475 |
| 18 | “Lỡ có mịt áp ở IK thì thu hồi ở đâu?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối do STT sai `commit API key` | 3.672 | 5.910 |
| 19 | “Tháng này có học đồng cho sinh viên năm nhất không?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối đúng | 4.750 | 6.592 |
| 20 | “Lịch học của lớp L3A vào thứ 2 tuần sau.” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối đúng | 3.563 | 5.267 |
| 21 | “Em đặt phòng họp nhóm ở thư viện bằng cách nào?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối đúng | 3.532 | 5.465 |
| 22 | “Điện thoại nào chụp ảnh ban đêm đẹp nhất?” | Từ chối chưa có thông tin trong tài liệu. | Có (`None`) | Từ chối đúng | 3.954 | 5.811 |

### So sánh trước và sau (Grounding + Bài nâng cao C)

| Hạng mục | Trước (`a2193561`/`f0137bf7`/`4ccd1370`, `tuned-turns.jsonl`) | Sau (`9ff7feaa`, `tuned-guard-turns.jsonl`) |
| --- | --- | --- |
| Tỉ lệ lượt gọi `search_knowledge` | Không bắt buộc (câu 4 bỏ qua tool) | **22 / 22** (100% có gọi tool) |
| Câu bịa thông tin | **1 câu** (câu 4 trả lời sai quy định LMS) | **0 câu** (câu 4 trả lời đúng; 7 câu STT mất từ khóa tiếng Anh được từ chối an toàn thay vì bịa) |
| Trả lời đúng (trong phạm vi, lượt đầu) | 5 / 18 (qua micro; +2 sau hỏi lại) | **10 / 18** đúng đầy đủ (+1 câu 14 đúng ý thời lượng 1–2 phút, đo trên WAV tổng hợp) |
| Từ chối đúng (ngoài phạm vi) | 4 / 4 | **4 / 4** |
| Đo latency tự động trong JSONL (Bài C) | Chưa có bản ghi `role="latency"` trong `logs/transcript-*.jsonl`; chỉ có đo ngoài WebRTC `4.321s` (`3.444–7.169s`) | `voice-agent latency logs/transcript-9ff7feaa.jsonl`: **Turns: 22 \| Mean: 3.957s \| P90: 4.687s \| Min: 3.234s \| Max: 4.750s** (`UserStoppedSpeakingFrame` → `BotStartedSpeakingFrame`). Đo ngoài WebRTC cùng phiên: `5.999s` (`5.211–7.761s`; phần chênh ~2.04s là thời gian VAD + smart-turn + STT trước khi phát `UserStoppedSpeakingFrame`). |
