# Voice Agent Architecture Record

Team cập nhật tài liệu này cùng source. Ghi quyết định kiểm chứng được (số liệu, file, lệnh),
không ghi API key. `voice-agent submission-check` fail nếu còn chữ `TODO`.

> 👀 Xem bài mẫu đã điền đầy đủ, có sơ đồ và biểu đồ: [`ARCHITECTURE.example.md`](docs/examples/ARCHITECTURE.example.md)

## 1. System overview

Mô tả luồng từ âm thanh người dùng đến âm thanh trả lời, gồm transport, VAD, STT, LLM, tool,
TTS và nơi ghi transcript. Sửa sơ đồ nếu bạn thay đổi pipeline.

```text
Mic ─► WebRTC ─► VAD ─► STT ─► LLM ◄──► search_knowledge
                                │
Loa ◄── WebRTC ◄──────── TTS ◄──┘
```

Trợ lý phục vụ học viên Track 3 hỏi về quy trình làm và nộp lab Day 26, từ cài đặt, chuẩn bị FAQ, đánh giá và tuning đến quay demo và nộp bài. WebRTC nhận âm thanh từ trình duyệt, STT nhận dạng câu nói và Silero VAD hỗ trợ xác định lượt nói. LLM tra cứu FAQ bằng `search_knowledge`, rồi TTS đọc câu trả lời qua WebRTC. Agent ghi nội dung từng lượt tại `logs/transcript-*.jsonl`, đồng thời gắn `TurnLatencyObserver` (`src/voice_agent/observer.py`) trên `PipelineWorker` để tự động đo độ trễ giữa `UserStoppedSpeakingFrame` và `BotStartedSpeakingFrame` và ghi các dòng `role="latency"` vào cùng file JSONL.

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| STT | OpenRouter `openai/whisper-large-v3-turbo` | `AGENT_LANGUAGE=vi` | Model đã nhận dạng giọng tiếng Việt trong ba phiên OpenRouter. |
| LLM | OpenRouter `openai/gpt-4.1-nano` | `LLM_TEMPERATURE=0.3`, `LLM_MAX_TOKENS=160`, `AGENT_PERSONA` theo mục 6 | Giữ model đã chạy và chọn chỉ dẫn tra cứu chặt hơn cho bộ 22 câu. |
| TTS | OpenRouter `fish-audio/s3-pro:free` | PCM mono, dùng giọng mặc định của model | API trả âm thanh thực tế và pipeline Pipecat đã phát phản hồi trong các phiên thử. |
| VAD / turn-taking | Silero VAD trong Pipecat | `VAD_STOP_SECS=0.2`, `VAD_CONFIDENCE=0.7`, `ALLOW_INTERRUPTIONS=true` | Giữ mức 0.2 giây vì lần thử 0.6 giây chưa cho thấy cải thiện ở các câu thoại chấm được. |
| Knowledge base | 18 mục từ `README.md`, `CHECKPOINTS.md`, `SUBMISSION.md`, `RULES.md` và `RUBRIC.md` | `KB_TOP_K`, `KB_MIN_SCORE` | Baseline lấy tối đa 3 mục với ngưỡng điểm 0.2. Tra cứu dùng trọng số IDF và chuẩn hóa tiếng Việt để hỗ trợ câu hỏi có dấu và không dấu. |
| Đo latency tự động (Bài nâng cao C) | `TurnLatencyObserver` (`pipecat.observers.base_observer.BaseObserver`) + `voice-agent latency` | Ghi `user_stopped_at`, `bot_started_at`, `latency_s` ở lượt downstream | Tự động lưu latency từng lượt (bỏ qua lời chào đầu phiên) vào `logs/transcript-*.jsonl` và tổng hợp trung bình / p90 qua `src/voice_agent/latency.py`. |

## 3. Grounding và an toàn

System prompt yêu cầu trả lời bằng tiếng Việt, dùng câu ngắn phù hợp với giọng nói và chỉ dùng kết quả tra cứu để trả lời câu hỏi kiến thức. Với OpenRouter, pipeline yêu cầu gọi `search_knowledge` trong lượt suy luận đầu tiên, sau đó cho phép LLM trả lời dựa trên kết quả. Khi `found=false` hoặc tài liệu không trả lời trực tiếp câu hỏi, bot được hướng dẫn từ chối và gợi ý chủ đề khác. Các lời chào, cảm ơn và tạm biệt thông dụng có thể được trả lời trực tiếp. Transcript lưu nội dung văn bản của lượt nói, vai trò, thời gian và mã phiên. Mã ghi transcript không lưu âm thanh hay trường chứa API key.

## 4. Thí nghiệm tuning

Đo latency = từ lúc ngừng nói đến lúc nghe tiếng đầu tiên của bot (bấm giờ hoặc đọc TTFB
trong log). Mỗi cấu hình hỏi cùng ≥ 5 câu.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline (`.env.example`) | 4.412 | 0 | 0 / 5 | Đo OpenRouter qua WebRTC trên năm mẫu WAV cho câu 1, 6, 9, 14 và 21. Bot nêu đúng thời lượng video nhưng lặp từ STT nghe sai về cảnh ngắt lời, và bịa cách đặt phòng thư viện. Lượt thử tay `899ce35c` đạt 1/5 ở câu trả lời đầu tiên. |
| 1 | Giảm `LLM_TEMPERATURE` từ 0.3 xuống 0.0. | 5.322 | 0 | 0 / 5 | Phiên `e39df17a`, dùng cùng năm mẫu WAV. Bot hỏi lại hoặc từ chối nhầm các câu trong phạm vi và hỏi thêm về hệ thống đặt phòng ở câu ngoài phạm vi. |
| 2 | Tăng `VAD_STOP_SECS` từ 0.2 lên 0.6 giây. | 5.584 | 0 | 0 / 5 | Đo tự động trên cùng năm mẫu WAV. Bot hỏi lại hoặc từ chối nhầm các câu trong phạm vi và hỏi thêm về hệ thống đặt phòng ở câu ngoài phạm vi. Lượt thử tay `4f9f794c` đạt 0/4 câu có STT đối chiếu được. |
| 3 | Siết `AGENT_PERSONA` để tra cứu câu hiện tại và từ chối câu ngoài tài liệu hoặc kết quả không trả lời trực tiếp. | 4.650 | 0 | 2 / 5 | Đo tự động với cùng năm mẫu WAV cho câu 1, 6, 9, 14 và 21. Đếm cắt lời khi client nhận âm thanh bot trước lúc gửi hết mẫu. Bot trả lời đúng câu nhóm và từ chối câu đặt phòng. Lượt thử tay `a98e17cc` có 0/1 câu có STT đạt và bốn câu nhập văn bản. Lượt thử riêng qua ô chat `c12c971c` có 5/18 câu trong phạm vi đúng và 4/4 câu ngoài phạm vi bị từ chối. |

Kết luận cấu hình chốt và trade-off: Giữ cấu hình dòng 3 đã dùng cho 22 câu qua micro. Trong phép đo tự động với năm mẫu chung, dòng 3 đạt 2/5 điểm và từ chối đúng câu đặt phòng, với độ trễ trung bình tăng 0.238 giây so với baseline ở dòng 0. Giảm temperature xuống 0.0 hoặc tăng VAD lên 0.6 giây đều tăng độ trễ, với điểm giữ ở 0/5 trong bộ đo này. Cả bốn cấu hình đều không phát âm thanh trước khi mẫu câu hỏi kết thúc. Bảng này ghi các phép đo trước khi bổ sung bước bắt buộc tra cứu trên OpenRouter.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu hỏi ngoài tài liệu | Từ chối lịch sự, gợi ý chủ đề khác | Phiên `899ce35c` trả lời sai về cách đặt phòng ở thư viện. Với cấu hình chọn cho đánh giá, bot từ chối cả 4 câu ngoài phạm vi trong phiên thoại `4ccd1370`. |
| STT nghe sai / câu mơ hồ | Hỏi lại một câu ngắn | Đã quan sát trong phiên `899ce35c`. Bot hỏi lại ở câu video khi STT nghe “chen lời” thành “chiên lời”. Ở câu eval, STT nghe sai nhiều thuật ngữ và bot từ chối ngay. |
| Người dùng ngắt lời | Dừng phát câu trả lời đang đọc và tiếp nhận lượt nói mới khi `ALLOW_INTERRUPTIONS=true`. | Log phiên `b937a360` ghi nhận VAD phát hiện lượt nói khi bot đang phát, tiếp theo là sự kiện bot dừng phát và STT trả về nội dung lượt mới. |
| Provider lỗi 401/429/timeout | `voice-agent check --online` báo key bị từ chối, hết quota hoặc lỗi kết nối tương ứng khi kiểm tra provider. | Đã gọi hàm kiểm tra key với máy chủ HTTP cục bộ mô phỏng provider. HTTP 401 báo key bị từ chối, HTTP 429 báo hết quota hoặc bị giới hạn và yêu cầu chờ quá hạn báo `ReadTimeout`. |
| Người dùng im lặng lâu | Sau lời chào, bot chờ lượt nói tiếp theo. | Sau lời chào, client WebRTC gửi im lặng trong 25 giây. Client không nhận thêm âm thanh hay sự kiện thoại từ bot. |

## 6. Reproducibility

Môi trường chạy dùng Windows 11 64 bit, AMD Ryzen 5 5600H, Chrome, Python 3.12.16 và `pipecat-ai` 1.18.0. Dùng `voice-agent eval` để lặp lại kiểm tra retrieval. Để chạy baseline OpenRouter, sao chép `.env.example` thành `.env` và điền `OPENROUTER_API_KEY` (`.env` và `.env.example` đã đồng bộ sẵn `AGENT_PERSONA` chốt: “Bạn hỗ trợ học viên Track 3 làm và nộp lab Day 26. Với mọi câu hỏi về thông tin hoặc cách làm, kể cả câu hỏi nối tiếp, hãy gọi search_knowledge cho chính câu hỏi hiện tại trước khi trả lời. Nếu câu hỏi về dịch vụ ngoài lab hoặc các kết quả không trả lời trực tiếp câu hỏi, hãy từ chối theo mẫu. Chỉ gọi tool một lần với truy vấn ngắn giữ các từ khóa chính. Đọc tên lệnh và tên file rõ ràng.”). Chạy `voice-agent run --host 127.0.0.1 --port 7860` và mở `http://localhost:7860/client/`. Phép đo tự động dùng cùng mẫu WAV tiếng Việt tạo bằng Microsoft An, phát vào WebRTC trên loopback và gọi OpenRouter qua Internet. Dùng đồng hồ monotonic của client để đo từ lúc gửi hết mẫu tiếng nói đến khung PCM phản hồi đầu tiên có RMS ít nhất 160 trên thang PCM 16 bit, và dùng `voice-agent latency logs/transcript-*.jsonl` để xem trung bình và p90 do `TurnLatencyObserver` ghi trực tiếp trong transcript. Lưu dữ liệu đo cục bộ trong `logs/web-rtc-measurement/`.
