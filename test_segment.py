from segment_video import save_scene_frames
from pathlib import Path

VIDEO = "input_videos/demo.mp4"   # đổi thành tên video thật của bạn
OUTPUT = Path("frames_raw/demo_scenes")

save_scene_frames(VIDEO, OUTPUT)
