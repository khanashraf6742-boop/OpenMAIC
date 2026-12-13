#!/usr/bin/env python3
"""Assemble the rebuilt whiteboard explainer. Usage: python3 assemble.py [--slides 1-10]"""
import argparse, json, math, os, re, subprocess
import imageio_ffmpeg
ROOT = os.path.dirname(os.path.abspath(__file__))
FRAMES = os.path.join(ROOT, 'frames')
TMP = os.path.join(ROOT, 'tmp')
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

import glob

def slides():
    out = []
    for path in sorted(glob.glob(os.path.join(ROOT, 'script_*.json'))):
        out += json.load(open(path))
    return out

def parse_range(spec, n):
    if not spec: return list(range(1, n + 1))
    lo, hi = spec.split('-'); return list(range(int(lo), min(int(hi), n) + 1))

def probe_duration(path):
    r = subprocess.run([FFMPEG, '-hide_banner', '-i', path], capture_output=True, text=True)
    m = re.search(r'Duration: (\d+):(\d+):([0-9.]+)', r.stderr)
    return int(m.group(1))*3600 + int(m.group(2))*60 + float(m.group(3))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--slides', default=None); ap.add_argument('--skip-concat', action='store_true'); args = ap.parse_args()
    partial = bool(args.slides)
    data = slides(); want = parse_range(args.slides, len(data)); os.makedirs(TMP, exist_ok=True)
    plan = json.load(open(os.path.join(ROOT, 'audio_plan.json')))
    bykey = {}
    for e in plan: bykey.setdefault(e['key'], []).append(e)
    segs = []
    for i in want:
        s = data[i-1]; key = s['key']; frame = os.path.join(FRAMES, key + '.jpg')
        clips = bykey.get(key); assert clips, key
        aconf = os.path.join(TMP, f'{i:03d}_audio.txt');
        with open(aconf, 'w') as f:
            for c in clips: f.write(f"file '{os.path.join(ROOT, c['file'])}'\n")
        amol = os.path.join(TMP, f'{i:03d}_audio.mp3')
        subprocess.check_call([FFMPEG, '-y', '-f', 'concat', '-safe', '0', '-i', aconf, '-c', 'copy', amol], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        dur = probe_duration(amol) + 1.2
        seg = os.path.join(TMP, f'seg_{i:03d}_{key}.mp4')
        vf = "scale=1920:1080:out_range=tv,zoompan=z='1+0.030*min(on/20,1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=1920x1080:fps=24,fade=t=in:st=0:d=0.5:color=white,fade=t=out:st=%.3f:d=0.6:color=white" % (math.ceil(dur*24), dur-0.6)
        subprocess.check_call([FFMPEG, '-y', '-loop', '1', '-i', frame, '-i', amol, '-filter_complex', f'[0:v]{vf}[v];[1:a]adelay=400:all=1[a]', '-map', '[v]', '-map', '[a]', '-t', f'{dur:.3f}', '-c:v', 'libx264', '-preset', 'medium', '-crf', '26', '-pix_fmt', 'yuv420p', '-r', '24', '-g', '100000', '-x264-params', 'scenecut=0', '-c:a', 'aac', '-b:a', '64k', '-ar', '44100', '-ac', '1', '-movflags', '+faststart', seg], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        segs.append(seg); print('segment', i, key, '%.1fs' % dur)
    if args.skip_concat: return
    cfg = os.path.join(TMP, 'all_concat.txt')
    with open(cfg, 'w') as f:
        for seg in segs: f.write(f"file '{seg}'\n")
    out = os.path.join(ROOT, 'CCS_Pension_Rules_2021_Explainer.mp4') if not partial else os.path.join(ROOT, 'preview_partial_UNVERIFIED.mp4')
    subprocess.check_call([FFMPEG, '-y', '-f', 'concat', '-safe', '0', '-i', cfg, '-c', 'copy', '-movflags', '+faststart', out], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print('draft:', out)

if __name__ == '__main__': main()
