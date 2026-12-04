# Ролик «Тасаввур ва воқеият» — стили «VS Code Dark + бунафш», диққатҷалбкунанда. Тайминг: timelineA.json.
import json, re
TL = json.load(open('timelineA.json')); SN = TL['sentences']; PRE = TL['pre']
TOTAL = TL['total']; END = round(TOTAL + 1.2, 2)
T = [s['start'] for s in SN]
V = set("аеёиоуэюяӣӯ")
def norm(w): return re.sub(r'[^\w-]', '', w).lower()
def WT(i, prefix, nth=0, src=None):
    ws = (src or SN[i])['words']
    return [w for w in ws if norm(w['w']).startswith(prefix.lower())][nth]['t0']
f = lambda x: f"{x:.2f}s"
def S(a, b=None): return f"--a:{a:.2f}s;--b:{(b if b is not None else END + 5):.2f}s"

# ---------- субтитры ----------
KW = {"тасаввур", "воқеият", "хато", "хатогӣ", "ҷустуҷӯ", "ислоҳ", "google", "мутахассисон", "роҳи", "дуруст", "вергул", "нуқтаву"}
def syl(w):
    n = sum(c in V for c in w.lower()); return max(1, n if n else len(re.sub(r'\W', '', w)) // 3 or 1)
capw = []
for s in PRE + SN:
    sid = s['i'] if s in SN else -1 - PRE.index(s)
    if s['text'] == s['tts']:
        capw += [(w['w'], w['t0'], w['t1'], sid) for w in s['words']]
    else:
        ws = s['text'].split(); n = [syl(w) for w in ws]; Nn = sum(n); c = 0
        for k, w in enumerate(ws):
            a = s['start'] + (s['end'] - s['start']) * c / Nn; c += n[k]
            b = s['start'] + (s['end'] - s['start']) * c / Nn
            capw.append((w, a, b, sid))
chunks = []; cur = []
for x in capw:
    if cur and cur[-1][3] != x[3]: chunks.append(cur); cur = []
    cur.append(x); txt = " ".join(y[0] for y in cur)
    if len(cur) >= 3 or len(txt) >= 17 or re.search(r'[,.:!?—»…]$', x[0]): chunks.append(cur); cur = []
if cur: chunks.append(cur)
cap_html = []
for k, ch in enumerate(chunks):
    a = ch[0][1]; nxt = chunks[k + 1][0][1] if k + 1 < len(chunks) else END
    b = nxt if (k + 1 < len(chunks) and chunks[k + 1][0][3] == ch[0][3]) else min(nxt, ch[-1][2] + 0.25)
    words = []
    for j, (w, wa, wb, _) in enumerate(ch):
        w2 = w.replace("«", "").replace("»", "").replace("<", "&lt;")
        kw = " kwd" if norm(w2).strip('!?') in KW else ""
        w1 = ch[j + 1][1] if j + 1 < len(ch) else b
        words.append(f'<span class="w{kw}" style="--w:{wa:.2f}s;--w1:{w1:.2f}s">{w2}</span>')
    cap_html.append(f'<div class="cap" style="--a:{a:.2f}s;--b:{max(b, a + 0.05):.2f}s"><span>{" ".join(words)}</span></div>')

# ---------- звук ----------
SFX = []
def sfx(name, at, gain=1.0): SFX.append(dict(name=name, t=round(at, 3), gain=gain))
def typing(at, dur, raw, gain=0.5):
    n = len(raw); step = dur / max(1, n)
    for k, ch in enumerate(raw):
        if ch != " ": sfx("key", at + k * step, gain)
def TYP(at, dur, html, raw):
    typing(at, dur, raw)
    return f'<span class="type" style="--a:{at:.2f}s;--d:{dur:.2f}s;--n:{len(raw)}">{html}</span>'
H = []
def scene(a, b, body, whoosh=True):
    H.append(f'<div class="sc" style="{S(a, b)}">{body}</div>')
    if whoosh: sfx("whoosh", a - 0.05, 0.45)

# ===== A: ХУК (0..PRE[2]) =====

# ===== помощники кода =====
def code_ln(html, h=22): return f'<div class="ln" style="height:{h}px">{html}</div>'
FN = '<span class="k">function</span> <span class="f">add</span>(<span class="p">a</span>, <span class="p">b</span>) { <span class="c">return</span> <span class="p">a</span> + <span class="p">b</span>; }'
FN_RAW = 'function add(a, b) { return a + b; }'
def ide(top, a, fname, code_html, term_html="", h=None):
    return (f'<div class="ide pop" style="--a:{a:.2f}s;top:{top}px"><div class="bar"><i></i><i></i><i></i><span>{fname}</span></div>'
            f'<div class="code" style="font-size:13.5px;padding:10px 14px">{code_html}</div>{term_html}</div>')
def term(lines): return '<div class="term" style="font-size:14px;line-height:1.7;padding:8px 14px">' + "".join(lines) + '</div>'
def tline(a, cmd, out, ok=True, d=0.9):
    col = "var(--ok)" if ok else "var(--err)"
    return (f'<div class="ln" style="height:24px;opacity:0;animation:fadein .1s {f(a)} both"><span class="pr">&gt;</span> {cmd}</div>'
            f'<div class="ln" style="height:24px;opacity:0;animation:fadein .1s {f(a + d)} both;color:{col};font-weight:800">{out}</div>')

KICK = lambda txt, top=104: f'<div class="kicker" style="top:{top}px;font-size:14px">{txt}</div>'
P0, P1, P2 = PRE
FL = []
def flash(t): FL.append(f'<div class="flashov" style="--a:{t:.2f}s"></div>')
def WTe(i, exact, nth=0):
    return [w for w in SN[i]['words'] if norm(w['w']) == exact][nth]['t0']
def keys_html(hl=None, size=38):
    out = ""
    for k in "789÷456×123−0.=+":
        op = k in "÷×−+="
        st = f'height:{size}px;border-radius:10px;background:{"var(--accent)" if op else "#34343A"};color:{"#1E1E1E" if op else "#fff"};font:800 18px var(--mono);text-align:center;line-height:{size}px'
        cls = ""
        if hl and k in hl: cls = ' class="hlm"'; st += f';--a:{hl[k]:.2f}s'
        out += f'<div{cls} style="{st}">{k}</div>'
    return out
def calc(top, a, disp, hl=None, left=130, width=280, size=38, extra=""):
    return (f'<div class="card pop" style="--a:{a:.2f}s;left:{left}px;width:{width}px;top:{top}px;padding:14px"><div style="background:#16161a;border-radius:10px;padding:8px 12px;text-align:right;font:800 28px var(--mono);color:var(--ok);margin-bottom:10px;min-height:46px">{disp}</div>'
            f'<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px">{keys_html(hl, size)}</div>{extra}</div>')

BUG = '<span class="k">let</span> <span class="p">a</span> = <span class="n">5</span> <span class="k">let</span> <span class="p">b</span> = <span class="n">3</span>'
BUG_RAW = 'let a = 5 let b = 3'
FIX = '<span class="k">let</span> <span class="p">a</span> = <span class="n">5</span><span style="color:var(--ok);font-weight:900">;</span> <span class="k">let</span> <span class="p">b</span> = <span class="n">3</span>'
LOG = '<span class="f">console</span>.<span class="f">log</span>(<span class="p">a</span> + <span class="p">b</span>)'
def clock(top, a, txt, emo="⏰"):
    return f'<div class="pill pop shake" style="--a:{a:.2f}s;top:{top}px;font:900 34px var(--mono);padding:10px 28px;background:var(--panel);border:3px solid var(--purple);color:var(--white)"><span class="emo">{emo}</span> {txt}</div>'
import random
random.seed(7)
def matrix(top, a, rows=13, w=34):
    out = ""
    for r in range(rows):
        s = "".join(random.choice("01ABCDEF{}[];/=$#") for _ in range(w))
        out += f'<div style="opacity:0;animation:fadein .12s {f(a + r * 0.18)} both;font:700 12px/16px var(--mono);color:var(--ok);letter-spacing:1px;white-space:pre">{s}</div>'
    return f'<div class="abs" style="left:30px;right:30px;top:{top}px;height:{rows * 16 + 20}px;background:#0b140f;border:2px solid var(--ok);border-radius:14px;padding:10px 14px;overflow:hidden;box-shadow:0 0 30px rgba(78,201,176,.35)">{out}</div>'
t_dar = [w for w in P2['words'] if True]
def Wp(src, pre): return [w for w in src['words'] if norm(w['w']).startswith(pre)][0]['t0']

# ===== A: ТАСАВВУР =====
scene(0, P1['start'] - 0.05, f'''{KICK("ТАСАВВУР")}
<div class="slam" style="--a:0.35s;top:120px;font-size:64px;line-height:1;color:var(--white)">ТАСАВВУР <span class="emo">✨</span></div>
{matrix(250, 0.8, 13)}
<div class="fl" style="--a:1.2s;left:215px;top:530px;font-size:90px">🧑‍💻</div>
<div class="pill ok pop" style="--a:{Wp(P0, 'барномасоз'):.2f}s;top:640px;font-size:20px">ҲАКЕР 😎</div>''', whoosh=False)
flash(0.35); sfx("hit", 0.35, 1.0); sfx("riser", 0.8, 0.35)
for k_ in range(13): sfx("tick2", 0.8 + k_ * 0.18, 0.25)
sfx("pop", Wp(P0, 'барномасоз'), 0.6)

# ===== A2: «МАН ДАРОМАДАМ!» =====
t_dar = Wp(P1, 'даромадам')
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''{KICK("ТАСАВВУР")}
{matrix(150, P1['start'], 9)}
<div class="slam shake" style="--a:{t_dar:.2f}s;top:360px;font:900 40px var(--mono);color:var(--ok);text-shadow:0 0 20px var(--ok)">&gt; ACCESS GRANTED</div>
<div class="card pop" style="--a:{t_dar:.2f}s;left:60px;right:60px;top:450px;text-align:center;font:800 24px Inter;color:var(--white)">«Ман даромадам!» 😎</div>''')
flash(t_dar); sfx("hit", t_dar, 1.0); sfx("chime", t_dar + 0.1, 0.8)

# ===== A3: ВОҚЕИЯТ =====
scene(P2['start'] - 0.05, T[0] - 0.1, f'''<div class="slam shake" style="--a:{P2['start']:.2f}s;top:230px;font-size:64px;line-height:1;color:var(--white)">ВОҚЕИЯТ</div>
<div class="fl" style="--a:{P2['start'] + 0.3:.2f}s;left:215px;top:400px;font-size:110px">😅</div>''')
flash(P2['start']); sfx("hit", P2['start'], 1.0)

# ===== B: 9:00 (T0..T2) =====
t_run = T[1] - 0.2
scene(T[0] - 0.1, T[2] - 0.1, f'''{clock(130, T[0], "9:00")}
{ide(230, T[0] + 0.3, "app.js", code_ln(TYP(T[0] + 0.7, 1.3, BUG, BUG_RAW), 26) + code_ln(LOG, 26), term([tline(t_run, 'node app.js', '', False, 0.1), f'<div class="ln" style="height:22px;opacity:0;animation:fadein .1s {f(t_run + 0.3)} both;color:var(--text)">let a = 5 let b = 3</div><div class="ln" style="height:22px;opacity:0;animation:fadein .1s {f(t_run + 0.5)} both;color:var(--err);font-weight:900">          ^^^</div><div class="ln" style="height:22px;opacity:0;animation:fadein .1s {f(t_run + 0.7)} both;color:var(--err);font-weight:800">SyntaxError: Unexpected identifier</div>']))}
<div class="fl" style="--a:{T[1] + 0.3:.2f}s;left:225px;top:470px;font-size:80px">😤</div>
<div class="slam shake" style="--a:{T[1] + 0.1:.2f}s;top:580px;font-size:36px;color:var(--err)">КОР НАМЕКУНАД</div>''')
sfx("hit", T[0], 0.7); sfx("pop", T[0] + 0.3, 0.6); sfx("click", t_run, 0.8); flash(T[1] + 0.5); sfx("hit", T[1] + 0.5, 1.0)

# ===== C: 10:00 (T2..T5) =====
t_q = T[3]; t_g = T[4]
scene(T[2] - 0.1, T[5] - 0.1, f'''{clock(130, T[2], "10:00")}
<div class="card pop shake" style="--a:{T[2] + 0.2:.2f}s;left:30px;right:30px;top:230px;padding:14px;font:800 15px var(--mono);color:var(--err);border-color:var(--err)">SyntaxError:<br>Unexpected identifier 'let'</div>
<div class="h1 acc pop" style="--a:{t_q:.2f}s;top:360px;font-size:110px">?</div>
<div class="card pop" style="--a:{t_g:.2f}s;left:30px;right:30px;top:520px;padding:12px 16px;display:flex;align-items:center;gap:10px;border-radius:999px"><span class="emo" style="font-size:22px">🔍</span><span style="font:700 14px var(--mono);color:var(--white)">{TYP(t_g + 0.2, 0.7, "SyntaxError Unexpected identifier", "SyntaxError Unexpected identifier")}</span></div>
<div class="pill acc2 pop" style="--a:{t_g:.2f}s;top:600px;font-size:20px">Google</div>''')
sfx("hit", T[2], 0.7); flash(T[2] + 0.2); sfx("hit", T[2] + 0.2, 0.8); sfx("pop", t_q, 0.8); sfx("pop", t_g, 0.7)

# ===== D: 11:00 (T5..T6) =====
t_sc = [w for w in SN[5]['words'] if norm(w['w']).startswith('вергул')][0]['t0']
t_nq = [w for w in SN[5]['words'] if norm(w['w']).startswith('нуқтаву')][0]['t0']
BIG = '<span style="font-size:21px"><span class="k">let</span> <span class="p">a</span> = <span class="n">5</span><span style="display:inline-block;width:13px;height:30px;vertical-align:middle;background:rgba(244,135,113,.45);border-bottom:3px solid var(--err);opacity:0;animation:fadein .2s {tn} both"></span><span style="text-decoration:underline wavy var(--err);text-underline-offset:5px;text-decoration-color:transparent;animation:wavyon .2s {tn} forwards" class="k">let</span> <span class="p">b</span> = <span class="n">3</span></span>'.replace('{tn}', f(t_nq))
BIG2 = '<span style="font-size:21px"><span class="f">console</span>.<span class="f">log</span>(<span class="p">a</span> + <span class="p">b</span>)</span>'
scene(T[5] - 0.1, T[6] - 0.1, f'''{clock(110, T[5], "11:00")}
{ide(190, T[5] + 0.2, "app.js", code_ln(BIG, 38) + code_ln(BIG2, 38))}
<div class="fl" style="--a:{t_nq:.2f}s;left:122px;top:340px;font-size:44px;color:var(--err)">↑</div>
<div class="pill err pop shake" style="--a:{t_nq + 0.2:.2f}s;top:400px;font-size:22px;padding:10px 24px">тут «;» нест!</div>
<div class="pill acc2 pop shake" style="--a:{t_sc:.2f}s;top:480px;font:900 64px var(--mono);padding:8px 44px;color:#1E1E1E">;</div>''')
sfx("hit", T[5], 0.7); sfx("pop", T[5] + 0.2, 0.6); sfx("hit", t_nq, 0.9); sfx("pop", t_sc, 0.9)
# фикс: перерисовываем IDE после исправления
scene(T[6] - 0.1, T[7] - 0.1, f'''{clock(120, T[6], "11:00")}
{ide(210, T[6], "app.js", code_ln(FIX, 26) + code_ln(LOG, 26), term([tline(T[6] + 0.2, 'node app.js', '8 ✓', True, 0.5)]))}
<div class="slam" style="--a:{T[6] + 0.3:.2f}s;top:470px;font-size:40px;color:var(--ok)">КОР МЕКУНАД! 🎉</div>''', whoosh=False)
flash(T[6] + 0.7); sfx("ding", T[6] + 0.7, 1.0); sfx("chime", T[6] + 0.8, 0.8)

# ===== E: ХАТО — ҶУСТУҶӮ — ИСЛОҲ (T7..T8) =====
def stp(k, emo, txt, ta, col):
    sfx("pop", ta, 0.7)
    return f'<div class="rrow pop" style="--a:{ta:.2f}s;position:absolute;left:50px;right:50px;top:{170 + k * 100}px;padding:12px 18px"><span class="e emo" style="font-size:40px">{emo}</span><b style="font:900 28px Inter;color:{col}">{txt}</b></div>'
t_x, t_s2, t_i = WT(7, 'хато'), WT(7, 'ҷустуҷӯ'), WT(7, 'ислоҳ')
scene(T[7] - 0.1, T[8] - 0.1, f'''{KICK("БАРНОМАСОЗИИ ВОҚЕӢ")}
{stp(0, "🐞", "ХАТО", t_x, "var(--err)")}
{stp(1, "🔍", "ҶУСТУҶӮ", t_s2, "var(--purple)")}
{stp(2, "🔧", "ИСЛОҲ", t_i, "var(--ok)")}
<div class="pill acc2 pop" style="--a:{t_i + 0.4:.2f}s;top:500px;font-size:18px">бубин → санҷ → ислоҳ кун (дарси 8)</div>''')
sfx("hit", T[7], 0.7); sfx("chime", t_i + 0.2, 0.6)

# ===== F: ҲАТТО МУТАХАССИСОН (T8..T9) =====
t_m = WT(8, 'мутахассисон'); t_gg = [w for w in SN[8]['words'] if norm(w['w']).startswith('гугл')][0]['t0']
scene(T[8] - 0.1, T[9] - 0.1, f'''<div class="slam shake" style="--a:{T[8]:.2f}s;top:130px;font-size:46px;line-height:1.05;color:var(--white)">ҲАТТО<br><span class="acc">МУТАХАССИСОН</span></div>
<div class="fl" style="--a:{t_m:.2f}s;left:215px;top:320px;font-size:100px">🧑‍💼</div>
<div class="pill acc2 pop" style="--a:{t_gg:.2f}s;top:470px;font-size:24px;padding:12px 30px">🔍 Google</div>
<div class="fl" style="--a:{WT(8, 'хато'):.2f}s;left:225px;top:540px;font-size:70px">🐞</div>''')
flash(T[8]); sfx("hit", T[8], 1.0); sfx("pop", t_m, 0.7); sfx("pop", t_gg, 0.7); sfx("pop", WT(8, 'хато'), 0.7)

# ===== G: ШУМО ДАР РОҲИ ДУРУСТ (T9..T10) =====
scene(T[9] - 0.1, T[10] - 0.1, f'''<div class="slam shake" style="--a:{T[9]:.2f}s;top:150px;font-size:46px;line-height:1.05;color:var(--white)">ШУМО<br>ДАР РОҲИ<br><span class="acc" style="font-size:60px">ДУРУСТ</span><br>ҲАСТЕД</div>
<div class="fl" style="--a:{T[9] + 0.8:.2f}s;left:215px;top:520px;font-size:100px">💪</div>''')
flash(T[9]); sfx("hit", T[9], 1.0); sfx("chime", T[9] + 0.6, 0.8); sfx("pop", T[9] + 0.8, 0.7)

# ===== H: САВОЛ (T10..T12) =====
scene(T[10] - 0.1, T[12] - 0.1, f'''{KICK("САВОЛ")}
<div class="card pop pulse" style="--a:{T[10]:.2f}s;left:150px;width:240px;top:150px;text-align:center;padding:10px"><div style="font:900 150px/1.1 var(--mono);color:var(--purple)">;</div></div>
<div class="h1 pop" style="--a:{WT(10, 'шумо'):.2f}s;top:420px;font-size:44px">ШУМО ҲАМ?</div>
<div class="fl" style="--a:{T[11]:.2f}s;left:225px;top:520px;font-size:80px">👇</div>''')
sfx("hit", T[10], 0.7); sfx("pop", WT(10, 'шумо'), 0.8); sfx("pop", T[11], 0.8)

# ===== I: ОБУНА (T12..END) =====
scene(T[12] - 0.1, END + 5, f'''{KICK("БАРНОМАСОЗӢ")}
<div class="fl" style="--a:{T[12] + 0.1:.2f}s;left:215px;top:200px;font-size:100px">🔔</div>
<div class="pill acc2 pop pulse" style="--a:{WT(12, 'обуна'):.2f}s;top:380px;font-size:26px;padding:14px 34px">Обуна шавед</div>''')
flash(T[12] + 0.1); sfx("hit", T[12] + 0.1, 0.8); sfx("pop", WT(12, 'обуна'), 0.9); sfx("ding", WT(12, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
