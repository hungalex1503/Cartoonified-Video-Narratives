from pathlib import Path
from moviepy.editor import VideoFileClip, AudioFileClip

BASE_DIR = Path(__file__).resolve().parent

def merge_video_audio(video_in: str, audio_in: str, video_out: str):
    video_path = BASE_DIR / video_in
    audio_path = BASE_DIR / audio_in
    out_path = BASE_DIR / video_out

    out_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"[MERGE] Loading video: {video_path}")
    video_clip = VideoFileClip(str(video_path))

    print(f"[MERGE] Loading audio: {audio_path}")
    audio_clip = AudioFileClip(str(audio_path))

    # cắt hoặc lặp audio cho khớp độ dài video nếu cần
    if audio_clip.duration > video_clip.duration:
        audio_clip = audio_clip.subclip(0, video_clip.duration)
    else:
        # nếu audio ngắn hơn, có thể cho lặp (tùy ý)
        pass

    final_clip = video_clip.set_audio(audio_clip)

    print(f"[MERGE] Writing final video to: {out_path}")
    final_clip.write_videofile(
        str(out_path),
        codec="libx264",
        audio_codec="aac",
        fps=video_clip.fps,
    )

    video_clip.close()
    audio_clip.close()
    print("[MERGE] Done!")
