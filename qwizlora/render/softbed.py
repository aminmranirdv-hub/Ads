"""Soft, low-volume background bed: warm sine chord pad (Am-F-C-G) + gentle plucks."""
import numpy as np
CHORDS = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (196.0, 261.63, 329.63), (196.0, 246.94, 293.66)]
def softbed(seconds, sr, bpm=90, gain=0.35):
    n = int(seconds * sr) + sr; bed = np.zeros(n); bar = 4 * 60 / bpm; L = int(bar * sr)
    t = np.arange(L) / sr; env = np.minimum(1, t / .6) * np.minimum(1, (bar - t) / .6)
    beat = 60 / bpm; pl = np.arange(int(beat * sr)) / sr
    for k in range(int(seconds / bar) + 1):
        ch = CHORDS[k % 4]; s = k * L
        pad = sum(np.sin(2*np.pi*f*t) + .3*np.sin(2*np.pi*2*f*t) for f in ch) * env * .045
        bed[s:s+L] += pad[:max(0, n-s)]
        for j in range(4):  # soft plucked arpeggio
            f = ch[j % 3] * 2; p = np.sin(2*np.pi*f*pl) * np.exp(-7*pl) * .03
            ps = s + int(j * beat * sr); bed[ps:ps+len(p)] += p[:max(0, n-ps)]
    lp = np.ones(8) / 8; bed = np.convolve(bed, lp, "same")
    return bed * gain
