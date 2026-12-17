#!/usr/bin/env python3
# a raymarched torus for a mide canvas: drag to turn it, the wheel to zoom, space to pause
# run it with: mide canvas -- python3 doc/torus.py
import base64, json, math, queue, sys, threading, time
import numpy as np

inbox = queue.Queue()

def listen():
    for line in sys.stdin:
        try:
            inbox.put(json.loads(line))
        except ValueError:
            pass

threading.Thread(target=listen, daemon=True).start()

def send(msg):
    sys.stdout.write(json.dumps(msg) + "\n")
    sys.stdout.flush()

def rot(yaw, pitch):
    cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
    rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]])
    return rx @ ry

def torus(p, big=1.0, small=0.42):
    q = np.stack([np.hypot(p[..., 0], p[..., 2]) - big, p[..., 1]], -1)
    return np.linalg.norm(q, axis=-1) - small

def render(w, h, yaw, pitch, dist, t):
    # square pixels: a cell is two pixels tall, so the grid is w by 2h
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float64)
    # the shorter side spans the view, so the torus fits however the pane is shaped
    k = min(w, h)
    u = ((xs + 0.5) - w / 2) / k * 2
    v = (h / 2 - (ys + 0.5)) / k * 2
    d = np.stack([u * 0.55, v * 0.55, -np.ones_like(u)], -1)
    d /= np.linalg.norm(d, axis=-1, keepdims=True)
    m = rot(yaw, pitch)
    o = np.array([0.0, 0.0, dist]) @ m
    d = d @ m
    tt = np.zeros((h, w))
    hit = np.zeros((h, w), bool)
    for _ in range(72):
        p = o + d * tt[..., None]
        s = torus(p)
        hit |= s < 1e-3
        tt += np.where(hit, 0, s)
        if (tt > 20).all():
            break
    p = o + d * tt[..., None]
    e = 1e-3
    n = np.stack([
        torus(p + [e, 0, 0]) - torus(p - [e, 0, 0]),
        torus(p + [0, e, 0]) - torus(p - [0, e, 0]),
        torus(p + [0, 0, e]) - torus(p - [0, 0, e]),
    ], -1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True) + 1e-9
    light = np.array([0.6, 0.8, 0.5]) @ m
    light /= np.linalg.norm(light)
    diff = np.clip((n * light).sum(-1), 0, 1)
    half = light - d
    half /= np.linalg.norm(half, axis=-1, keepdims=True)
    spec = np.clip((n * half).sum(-1), 0, 1) ** 48
    rim = np.clip(1 + (n * d).sum(-1), 0, 1) ** 3
    # bands around the tube, so its turning reads
    ang = np.arctan2(p[..., 2], p[..., 0])
    band = 0.5 + 0.5 * np.cos(ang * 12 + t * 0.6)
    magenta = np.array([1.0, 0.0, 1.0])
    violet = np.array([0.35, 0.12, 0.95])
    base = magenta * band[..., None] + violet * (1 - band[..., None])
    col = base * (0.12 + 0.88 * diff[..., None]) + spec[..., None] * 0.9 + rim[..., None] * np.array([0.25, 0.55, 1.0]) * 0.6
    # the background: the editor's dark, with a faint glow under the torus
    r = np.hypot(u, v + 0.15)
    bg = np.array([0.055, 0.05, 0.07]) + (0.10 * np.clip(1 - r / 1.6, 0, 1) ** 2)[..., None] * np.array([0.9, 0.2, 1.0])
    img = np.where(hit[..., None], col, bg)
    return (np.clip(img, 0, 1) ** (1 / 1.15) * 255).astype(np.uint8)

w, h = 60, 40
yaw, pitch, dist = 0.6, 0.55, 3.6
drag = None
spin = True
start = time.time()
send({"title": "torus"})
while True:
    while not inbox.empty():
        m = inbox.get()
        if "size" in m:
            w, h = m["size"][0], m["size"][1] * 2
        elif "press" in m:
            drag = m["at"]
            spin = False
        elif "drag" in m and drag is not None:
            x, y = m["at"]
            yaw += (x - drag[0]) * 0.08
            pitch += (y - drag[1]) * 0.16
            drag = [x, y]
        elif "release" in m:
            drag = None
        elif "wheel" in m:
            dist *= 0.92 if m["wheel"] == "up" else 1.08
            dist = min(max(dist, 2.0), 8.0)
        elif m.get("key") == "space":
            spin = not spin
    t = time.time() - start
    if spin:
        yaw += 0.03
    img = render(w, h, yaw, pitch, dist, t)
    send({"px": base64.b64encode(img.tobytes()).decode(), "at": [0, 0], "size": [w, h]})
    time.sleep(1 / 30)
