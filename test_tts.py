from audio_text import tts_from_srt, convert_mp3_to_wav

srt = "subtitles/demo.srt"
tts_mp3 = "audio/demo_tts.mp3"
tts_wav = "audio/demo_tts.wav"

# Tạo giọng đọc từ phụ đề
tts_from_srt(srt, tts_mp3, lang="en")   # đổi "vi" nếu subtitle tiếng Việt

# Chuyển mp3 sang wav
convert_mp3_to_wav(tts_mp3, tts_wav)
