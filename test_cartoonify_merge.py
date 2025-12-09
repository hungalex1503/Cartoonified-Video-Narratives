from cartoonify_video import cartoonify_video
from merge_video import merge_video_audio

# 1. Cartoon hoá video gốc
video_in = "input_videos/demo.mp4"
cartoon_video = "output/demo_cartoon.mp4"

cartoonify_video(video_in, cartoon_video)

# 2. Ghép audio TTS vào video cartoon
tts_audio = "audio/demo_tts.wav"
final_video = "output/demo_cartoon_tts.mp4"

merge_video_audio(cartoon_video, tts_audio, final_video)
