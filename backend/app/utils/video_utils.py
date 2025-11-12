import subprocess

def extract_still_image(video_path, output_image_path):
    subprocess.run([
        "ffmpeg", "-ss", "00:00:00.100", "-i", video_path,
        "-frames:v", "1", "-q:v", "3", output_image_path, "-y"
    ])
