"""Score for the Sihtak film: 20 s at 96 bpm in A minor, synthesised here.

    python film/score.py film/out/score.wav

One beat grid from sample 0 (beat = 0.625 s, 32 beats). Am | F | C | G, two
bars each. The hook is quiet (drone and a rising swell), the reveal lands on
beat 5 with a bell chord, the pulse comes in with the lab scan on beat 9, and
the tap in the dose scene gets a soft in-key click. Everything shares one
small room reverb so the effects sit inside the music, not on top of it.
"""
import sys

import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt

SR = 44100
BPM = 96
B = 60 / BPM
BEATS = 32
N = int(round(BEATS * B * SR))
rng = np.random.default_rng(7)


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


def env(n, a, r, hold=None):
    """attack/release envelope in seconds over n samples"""
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4))
    if hold is not None:
        e *= np.where(t < hold, 1, np.exp(-(t - hold) / r))
    else:
        e *= np.exp(-t / r)
    return e


def place(buf, sig, t, pan=0.0, gain=1.0):
    i = int(round(t * SR))
    if i >= N:
        return
    sig = sig[: N - i] * gain
    l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
    buf[0, i:i + len(sig)] += sig * l
    buf[1, i:i + len(sig)] += sig * r


def lp(x, f):
    return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)


def hp(x, f):
    return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)


def pad_voice(f, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for det in (-0.07, 0.0, 0.06):  # three slightly detuned voices
        ff = f * 2 ** (det / 12)
        for k in range(1, 9):
            x += np.sin(2 * np.pi * ff * k * t + rng.uniform(0, 6.28)) / k
    x = lp(x, 1400)
    return x * env(n, 0.5, 0.7, hold=dur - 0.9) / 9


def bell(f, dur=1.2, bright=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    idx = 2.2 * bright * np.exp(-t / 0.18)
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * 2.0 * t))
    x += 0.25 * np.sin(2 * np.pi * f * 3.01 * t) * np.exp(-t / 0.12)
    return x * env(n, 0.003, dur / 3.2)


def kick():
    n = int(0.32 * SR)
    t = np.arange(n) / SR
    f = 46 + 70 * np.exp(-t / 0.045)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t / 0.11)


def hat():
    n = int(0.06 * SR)
    x = hp(hp(rng.standard_normal(n + 512), 7000), 7000)[512:]  # skip the filter's start-up
    return x * env(n, 0.002, 0.012)


def swell(dur, f0, f1):
    """filtered noise that opens up, for the cuts"""
    n = int(dur * SR)
    x = rng.standard_normal(n)
    out = np.zeros(n)
    seg = 1024
    for i in range(0, n, seg):
        k = i / n
        f = f0 * (f1 / f0) ** k
        out[i:i + seg] = lp(x[i:i + seg], f)
    t = np.arange(n) / n
    return out * (t ** 2) * (1 - np.clip((t - 0.92) / 0.08, 0, 1))


def main(path):
    mus = np.zeros((2, N))
    fx = np.zeros((2, N))
    chords = [  # (root midi, chord tones) per two bars
        (45, [57, 60, 64]),  # Am
        (41, [57, 60, 65]),  # F
        (48, [55, 60, 64]),  # C
        (43, [55, 59, 62]),  # G
    ]
    # pad, from the start; the hook gets only a thin version of it
    for ci, (root, tones) in enumerate(chords):
        t0 = ci * 8 * B
        dur = 8 * B + 0.8
        g = 0.55 if ci else 0.38
        for j, m in enumerate(tones):
            place(mus, pad_voice(hz(m), dur), t0, pan=(j - 1) * 0.5, gain=g)
        place(mus, pad_voice(hz(root - 12), dur), t0, gain=0.35 if ci else 0.25)

    # bass from the lab scan (beat 9): root on beats 1 and 3 of each bar
    for b in range(9, BEATS):
        root = chords[b // 8][0]
        if b % 4 in (0, 2):
            n = int(0.55 * SR)
            t = np.arange(n) / SR
            f = hz(root - 12)
            x = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(4 * np.pi * f * t)) * env(n, 0.01, 0.22)
            place(mus, x, b * B, gain=0.5)

    # kick and hats with the pulse
    for b in range(10, BEATS - 1):
        if b % 2 == 0:
            place(mus, kick(), b * B, gain=0.55)
    for b in range(15, BEATS - 1):
        place(mus, hat(), (b + 0.5) * B, pan=0.3, gain=0.06)

    # pluck arpeggio from the reveal, in eighths, up and down the chord
    for e in range(10, (BEATS - 2) * 2):
        b = e / 2
        tones = chords[int(b) // 8][1]
        seq = [tones[0] + 12, tones[1] + 12, tones[2] + 12, tones[1] + 12]
        m = seq[e % 4]
        place(mus, bell(hz(m), 0.9, 0.8), b * B, pan=0.35 if e % 2 else -0.35,
              gain=0.16 if e % 4 == 0 else 0.11)

    # hook: one low A on frame 0, then a swell into the reveal
    place(fx, bell(hz(45), 2.2, 0.5), 0.0, gain=0.35)
    place(fx, swell(4 * B, 300, 5000), 1 * B, gain=0.10)
    # reveal (beat 5): a bell chord
    for j, m in enumerate([69, 72, 76, 81]):
        place(fx, bell(hz(m), 2.4, 1.0), 5 * B + j * 0.018, pan=(j - 1.5) * 0.3, gain=0.2)
    # soft swells into the later cuts
    for b in (9, 15, 22, 27):
        place(fx, swell(1.5 * B, 400, 3500), (b - 1.5) * B, gain=0.05)
    # the tap in the dose scene (15 beats + 2.45 s), then a two-note confirm on E and A
    tap = 15 * B + 2.45
    place(fx, bell(hz(88), 0.25, 0.3), tap, gain=0.12)
    place(fx, bell(hz(76), 1.0, 0.7), tap + 0.2, gain=0.17)
    place(fx, bell(hz(81), 1.2, 0.7), tap + 0.2 + B / 2, gain=0.15)
    # outro (beat 27): the reveal chord again, lower
    for j, m in enumerate([57, 64, 69, 72]):
        place(fx, bell(hz(m), 3.0, 0.8), 27 * B + j * 0.02, pan=(j - 1.5) * 0.3, gain=0.17)

    mix = mus + fx
    # one shared room
    n = int(1.8 * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((2, n)) * np.exp(-t / 0.45)
    ir = np.stack([lp(ir[0], 6000), lp(ir[1], 6000)])
    wet = np.stack([fftconvolve(mix[c], ir[c])[:N] for c in range(2)])
    wet /= np.abs(wet).max() + 1e-9
    out = mix / (np.abs(mix).max() + 1e-9) * 0.82 + wet * 0.22
    out = np.stack([hp(out[0], 30), hp(out[1], 30)])
    # gentle ending: the last bar fades so the loop on the site is not a jolt
    fade = np.ones(N)
    k = int(1.1 * SR)
    fade[-k:] = np.linspace(1, 0, k) ** 1.5
    out *= fade
    out = np.tanh(out * 1.1)
    out /= np.abs(out).max() / 0.89  # about -1 dBFS
    pcm = (out.T * 32767).astype("<i2")
    import wave
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"{path}: {N / SR:.3f} s")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "score.wav")
