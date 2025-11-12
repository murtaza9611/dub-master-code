import subprocess

def extract_audio(video_path, output_audio_path):
    subprocess.run(f"ffmpeg -i {video_path} -q:a 0 -map a {output_audio_path} -y", shell=True)

def convert_mp3_to_wav(input_mp3, output_wav):
    subprocess.run(f"ffmpeg -i {input_mp3} -ar 44100 -ac 2 -c:a pcm_s16le {output_wav} -y", shell=True)

def get_duration(file_path):
    result = subprocess.run([
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        file_path
    ], stdout=subprocess.PIPE)
    return float(result.stdout.decode().strip())

def adjust_speed(input_file, output_file, speed_factor, is_video=True):
    if is_video:
        cmd = f"ffmpeg -i {input_file} -filter:v 'setpts={1/speed_factor}*PTS' -an {output_file} -y"
    else:
        filters = []
        while speed_factor < 0.5:
            filters.append("atempo=0.5")
            speed_factor /= 0.5
        while speed_factor > 2.0:
            filters.append("atempo=2.0")
            speed_factor /= 2.0
        filters.append(f"atempo={round(speed_factor, 3)}")
        cmd = f"ffmpeg -i {input_file} -filter:a \"{','.join(filters)}\" -vn {output_file} -y"
    subprocess.run(cmd, shell=True)
