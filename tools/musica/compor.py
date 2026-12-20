"""Compõe e renderiza os 3 fundos instrumentais do Connect in God (música original, sem amostras de terceiros).

Uso: python3 tools/musica/compor.py PASTA_SAIDA
Gera PASTA_SAIDA/<nome>.wav; o encode para .m4a é feito com ffmpeg (ver encode.sh).
Cada faixa é um loop sem emenda: a cauda do reverb do fim volta para o começo.
"""
import sys, os
import numpy as np
from scipy.signal import fftconvolve, lfilter

SR = 44100
OUT = sys.argv[1] if len(sys.argv) > 1 else '.'
os.makedirs(OUT, exist_ok=True)


def hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def env_ar(n, att, rel_start, rel):
    t = np.arange(n) / SR
    e = np.minimum(1.0, t / max(att, 1e-4))
    r = np.where(t > rel_start, np.exp(-(t - rel_start) / rel), 1.0)
    return e * r


class Mix:
    def __init__(self, seconds):
        self.n = int(seconds * SR)
        self.L = np.zeros(self.n)
        self.R = np.zeros(self.n)

    def add(self, sig, t0, pan=0.0, gain=1.0):
        i = int(t0 * SR)
        if i >= self.n:
            return
        s = sig[: self.n - i] * gain
        a = np.cos((pan + 1) * np.pi / 4)
        b = np.sin((pan + 1) * np.pi / 4)
        self.L[i:i + len(s)] += s * a
        self.R[i:i + len(s)] += s * b


# ---------- instrumentos ----------

def piano(m, dur, vel=0.6, rng=None):
    """Piano de feltro: parciais levemente inarmônicas, decaimento em dois estágios, abafado ao soltar."""
    f = hz(m)
    tail = 2.6
    n = int((dur + tail) * SR)
    t = np.arange(n) / SR
    B = 0.00035
    base = np.clip(4.0 * (261.6 / f) ** 0.55, 1.2, 9.0)
    bright = 0.35 + 0.65 * vel
    out = np.zeros(n)
    for k in range(1, 11):
        fk = f * k * np.sqrt(1 + B * k * k)
        if fk > 9000:
            break
        a = (1 / k ** 1.25) * np.exp(-(k - 1) * (1.15 - bright) * 0.9)
        tau = base / (1 + 0.55 * (k - 1))
        dec = 0.55 * np.exp(-t / (tau * 0.18)) + 0.45 * np.exp(-t / tau)
        det = 1 + 0.0004 * (1 if k % 2 else -1)
        out += a * dec * (np.sin(2 * np.pi * fk * t) + 0.6 * np.sin(2 * np.pi * fk * det * t + 0.3))
    att = np.minimum(1.0, t / 0.004)
    damp = np.where(t > dur, np.exp(-(t - dur) / 0.35), 1.0)
    out *= att * damp * vel
    # batida do martelo de feltro, bem curta
    hn = int(0.03 * SR)
    noise = (rng.standard_normal(hn) if rng is not None else np.random.standard_normal(hn))
    noise = lfilter([0.08], [1, -0.92], noise) * np.exp(-np.arange(hn) / (0.006 * SR))
    out[:hn] += noise * vel * 0.25
    return out


def pad(m, dur, gain=1.0, att=2.0, rel=2.5, bright=1.6, seed=0):
    """Pad quente de cordas sintéticas: harmônicos suaves com três vozes levemente desafinadas."""
    f = hz(m)
    n = int((dur + rel * 3) * SR)
    t = np.arange(n) / SR
    rng = np.random.default_rng(seed + m)
    out = np.zeros(n)
    for k in range(1, 9):
        fk = f * k
        if fk > 5000:
            break
        a = 1 / k ** bright
        for c in (-7, 0, 6):
            ph = rng.uniform(0, 2 * np.pi)
            vib = 1 + 0.0012 * np.sin(2 * np.pi * rng.uniform(0.15, 0.35) * t + ph)
            out += a * np.sin(2 * np.pi * fk * 2 ** (c / 1200) * vib * t + ph)
    out *= env_ar(n, att, dur, rel) * gain / 6
    return out


def pluck(m, dur, vel=0.6, pos=0.2):
    """Violão dedilhado (síntese aditiva): posição de toque, agudos que morrem antes dos graves."""
    f = hz(m)
    tail = 2.5
    n = int((dur + tail) * SR)
    t = np.arange(n) / SR
    base = np.clip(2.6 * (196 / f) ** 0.45, 0.8, 5)
    out = np.zeros(n)
    for k in range(1, 17):
        fk = f * k * (1 + 0.00008 * k * k)
        if fk > 10000:
            break
        a = abs(np.sin(np.pi * k * pos)) / k ** 1.05
        tau = base / (1 + 0.42 * (k - 1) ** 1.15)
        out += a * np.exp(-t / tau) * np.sin(2 * np.pi * fk * t)
    att = np.minimum(1.0, t / 0.002)
    damp = np.where(t > dur, np.exp(-(t - dur) / 0.4), 1.0)
    return out * att * damp * vel


def bell(m, vel=0.3):
    """Sino suave (celesta), parciais de sino com decaimento rápido nos agudos."""
    f = hz(m)
    n = int(5 * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for r, a, tau in ((1, 1, 2.6), (2.0, 0.35, 1.4), (3.01, 0.18, 0.8), (4.17, 0.08, 0.45), (5.43, 0.05, 0.3)):
        out += a * np.exp(-t / tau) * np.sin(2 * np.pi * f * r * t)
    out *= np.minimum(1.0, t / 0.003) * vel
    return out


# ---------- reverb e finalização ----------

def reverb_ir(seconds=3.4, decay=1.0, seed=7):
    rng = np.random.default_rng(seed)
    n = int(seconds * SR)
    t = np.arange(n) / SR
    irs = []
    for ch in range(2):
        x = rng.standard_normal(n)
        x = lfilter([0.35], [1, -0.65], x)  # tira o chiado do agudo
        e = np.exp(-t / decay) * np.minimum(1, t / 0.012)
        ir = x * e
        pre = int(0.022 * SR)
        ir = np.concatenate([np.zeros(pre), ir])
        irs.append(ir / np.sqrt(np.sum(ir ** 2)))
    return irs


def finish(mix, loop_s, name, wet=0.32, decay=1.0):
    L, R = mix.L, mix.R
    irL, irR = reverb_ir(decay=decay)
    wl = fftconvolve(L + 0.3 * R, irL)[: len(L)]
    wr = fftconvolve(R + 0.3 * L, irR)[: len(R)]
    oL = L * (1 - wet) + wl * wet * 1.6
    oR = R * (1 - wet) + wr * wet * 1.6
    n = int(loop_s * SR)
    # dobra a cauda de volta para o começo: loop sem emenda
    for o in (oL, oR):
        tail = o[n:]
        o[: len(tail)] += tail
    oL, oR = oL[:n], oR[:n]
    # filtro passa-baixa suave e corte de grave profundo
    oL = lfilter([0.6, 0.4], [1], oL)
    oR = lfilter([0.6, 0.4], [1], oR)
    st = np.stack([oL, oR], 1)
    st -= st.mean(0)
    st *= 0.5 / np.max(np.abs(st))
    import wave
    pcm = (np.clip(st, -1, 1) * 32767).astype('<i2')
    with wave.open(os.path.join(OUT, name + '.wav'), 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(name, f'{loop_s:.1f}s')


# ---------- faixa 1: Amanhecer (piano e cordas, Ré maior, 64 bpm) ----------

def amanhecer():
    rng = np.random.default_rng(11)
    bpm = 64; beat = 60 / bpm; bar = 4 * beat
    # (baixo, notas do acorde para o arpejo)
    D, Bm, G, A, Fs, Em = 50, 47, 43, 45, 42, 40
    prog = [
        (D, [62, 66, 69, 74]), (Bm, [59, 62, 66, 71]), (G, [59, 62, 67, 71]), (A, [57, 61, 64, 69]),
        (Fs, [62, 66, 69, 74]), (G, [59, 62, 67, 71]), (Em, [59, 62, 67, 71]), (A, [57, 62, 64, 69]),
    ]
    mel = {  # melodia nas voltas 2 e 3: (compasso, tempo, nota, duração em tempos)
        1: [(0, 0, 78, 2), (0, 2, 76, 1), (0, 3, 74, 1), (1, 0, 74, 3), (2, 0, 74, 1.5), (2, 1.5, 76, 0.5), (2, 2, 79, 2),
            (3, 0, 76, 4), (4, 0, 78, 2), (4, 2, 81, 2), (5, 0, 79, 3), (5, 3, 78, 1), (6, 0, 76, 2), (6, 2, 74, 2), (7, 0, 73, 2), (7, 2, 76, 2)],
        2: [(0, 0, 74, 1), (0, 1, 76, 1), (0, 2, 78, 2), (1, 0, 78, 2), (1, 2, 74, 2), (2, 0, 79, 3), (2, 3, 78, 1),
            (3, 0, 76, 3), (4, 0, 74, 2), (4, 2, 78, 2), (5, 0, 83, 2), (5, 2, 81, 2), (6, 0, 79, 2), (6, 2, 78, 1), (6, 3, 76, 1), (7, 0, 74, 4)],
    }
    voltas = 4
    loop = voltas * 8 * bar
    mix = Mix(loop + 8)
    pat = [0, 1, 2, 3, 2, 1, 2, 1]
    for v in range(voltas):
        for i, (bs, ch) in enumerate(prog):
            t0 = (v * 8 + i) * bar
            for p in (pad(bs + 12, bar * 0.98, 0.5, att=1.6, seed=1), pad(ch[1], bar * 0.98, 0.32, att=1.6, seed=2), pad(ch[2], bar * 0.98, 0.3, att=1.6, seed=3)):
                mix.add(p, t0, pan=rng.uniform(-0.3, 0.3), gain=0.55)
            mix.add(piano(bs, bar * 0.95, 0.5, rng), t0 + rng.uniform(0, 0.012), pan=-0.25)
            mix.add(piano(bs + 7, bar * 0.9, 0.32, rng), t0 + beat * 2 + rng.uniform(0, 0.015), pan=-0.2)
            esparso = v == 3
            for j, idx in enumerate(pat):
                if esparso and j % 2:
                    continue
                if v == 0 and i == 0 and j < 2:
                    continue
                note = ch[idx]
                vel = (0.34 if j % 2 else 0.42) * rng.uniform(0.85, 1.1) * (0.85 if v in mel else 1)
                mix.add(piano(note, beat * 1.4, vel, rng), t0 + j * beat / 2 + rng.uniform(-0.01, 0.014), pan=0.15 + (note - 64) / 40)
            for (bi, bt, nt, du) in mel.get(v, []):
                if bi == i:
                    mix.add(piano(nt, du * beat * 0.95, 0.5 * rng.uniform(0.9, 1.05), rng), t0 + bt * beat + rng.uniform(0, 0.01), pan=0.2)
    finish(mix, loop, 'amanhecer', wet=0.34, decay=1.15)


# ---------- faixa 2: Quietude (pads e sinos, Fá maior, acordes lentos) ----------

def quietude():
    rng = np.random.default_rng(23)
    dur = 8.0
    chords = [
        (41, [53, 57, 60, 64]),   # Fmaj7
        (38, [53, 57, 62, 64]),   # Dm9 (sem a fundamental em cima)
        (46, [53, 57, 62, 65]),   # Bbmaj7 / F
        (48, [55, 60, 62, 67]),   # Csus2
    ]
    voltas = 4
    loop = voltas * len(chords) * dur
    mix = Mix(loop + 10)
    penta = [65, 67, 69, 72, 74, 77, 79, 81]
    k = 0
    for v in range(voltas):
        for i, (bs, ch) in enumerate(chords):
            t0 = (v * len(chords) + i) * dur
            mix.add(pad(bs, dur * 1.02, 0.9, att=2.6, rel=3.0, bright=2.0, seed=10 + i), t0, pan=0, gain=0.7)
            mix.add(pad(bs + 12, dur * 1.02, 0.4, att=3.0, rel=3.0, bright=2.0, seed=20 + i), t0, pan=0, gain=0.6)
            for j, nt in enumerate(ch):
                mix.add(pad(nt, dur * 1.02, 0.45, att=2.8 + j * 0.3, rel=3.2, bright=1.7, seed=30 + j + i), t0, pan=(-0.5, 0.5, -0.25, 0.25)[j], gain=0.6)
            # sinos esparsos, mais presentes nas voltas do meio
            nb = (1, 3, 3, 2)[v]
            ts = sorted(rng.uniform(0.6, dur - 1.0, nb))
            for tb in ts:
                cand = [p for p in penta if (p - bs) % 12 in [(n - bs) % 12 for n in ch] + [((bs + 7) - bs) % 12]]
                nt = cand[k % len(cand)] if rng.uniform() < 0.6 else penta[rng.integers(len(penta))]
                k += 1
                mix.add(bell(nt, 0.16 * rng.uniform(0.8, 1.1)), t0 + tb, pan=rng.uniform(-0.6, 0.6))
            # piano grave muito suave a cada acorde
            mix.add(piano(bs + 12, dur * 0.8, 0.28, rng), t0 + 0.05, pan=-0.1)
    finish(mix, loop, 'quietude', wet=0.42, decay=1.6)


# ---------- faixa 3: Águas tranquilas (violão dedilhado e cordas, Sol maior, 72 bpm) ----------

def aguas():
    rng = np.random.default_rng(37)
    bpm = 72; beat = 60 / bpm; bar = 4 * beat
    # (baixo, baixo alternado, notas agudas do dedilhado)
    G = (43, 50, [55, 59, 62, 67]); Em = (40, 47, [55, 59, 64, 67]); C = (48, 55, [55, 60, 64, 67])
    Dm = (50, 45, [54, 57, 62, 66]); Am7 = (45, 52, [55, 60, 64, 67]); Dsus = (50, 45, [55, 57, 62, 67])
    prog = [G, Em, C, Dm, G, C, Am7, Dsus]
    mel = {
        1: [(0, 2, 74, 2), (1, 0, 71, 2), (1, 2, 74, 2), (2, 0, 76, 3), (3, 0, 74, 2), (3, 2, 69, 2),
            (4, 0, 71, 2), (4, 2, 74, 2), (5, 0, 76, 2), (5, 2, 79, 2), (6, 0, 76, 3), (7, 0, 74, 4)],
        2: [(0, 0, 79, 2), (0, 2, 78, 1), (0, 3, 76, 1), (1, 0, 76, 2), (1, 2, 74, 2), (2, 0, 72, 2), (2, 2, 76, 2),
            (3, 0, 78, 3), (4, 0, 79, 2), (4, 2, 74, 2), (5, 0, 76, 2), (5, 2, 72, 2), (6, 0, 71, 2), (6, 2, 72, 2), (7, 0, 74, 4)],
        3: [(0, 2, 74, 2), (2, 0, 76, 2), (4, 2, 71, 2), (6, 0, 72, 2), (7, 0, 74, 3)],
    }
    voltas = 5
    loop = voltas * 8 * bar
    mix = Mix(loop + 8)
    # dedilhado: baixo nos tempos 1 e 3 (alternado), agudos nos contratempos
    for v in range(voltas):
        for i, (b1, b2, hi) in enumerate(prog):
            t0 = (v * 8 + i) * bar
            mix.add(pad(b1 + 12, bar, 0.35, att=1.8, rel=2.0, bright=1.9, seed=40), t0, pan=-0.3, gain=0.5)
            mix.add(pad(hi[1], bar, 0.25, att=2.0, rel=2.0, bright=1.9, seed=41), t0, pan=0.35, gain=0.5)
            mix.add(pad(hi[2], bar, 0.22, att=2.2, rel=2.0, bright=1.9, seed=42), t0, pan=-0.1, gain=0.5)
            seq = [(0, b1, 0.55), (0.5, hi[2], 0.32), (1, hi[1], 0.36), (1.5, hi[3], 0.3),
                   (2, b2, 0.48), (2.5, hi[2], 0.3), (3, hi[1], 0.34), (3.5, hi[0], 0.28)]
            if v == voltas - 1:
                seq = [s for s in seq if s[0] in (0, 1, 2, 3)]
            for (bt, nt, vel) in seq:
                hum = rng.uniform(-0.008, 0.015)
                mix.add(pluck(nt, beat * 1.6, vel * rng.uniform(0.9, 1.08) * (0.8 if v in mel else 1), pos=0.17 + rng.uniform(0, 0.06)),
                        t0 + bt * beat + hum, pan=-0.35 + (nt - 43) / 50)
            for (bi, btm, nt, du) in mel.get(v, []):
                if bi == i:
                    mix.add(pluck(nt, du * beat, 0.5 * rng.uniform(0.92, 1.05), pos=0.12), t0 + btm * beat + rng.uniform(0, 0.01), pan=0.3)
    finish(mix, loop, 'aguas-tranquilas', wet=0.3, decay=1.0)


if __name__ == '__main__':
    which = sys.argv[2:] or ['amanhecer', 'quietude', 'aguas']
    for w in which:
        {'amanhecer': amanhecer, 'quietude': quietude, 'aguas': aguas}[w]()
