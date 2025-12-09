from pathlib import Path
from audio_text import (
    extract_audio,
    transcribe_to_srt,
    tts_from_srt,
    convert_mp3_to_wav,
)
from cartoonify_video import cartoonify_video
from merge_video import merge_video_audio
import subprocess

BASE_DIR = Path(__file__).resolve().parent

# ======= ĐỔI TÊN VIDEO Ở ĐÂY =======
VIDEO_NAME = "myvideo"   # <-- chỉ tên, KHÔNG có .mp4
# ===================================

# Đường dẫn vào/ra
video_in = f"input_videos/{VIDEO_NAME}.mp4"

audio_raw = f"audio/{VIDEO_NAME}.wav"
srt_file = f"subtitles/{VIDEO_NAME}.srt"

tts_mp3 = f"audio/{VIDEO_NAME}_tts.mp3"
tts_wav = f"audio/{VIDEO_NAME}_tts.wav"

cartoon_video = f"output/{VIDEO_NAME}_cartoon.mp4"
cartoon_tts_video = f"output/{VIDEO_NAME}_cartoon_tts.mp4"
final_subbed = f"output/{VIDEO_NAME}_cartoon_tts_subbed.mp4"


def main():
    # 1) Extract audio từ video mới
    print("[1] Extracting audio...")
    extract_audio(video_in, audio_raw)

    # 2) Whisper -> subtitle .srt (tiếng Anh, vì video TED talk)
    print("[2] Transcribing with Whisper...")
    transcribe_to_srt(audio_raw, srt_file, model_name="small.en")

    # 3) TTS từ subtitle
    print("[3] Generating TTS from subtitles...")
    tts_from_srt(srt_file, tts_mp3, lang="en")   # đổi "vi" nếu là video tiếng Việt
    convert_mp3_to_wav(tts_mp3, tts_wav)

    # 4) Cartoon hóa video
    print("[4] Cartoonifying video...")
    cartoonify_video(video_in, cartoon_video)

    # 5) Ghép video cartoon + audio TTS
    print("[5] Merging cartoon video with TTS audio...")
    merge_video_audio(cartoon_video, tts_wav, cartoon_tts_video)

    # 6) Đốt phụ đề (srt) lên video cartoon + TTS
    print("[6] Burning subtitles into final video...")
    ##srt_abs = (BASE_DIR / srt_file).as_posix()
    in_abs = BASE_DIR / cartoon_tts_video
    out_abs = BASE_DIR / final_subbed
    # dùng đường dẫn tương đối để tránh lỗi parsing trên Windows
    srt_filter = f"subtitles=subtitles/{VIDEO_NAME}.srt"
    cmd = [
        "ffmpeg",
        "-i", str(in_abs),
        "-vf", srt_filter,
        "-c:a", "copy",
        str(out_abs),
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)

    print("\n✅ DONE!")
    print("Cartoon + TTS video:", cartoon_tts_video)
    print("Cartoon + TTS + burned subtitles:", final_subbed)


if __name__ == "__main__":
    main()
