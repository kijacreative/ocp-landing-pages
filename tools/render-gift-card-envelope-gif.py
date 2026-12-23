#!/usr/bin/env python3
"""Animate tools/gift-card-envelope.html: the $100 card slides into the envelope and back out, on a loop.

Run: python3 tools/render-gift-card-envelope-gif.py [pink|gold] [width]
Writes emails/img/gift-card-envelope-<bg>.gif. Needs Google Chrome and ffmpeg.
The first frame is the finished picture, since some Outlook versions only show frame one.
"""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
bg = sys.argv[1] if len(sys.argv) > 1 else 'pink'
width = int(sys.argv[2]) if len(sys.argv) > 2 else 900

# (px the card is lowered, seconds the frame shows)
FRAMES = [(0, 2.6), (6, .05), (24, .05), (54, .05), (90, .05), (124, .05), (145, .05), (150, .5),
          (134, .05), (108, .05), (80, .05), (54, .05), (33, .05), (17, .05), (6, .05), (-2, .05), (-6, .06), (-5, .06), (-2, .06)]

with tempfile.TemporaryDirectory() as tmp:
    def shoot(drop):
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                        f'--user-data-dir={tmp}/profile{drop}', '--no-first-run',
                        '--force-device-scale-factor=2', '--window-size=600,400', '--virtual-time-budget=4000',
                        f'--screenshot={tmp}/d{drop}.png', f'file://{ROOT}/tools/gift-card-envelope.html?bg={bg}&drop={drop}'],
                       check=True, timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(shoot, sorted({d for d, _ in FRAMES})))
    lines = [f"file '{tmp}/d{drop}.png'\nduration 1" for drop, _ in FRAMES]
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write('\n'.join(lines) + '\n')
    out = os.path.join(ROOT, 'emails', 'img', f'gift-card-envelope-{bg}.gif')
    vf = (f'scale={width}:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=256:stats_mode=full[p];'
          '[b][p]paletteuse=dither=bayer:bayer_scale=4:diff_mode=rectangle')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-filter_complex', vf,
                    '-fps_mode', 'passthrough', '-loop', '0', out], check=True)
    # ffmpeg rounds frame times, so write the exact ones into each frame's control block.
    data = bytearray(open(out, 'rb').read())
    blocks = [m.start() for m in re.finditer(rb'\x21\xf9\x04...\x00?.\x00(?=[\x2c\x21])', bytes(data), re.S)]
    assert len(blocks) == len(FRAMES), (len(blocks), len(FRAMES))
    for at, (_, secs) in zip(blocks, FRAMES):
        data[at + 4:at + 6] = round(secs * 100).to_bytes(2, 'little')
    open(out, 'wb').write(data)
    print(out, os.path.getsize(out) // 1024, 'KB')
