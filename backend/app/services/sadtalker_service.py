import subprocess
import os
import sys
from app.core.config import settings

LIP_SYNCHRONIZATION_MODEL_DIR = os.path.abspath(settings.LIP_SYNCHRONIZATION_MODEL_DIR)

# def run_sadtalker(still_image_path: str, audio_path: str, output_dir: str):
#     os.chdir(LIP_SYNCHRONIZATION_MODEL_DIR)
#     cmd = f"{sys.executable} inference.py --driven_audio ../{audio_path} --source_image ../{still_image_path} --result_dir ../{output_dir} --pose_style 0 --enhancer gfpgan"
#     subprocess.run(cmd, shell=True)
#     os.chdir("..")



def run_sadtalker(still_image_path: str, audio_path: str, output_dir: str):
    # Resolve absolute paths
    still_image_abs = os.path.abspath(still_image_path)
    audio_path_abs = os.path.abspath(audio_path)
    output_dir_abs = os.path.abspath(output_dir)

    # Get paths relative to SadTalker dir
    rel_audio = os.path.relpath(audio_path_abs, LIP_SYNCHRONIZATION_MODEL_DIR)
    rel_image = os.path.relpath(still_image_abs, LIP_SYNCHRONIZATION_MODEL_DIR)
    rel_output = os.path.relpath(output_dir_abs, LIP_SYNCHRONIZATION_MODEL_DIR)

    # Command
    cmd = f"{sys.executable} inference.py --driven_audio {rel_audio} --source_image {rel_image} --result_dir {rel_output} --pose_style 0 --enhancer gfpgan"

    # Run from within SadTalker dir
    subprocess.run(cmd, shell=True, cwd=LIP_SYNCHRONIZATION_MODEL_DIR)