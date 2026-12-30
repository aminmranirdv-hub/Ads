#!/usr/bin/env python3
"""Original procedural music (royalty-free by construction): pad chords + plucked arpeggio + soft kick.
music_gen.py <theme> <seconds> <out.wav>"""
import sys, wave, numpy as np
SR = 22050
STYLES = {  # root midi, progression (scale degrees as semitone offsets), bpm
 "space": (45, [[0,7,12,15],[-4,3,8,12],[-2,5,10,14],[-5,2,7,10]], 72),
 "ocean": (43, [[0,7,12,16],[5,9,12,17],[-3,4,9,12],[2,7,11,14]], 64),
 "time":  (48, [[0,4,7,11],[-3,4,9,12],[5,9,12,16],[7,11,14,17]], 84),
 "money": (50, [[0,4,7,12],[5,9,12,17],[7,11,14,19],[0,4,7,12]], 100),
}
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def env(n, a, r):
    e = np.ones(n); a, r = int(a*SR), int(r*SR); e[:a] = np.linspace(0, 1, a); e[-r:] *= np.linspace(1, 0, r); return e
def main(theme, secs, out):
    root, prog, bpm = STYLES[theme]; secs = float(secs); N = int(secs * SR); y = np.zeros(N + SR * 4)
    beat = 60 / bpm; bar = beat * 4; t0 = 0.0; i = 0
    while t0 < secs:
        ch = prog[i % len(prog)]; n = int(bar * SR); s = int(t0 * SR); t = np.arange(n) / SR
        pad = sum(np.sin(2*np.pi*f(root+12+o)*t) + .3*np.sin(2*np.pi*f(root+12+o)*1.003*t) for o in ch)
        y[s:s+n] += .05 * pad * env(n, .8, .8)
        y[s:s+n] += .12 * np.sin(2*np.pi*f(root+ch[0]-12)*t) * env(n, .05, .5)  # bass
        for k in range(8):  # arpeggio 8th notes
            ns = s + int(k * beat / 2 * SR); m = int(.6 * SR); tt = np.arange(m) / SR
            note = root + 24 + ch[k % 4] + (12 if k >= 4 and theme != "ocean" else 0)
            y[ns:ns+m] += .07 * np.sin(2*np.pi*f(note)*tt) * np.exp(-tt * 6)
        for k in range(4):  # soft kick
            ks = s + int(k * beat * SR); m = int(.25 * SR); tt = np.arange(m) / SR
            y[ks:ks+m] += .18 * np.sin(2*np.pi*(50 + 60*np.exp(-tt*30))*tt) * np.exp(-tt*14)
        t0 += bar; i += 1
    y = y[:N]; d = int(.25 * SR)  # simple echo for space
    y[d:] += .35 * y[:-d]; y[:SR] *= np.linspace(0, 1, SR); y[-SR:] *= np.linspace(1, 0, SR)
    y = (y / max(1e-9, np.abs(y).max()) * .5 * 32767).astype(np.int16)
    with wave.open(out, "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(y.tobytes())
if __name__ == "__main__": main(*sys.argv[1:4])
