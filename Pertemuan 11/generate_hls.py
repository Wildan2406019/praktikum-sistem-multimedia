#!/usr/bin/env python3
"""Pertemuan 11: segmentasi HLS dan master playlist tiga kualitas."""
from pathlib import Path
import subprocess
import urllib.request

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "input.mp4"
URL = "https://lorem.space/sample-video/sample-30s-720p.mp4"

def run(args):
    print("+ ffmpeg " + " ".join(args), flush=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-y", *args], cwd=ROOT, check=True)

def main():
    if not SOURCE.is_file():
        urllib.request.urlretrieve(URL, SOURCE)
    for name in ["output", "hls_360p", "hls_480p", "hls_720p"]:
        folder = ROOT / name
        folder.mkdir(exist_ok=True)
        # Buang hasil lama agar daftar segmen selalu sesuai playlist baru.
        for pattern in ["*.ts", "*.m3u8"]:
            for path in folder.glob(pattern):
                path.unlink()
    run(["-i","input.mp4","-codec","copy","-start_number","0","-hls_time","6","-hls_list_size","0","-f","hls","output/output.m3u8"])
    for height, video, audio in [(360,800,96),(480,1400,128),(720,2500,128)]:
        folder = f"hls_{height}p"
        run(["-i","input.mp4","-vf",f"scale=-2:{height}","-c:v","libx264","-b:v",f"{video}k",
             "-threads","2","-c:a","aac","-b:a",f"{audio}k","-g","180","-keyint_min","180",
             "-sc_threshold","0","-force_key_frames","expr:gte(t,n_forced*6)","-hls_time","6","-hls_list_size","0",
             "-hls_segment_filename",f"{folder}/seg_%03d.ts","-f","hls",f"{folder}/playlist.m3u8"])
    (ROOT/"master.m3u8").write_text(
        "#EXTM3U\n#EXT-X-VERSION:3\n"
        "#EXT-X-STREAM-INF:BANDWIDTH=1000000,RESOLUTION=640x360\n"
        "hls_360p/playlist.m3u8\n"
        "#EXT-X-STREAM-INF:BANDWIDTH=1600000,RESOLUTION=854x480\n"
        "hls_480p/playlist.m3u8\n"
        "#EXT-X-STREAM-INF:BANDWIDTH=2800000,RESOLUTION=1280x720\n"
        "hls_720p/playlist.m3u8\n", encoding="utf-8")
    print("HLS dan master.m3u8 selesai.", flush=True)

if __name__ == "__main__":
    main()
