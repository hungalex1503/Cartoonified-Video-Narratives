# Cartoonified Video Narratives

Biến một video có lời thoại tiếng Anh thành video phong cách hoạt hình có giọng đọc và phụ đề. OpenCV làm mịn màu và vẽ đường viền trên từng khung hình. Whisper nhận dạng lời nói, còn gTTS đọc lại phần lời để thay thế âm thanh gốc. Giao diện Flask cho phép xem video gốc và bản đã xử lý cạnh nhau.

**Mẫu có sẵn trong repo** · [Video đầu vào (~21 giây)](input_videos/demo.mp4) · [Phụ đề Whisper](subtitles/demo.srt) · [Nghe giọng đọc gTTS](audio/demo_tts.mp3)

## Chạy trên máy

Dùng Python 3.10 hoặc 3.11 và cài [FFmpeg](https://ffmpeg.org/download.html) có bộ lọc `subtitles` (libass). Đảm bảo gọi được `ffmpeg` và `ffprobe` từ terminal.

```bash
git clone https://github.com/hungalex1503/Cartoonified-Video-Narratives.git
cd Cartoonified-Video-Narratives
python -m venv venv
```

Kích hoạt môi trường bằng `source venv/bin/activate` trên macOS/Linux hoặc `.\venv\Scripts\Activate.ps1` trong Windows PowerShell. Dự án dùng API `moviepy.editor` của MoviePy 1.x.

```bash
python -m pip install "moviepy==1.0.3" "numpy<2" "opencv-python<4.12" Flask openai-whisper gTTS pydub
python app.py
```

Mở [giao diện trên máy](http://127.0.0.1:5000) rồi chọn `input_videos/demo.mp4` hoặc một video MP4 có lời thoại tiếng Anh. Ứng dụng bắt đầu xử lý ngay khi chọn tệp. Khi hoàn tất, bản có phụ đề xuất hiện trong trình phát thứ hai và được lưu tại `output/demo_cartoon_tts_subbed.mp4` nếu dùng clip mẫu.

Lần chạy đầu cần mạng để tải mô hình Whisper `small.en`. Mỗi lần tạo giọng đọc, gTTS gửi văn bản lời thoại đến dịch vụ chuyển văn bản thành giọng nói của Google.

### Thử riêng hiệu ứng hoạt hình

Sau khi cài các thư viện, mở terminal tại thư mục gốc, kích hoạt môi trường và chạy lệnh dưới đây. Script dùng giọng đọc có sẵn trong repo nên có thể chạy ngoại tuyến.

```bash
python test_cartoonify_merge.py
```

Mở `output/demo_cartoon.mp4` để xem riêng hiệu ứng hình ảnh, hoặc `output/demo_cartoon_tts.mp4` để xem bản có giọng đọc. Bước chèn phụ đề thuộc quy trình đầy đủ ở trên.

## Video được xử lý như thế nào?

| Bước | Mã nguồn | Kết quả với `demo.mp4` |
| --- | --- | --- |
| 1. Tách âm thanh bằng MoviePy | [audio_text.py](audio_text.py) | `audio/demo.wav` |
| 2. Nhận dạng lời nói bằng Whisper và ghi mốc thời gian cho từng đoạn | [audio_text.py](audio_text.py) | `subtitles/demo.srt` |
| 3. Ghép lời thoại thành một đoạn văn, đọc bằng gTTS và chuyển MP3 sang WAV bằng pydub | [audio_text.py](audio_text.py) | `audio/demo_tts.mp3`, `audio/demo_tts.wav` |
| 4. Làm mịn màu bằng bộ lọc song phương, tách nét bằng ngưỡng thích nghi rồi kết hợp màu và nét | [cartoonify_video.py](cartoonify_video.py) | `output/demo_cartoon.mp4` |
| 5. Ghép hình hoạt hình và giọng đọc bằng MoviePy (H.264/AAC) | [merge_video.py](merge_video.py) | `output/demo_cartoon_tts.mp4` |
| 6. Chèn phụ đề trực tiếp lên hình bằng FFmpeg | [pipeline_api.py](pipeline_api.py) | `output/demo_cartoon_tts_subbed.mp4` |

Phụ đề dùng mốc thời gian của **lời nói gốc**. gTTS đọc liên tục nên nhịp giọng mới có thể lệch với chữ trên màn hình. Ví dụ, clip mẫu dài khoảng 21 giây, còn bản đọc đi kèm dài khoảng 12,6 giây. Phần hình tiếp tục phát sau khi giọng đọc kết thúc.

## Chạy toàn bộ quy trình từ terminal

Đặt video trong `input_videos/` rồi truyền tên tệp cho hàm mà giao diện web sử dụng.

```bash
python -c "from pipeline_api import run_pipeline_for_video; print(run_pipeline_for_video('demo.mp4'))"
```

Hàm trả về đường dẫn MP4 cuối cùng. Nếu chạy lại cùng một video, hãy di chuyển bản `*_cartoon_tts_subbed.mp4` cũ trước khi chạy để FFmpeg không dừng chờ xác nhận ghi đè.
