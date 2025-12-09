from pathlib import Path
import subprocess

from audio_text import (
    extract_audio,
    transcribe_to_srt,
    tts_from_srt,
    convert_mp3_to_wav,
)
from cartoonify_video import cartoonify_video
from merge_video import merge_video_audio

BASE_DIR = Path(__file__).resolve().parent


def run_pipeline_for_video(filename: str) -> str:
    """
    filename: tên file có đuôi, ví dụ 'myvideo.mp4'
    return: đường dẫn tương đối đến video output cuối cùng (ví dụ 'output/myvideo_cartoon_tts_subbed.mp4')
    """
    stem = Path(filename).stem  # myvideo

    # Đầu vào / đầu ra
    video_in = f"input_videos/{filename}"
    audio_raw = f"audio/{stem}.wav"
    srt_file = f"subtitles/{stem}.srt"
    tts_mp3 = f"audio/{stem}_tts.mp3"
    tts_wav = f"audio/{stem}_tts.wav"
    cartoon_video = f"output/{stem}_cartoon.mp4"
    cartoon_tts_video = f"output/{stem}_cartoon_tts.mp4"
    final_subbed = f"output/{stem}_cartoon_tts_subbed.mp4"

    # 1) Extract audio
    print("[1] Extracting audio...")
    extract_audio(video_in, audio_raw)

    # 2) Whisper STT -> SRT (giả sử video tiếng Anh; đổi 'small.en' / 'vi' nếu dùng tiếng Việt)
    print("[2] Transcribing with Whisper...")
    transcribe_to_srt(audio_raw, srt_file, model_name="small.en")

    # 3) Subtitles -> TTS
    print("[3] Generating TTS...")
    tts_from_srt(srt_file, tts_mp3, lang="en")
    convert_mp3_to_wav(tts_mp3, tts_wav)

    # 4) Cartoon hóa video
    print("[4] Cartoonifying video...")
    cartoonify_video(video_in, cartoon_video)

    # 5) Merge cartoon + TTS
    print("[5] Merging cartoon video with TTS audio...")
    merge_video_audio(cartoon_video, tts_wav, cartoon_tts_video)

    # 6) Burn subtitles bằng FFmpeg (dùng đường dẫn tương đối để tránh lỗi Windows)
    print("[6] Burning subtitles...")
    in_abs = BASE_DIR / cartoon_tts_video
    out_abs = BASE_DIR / final_subbed
    srt_filter = f"subtitles=subtitles/{stem}.srt"

    cmd = [
        "ffmpeg",
        "-i", str(in_abs),
        "-vf", srt_filter,
        "-c:a", "copy",
        str(out_abs),
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)

    print("[DONE] Final video:", final_subbed)
    return final_subbed
