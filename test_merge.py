from merge_video import merge_video_audio

video_in = "input_videos/demo.mp4"       # video gốc (sau này thay bằng video cartoon)
audio_in = "audio/demo_tts.wav"          # giọng đọc TTS bạn vừa tạo
video_out = "output/demo_tts_video.mp4"  # video đầu ra

merge_video_audio(video_in, audio_in, video_out)
