#!/usr/bin/env python3
"""Uji HTTP dan decode HLS di server lokal. Jalankan dengan Python 3 + FFmpeg."""
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
from urllib.request import urlopen
from urllib.parse import urljoin
import subprocess, json

ROOT = Path(__file__).resolve().parent
BASE = "http://127.0.0.1:8000/"
PLAYLISTS = ["output/output.m3u8", "hls_360p/playlist.m3u8",
             "hls_480p/playlist.m3u8", "hls_720p/playlist.m3u8", "master.m3u8"]

def request(url):
    with urlopen(url, timeout=15) as response:
        assert response.status == 200
        return response.read()

def check():
    result = []
    for path in PLAYLISTS:
        url = urljoin(BASE, path)
        playlist = request(url).decode()
        assert playlist.startswith("#EXTM3U")
        links = [line for line in playlist.splitlines() if line and not line.startswith("#")]
        for link in links:
            assert request(urljoin(url, link)), f"File kosong: {link}"
        probe = subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,width,height",
                                "-select_streams","v:0","-of","json",url],
                               check=True,capture_output=True,text=True)
        video = json.loads(probe.stdout)["streams"][0]
        decode = subprocess.run(["ffmpeg","-v","error","-xerror","-i",url,"-map","0:v:0","-map","0:a:0","-f","null","-"],
                                capture_output=True,text=True)
        if decode.returncode:
            raise RuntimeError(decode.stderr)
        res = f"{video['width']}x{video['height']}"
        result.append({"playlist":path,"http":200,"jumlah_uri":len(links),"resolusi_decode":res,"decode":"OK"})
        print(f"PASS {path} | HTTP 200 | {len(links)} URI | {res} | decode OK",flush=True)
    (ROOT/"evidence"/"hasil_uji.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")

if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1",8000),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
    thread=Thread(target=server.serve_forever,daemon=True)
    thread.start()
    try:
        print("Server HTTP aktif pada http://127.0.0.1:8000/",flush=True)
        check()
    finally:
        server.shutdown()
        server.server_close()
