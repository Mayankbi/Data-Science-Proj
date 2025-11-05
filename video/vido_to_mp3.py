import os
import subprocess

# converts the videos into mp3
files = os.listdir("video")
for file in files:
    parts = file.split(" ")
    if "#" in parts[0]:
        tutorial_number = parts[0].split("#")[1]
    else:
        tutorial_number = "unknown"  # or just skip this file
    
    file_name = parts[0]
    print(tutorial_number, file_name)
    
    subprocess.run([
        "ffmpeg",
        "-i", f"video/{file}",
        f"audio/{tutorial_number}_{file_name}.mp3"
    ])


