from audio_text import extract_audio, transcribe_to_srt

video = "input_videos/demo.mp4"
audio = "audio/demo.wav"
srt = "subtitles/demo.srt"

extract_audio(video, audio)
transcribe_to_srt(audio, srt, model_name="small")
