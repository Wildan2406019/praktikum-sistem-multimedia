#!/usr/bin/env python3
"""Uji HTTP HLS lokal dan simulasi buffer/ABR berbasis transfer segmen nyata."""
import argparse
import csv
import json
import re
import statistics
import time
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.request import urlopen
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent
HLS = ROOT.parent / "Pertemuan 11"
CHUNK = 16384
PROFILES = {"normal": (8_000_000, .02), "terbatas": (1_200_000, .12)}

def handler(rate, delay):
    class Handler(SimpleHTTPRequestHandler):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(HLS), **kwargs)
        def do_GET(self):
            time.sleep(delay)
            super().do_GET()
        def copyfile(self, source, output):
            if not self.path.endswith(".ts"):
                return super().copyfile(source, output)
            while chunk := source.read(CHUNK):
                time.sleep(len(chunk) * 8 / rate)
                output.write(chunk)
                output.flush()
        def log_message(self, *_):
            pass
    return Handler

def fetch(url):
    start = time.monotonic()
    with urlopen(url, timeout=60) as response:
        first = time.monotonic()
        chunks, stamps = [], []
        while data := response.read(CHUNK):
            chunks.append(data)
            stamps.append(time.monotonic())
    intervals = [b-a for a,b in zip(stamps, stamps[1:])]
    return b"".join(chunks), first-start, time.monotonic()-start, intervals

def variants(base):
    text = fetch(urljoin(base, "master.m3u8"))[0].decode()
    pairs = re.findall(r"#EXT-X-STREAM-INF:BANDWIDTH=(\d+),RESOLUTION=\d+x(\d+)\n([^\n]+)", text)
    result = []
    for bitrate, height, path in pairs:
        url = urljoin(base, path)
        body = fetch(url)[0].decode()
        segments = [(float(d), urljoin(url,p)) for d,p in re.findall(r"#EXTINF:([\d.]+),[^\n]*\n([^\n]+)", body)]
        result.append((int(bitrate), int(height), segments))
    assert result and len({len(v[2]) for v in result}) == 1
    return sorted(result)

def experiment(name):
    rate, delay = PROFILES[name]
    server = ThreadingHTTPServer(("127.0.0.1", 0), handler(rate, delay))
    Thread(target=server.serve_forever, daemon=True).start()
    try:
        base = f"http://127.0.0.1:{server.server_port}/"
        v = variants(base)
        index = min(1, len(v)-1)
        buff = 0.0
        rows = []
        all_intervals = []
        for i in range(len(v[0][2])):
            _, height, segs = v[index]
            duration, url = segs[i]
            data, latency, elapsed, intervals = fetch(url)
            throughput = len(data)*8/elapsed
            stall = 0 if i == 0 else max(0, elapsed-buff)
            buff = max(0, buff-elapsed) + duration
            all_intervals.extend(intervals)
            row = {"kondisi": name, "segmen": i+1, "resolusi": height,
                   "durasi_s": duration, "byte": len(data), "latency_ms": round(latency*1000,3),
                   "unduh_s": round(elapsed,4), "throughput_kbps": round(throughput/1000,2),
                   "bitrate_media_kbps": round(len(data)*8/duration/1000,2),
                   "buffer_s": round(buff,4), "rebuffer_s": round(stall,4)}
            rows.append(row)
            print(row, flush=True)
            # Margin 20% terhadap throughput terukur; pakai varian terendah jika tidak ada yang muat.
            allowed = [j for j, item in enumerate(v) if item[0] <= throughput*.8]
            index = max(allowed, default=0)
        jitter = [abs(b-a)*1000 for a,b in zip(all_intervals,all_intervals[1:])]
        total_bytes = sum(r["byte"] for r in rows)
        summary = {"kondisi":name, "bandwidth_limit_kbps":rate/1000,
            "latency_ms":round(statistics.mean(r["latency_ms"] for r in rows),2),
            "bitrate_media_kbps":round(total_bytes*8/sum(r["durasi_s"] for r in rows)/1000,2),
            "throughput_kbps":round(total_bytes*8/sum(r["unduh_s"] for r in rows)/1000,2),
            "jitter_chunk_ms":round(statistics.mean(jitter),3) if jitter else None,
            "startup_s":rows[0]["unduh_s"], "rebuffer_s":round(sum(r["rebuffer_s"] for r in rows),3),
            "urutan_resolusi":" > ".join(str(r["resolusi"])+"p" for r in rows)}
        return rows,summary
    finally:
        server.shutdown()
        server.server_close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--kondisi", choices=["normal","terbatas","semua"], default="semua")
    parser.add_argument("--server", choices=list(PROFILES), help="Server throttling untuk pengujian VLC")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    if args.server:
        rate, delay = PROFILES[args.server]
        server = ThreadingHTTPServer(("127.0.0.1", args.port), handler(rate, delay))
        print(f"VLC: http://127.0.0.1:{args.port}/master.m3u8 | {args.server}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            server.server_close()
        return
    if not (HLS/"hls_360p"/"playlist.m3u8").exists():
        raise SystemExit("Buat HLS terlebih dahulu: python ../Pertemuan 11/generate_hls.py")
    rows, summaries = [], []
    for name in PROFILES if args.kondisi == "semua" else [args.kondisi]:
        r,s = experiment(name)
        rows.extend(r); summaries.append(s)
    out = ROOT/"hasil"
    out.mkdir(exist_ok=True)
    for filename, data in [("segmen.csv",rows),("qos.csv",summaries)]:
        with (out/filename).open("w",newline="",encoding="utf-8") as f:
            writer = csv.DictWriter(f,fieldnames=list(data[0]))
            writer.writeheader(); writer.writerows(data)
    print(json.dumps(summaries,indent=2),flush=True)

if __name__ == "__main__":
    main()
