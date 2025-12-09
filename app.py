from pathlib import Path

from flask import Flask, request, jsonify, send_file
from werkzeug.utils import secure_filename

from pipeline_api import run_pipeline_for_video  # sử dụng hàm pipeline bạn đã tạo

BASE_DIR = Path(__file__).resolve().parent
INPUT_DIR = BASE_DIR / "input_videos"
OUTPUT_DIR = BASE_DIR / "output"

# static_folder="." để serve luôn output/, index.html, v.v.
app = Flask(__name__, static_folder=".", static_url_path="")


@app.route("/")
def index():
    """Trả về trang web chính."""
    return send_file(BASE_DIR / "index.html")


@app.route("/upload", methods=["POST"])
def upload():
    """Nhận video từ trang web, chạy pipeline, trả về link video output."""
    if "video" not in request.files:
        return jsonify({"error": "No file part 'video' in request"}), 400

    file = request.files["video"]
    if not file.filename:
        return jsonify({"error": "No file selected"}), 400

    # Đảm bảo thư mục tồn tại
    INPUT_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    # Lưu file input
    filename = secure_filename(file.filename)
    save_path = INPUT_DIR / filename
    file.save(save_path)
    print("[UPLOAD] Saved file to:", save_path)

    try:
        # Chạy toàn bộ pipeline cho file này
        # Hàm run_pipeline_for_video phải return path tương đối, ví dụ:
        # 'output/myvideo1_cartoon_tts_subbed.mp4'
        rel_output_path = run_pipeline_for_video(filename)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("[ERROR] Pipeline failed:", e)
        return jsonify({"error": str(e)}), 500

    # Chuyển sang dạng URL (bắt đầu bằng /, dùng / thay vì \)
    video_url = "/" + rel_output_path.replace("\\", "/")
    print("[DONE] Final video URL:", video_url)

    return jsonify({"video_url": video_url})


if __name__ == "__main__":
    # chạy:  python app.py
    app.run(debug=True)
