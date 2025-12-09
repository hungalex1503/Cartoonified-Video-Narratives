# segment_video.py

from pathlib import Path
import cv2
from scenedetect import VideoManager, SceneManager
from scenedetect.detectors import ContentDetector


def detect_scenes(video_path: str, threshold: float = 27.0):
    """
    Detect scenes using PySceneDetect and return scene list.
    """
    video_manager = VideoManager([video_path])
    scene_manager = SceneManager()
    scene_manager.add_detector(ContentDetector(threshold=threshold))

    video_manager.start()
    scene_manager.detect_scenes(frame_source=video_manager)

    scenes = scene_manager.get_scene_list()
    video_manager.release()

    return scenes


def save_scene_frames(video_path: str, output_dir: Path, threshold: float = 27.0):
    """
    Save one representative frame from each detected scene.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    scenes = detect_scenes(video_path, threshold)

    cap = cv2.VideoCapture(video_path)

    for idx, (start, end) in enumerate(scenes):
        # lấy frame giữa mỗi scene
        middle_frame = (start.get_frames() + end.get_frames()) // 2

        cap.set(cv2.CAP_PROP_POS_FRAMES, middle_frame)
        ret, frame = cap.read()

        if ret:
            out_path = output_dir / f"scene_{idx:04d}.jpg"
            cv2.imwrite(str(out_path), frame)
            print(f"[OK] Saved {out_path}")

    cap.release()
    print(f"Done! Total scenes: {len(scenes)}")
