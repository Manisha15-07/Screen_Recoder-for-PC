import streamlit as st
import pyautogui
import numpy as np
import cv2
import subprocess
import time
import os

# Path to ffmpeg (update to your location)
ffmpeg_path = r"C:\Users\hi\ffmpeg\bin\ffmpeg.exe"

st.title("📺 Screen Recorder For PC")

# Set parameters
fps = st.number_input("Frames per second (FPS)", min_value=5, max_value=60, value=15)
duration = st.number_input("Recording duration (seconds)", min_value=1, max_value=60, value=10)
filename = st.text_input("Output filename", "screen_record.mp4")

if st.button("🎥 Start Recording"):
    st.write("⏳ Recording started...")

    screen_size = pyautogui.size()

    # FFmpeg command
    command = [
        ffmpeg_path,
        '-y',
        '-f', 'rawvideo',
        '-pix_fmt', 'bgr24',
        '-s', f"{screen_size.width}x{screen_size.height}",
        '-r', str(fps),
        '-i', '-',
        '-an',
        '-c:v', 'libx264',
        '-preset', 'ultrafast',
        '-crf', '23',
        '-pix_fmt', 'yuv420p',
        filename
    ]

    process = subprocess.Popen(command, stdin=subprocess.PIPE)

    start_time = time.time()
    while (time.time() - start_time) < duration:
        img = pyautogui.screenshot()
        frame = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        process.stdin.write(frame.tobytes())

    process.stdin.close()
    process.wait()

    st.success(f"✅ Recording saved: {os.path.abspath(filename)}")

    # Show recorded video inside Streamlit
    with open(filename, "rb") as f:
        st.video(f.read())
