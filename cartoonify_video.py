import cv2
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

def cartoonify_frame(frame):
    # 1. Giảm nhiễu bằng bilateral filter
    color = cv2.bilateralFilter(frame, d=9, sigmaColor=75, sigmaSpace=75)

    # 2. Tạo edges
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        blockSize=9,
        C=2
    )

    # 3. Kết hợp màu + edges
    edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
    cartoon = cv2.bitwise_and(color, edges_colored)
    return cartoon


def cartoonify_video(video_in: str, video_out: str):
    in_path = BASE_DIR / video_in
    out_path = BASE_DIR / video_out
    out_path.parent.mkdir(parents=True, exist_ok=True)

    cap = cv2.VideoCapture(str(in_path))
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open video {in_path}")

    fps = cap.get(cv2.CAP_PROP_FPS)
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    out = cv2.VideoWriter(str(out_path), fourcc, fps, (w, h))

    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"[CARTOON] Processing {frame_count} frames...")

    idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cartoon = cartoonify_frame(frame)
        out.write(cartoon)

        idx += 1
        if idx % 30 == 0:
            print(f"[CARTOON] Done {idx}/{frame_count} frames")

    cap.release()
    out.release()
    print(f"[CARTOON] Saved cartoon video to: {out_path}")
