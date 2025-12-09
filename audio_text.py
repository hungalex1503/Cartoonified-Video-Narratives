from moviepy.editor import VideoFileClip
from pathlib import Path
import whisper
from gtts import gTTS
from pydub import AudioSegment


BASE_DIR = Path(__file__).resolve().parent


# 1. Extract audio from video
def extract_audio(video_path: str, audio_out: str):
    audio_out_path = BASE_DIR / audio_out
    audio_out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[AUDIO] Reading video from: {video_path}")
    clip = VideoFileClip(str(BASE_DIR / video_path))
    clip.audio.write_audiofile(str(audio_out_path))
    clip.close()
    print(f"[AUDIO] Saved audio to: {audio_out_path}")


# 2. Whisper → SRT subtitle
def transcribe_to_srt(audio_path: str, srt_out: str, model_name: str = "small"):
    audio_path = BASE_DIR / audio_path
    srt_out_path = BASE_DIR / srt_out
    srt_out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[WHISPER] Loading model: {model_name} ...")
    model = whisper.load_model(model_name)
    print("[WHISPER] Model loaded! Start transcribing...")

    result = model.transcribe(str(audio_path), language="en")
  # nếu video tiếng Anh

    def format_timestamp(seconds: float):
        millis = int((seconds - int(seconds)) * 1000)
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"

    lines = []
    for i, seg in enumerate(result["segments"], start=1):
        start = format_timestamp(seg["start"])
        end = format_timestamp(seg["end"])
        text = seg["text"].strip()
        lines.append(f"{i}\n{start} --> {end}\n{text}\n")

    srt_out_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[SRT] Saved subtitle to: {srt_out_path}")
    
def tts_from_srt(srt_path: str, tts_out: str, lang: str = "en"):
    """
    Đọc file .srt, ghép text lại rồi tạo giọng đọc bằng gTTS.
    """
    srt_file = BASE_DIR / srt_path
    tts_out_path = BASE_DIR / tts_out
    tts_out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[TTS] Reading subtitles from: {srt_file}")
    lines = srt_file.read_text(encoding="utf-8").splitlines()

    texts = []
    for line in lines:
        # bỏ số thứ tự và dòng thời gian
        if line.strip() and not line.strip().isdigit() and "-->" not in line:
            texts.append(line.strip())

    full_text = " ".join(texts)
    print(f"[TTS] Text length: {len(full_text)} characters")

    # gTTS xuất ra mp3
    tts = gTTS(full_text, lang=lang)
    tts.save(str(tts_out_path))
    print(f"[TTS] Saved TTS audio (mp3) to: {tts_out_path}")


def convert_mp3_to_wav(mp3_path: str, wav_out: str):
    """
    Chuyển file mp3 từ gTTS sang wav để dễ xử lý/ghép với video.
    """
    mp3_file = BASE_DIR / mp3_path
    wav_out_path = BASE_DIR / wav_out
    wav_out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[CONVERT] Converting {mp3_file} -> {wav_out_path}")
    audio = AudioSegment.from_mp3(mp3_file)
    audio.export(str(wav_out_path), format="wav")
    print(f"[CONVERT] Saved WAV to: {wav_out_path}")
