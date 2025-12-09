from audio_text import extract_audio, transcribe_to_srt

video = "output/demo_cartoon_tts.mp4"
audio = "audio/cartoon_tts.wav"
srt = "subtitles/cartoon_tts.srt"

print("[STEP 1] Extracting audio from cartoonified video...")
extract_audio(video, audio)

print("[STEP 2] Running Whisper to transcribe...")
transcribe_to_srt(audio, srt, model_name="small")

print("[DONE] Subtitle saved at:", srt)
