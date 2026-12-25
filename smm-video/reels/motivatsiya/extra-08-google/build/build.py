# Ролик (мотиватсионӣ): extra-08-google — стили «VS Code Dark + бунафш», диққатҷалбкунанда. Тайминг: timelineA.json.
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
KW = {"google", "каталог", "китобхона", "барномасоз", "пардохт", "дархост", "санҷиш", "ҷавоб", "корт", "qr", "қабул", "рад", "пул", "шумо"}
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

def Wp(i, pre, nth=0): return [w for w in SN[i]['words'] if norm(w['w']).startswith(pre)][nth]['t0']
def Wpre(src, pre, nth=0): return [w for w in src['words'] if norm(w['w']).startswith(pre)][nth]['t0']
FOOT = lambda a, txt: f'<div class="pill acc2 pop" style="--a:{a:.2f}s;top:640px;font-size:20px;padding:12px 28px">{txt}</div>'

# ===== A: ХУК =====
t_mil, t_sec = Wpre(P0, 'миллиард'), Wpre(P0, 'сония')
scene(0, P1['start'] - 0.05, f'''{KICK("GOOGLE")}
<div class="card pop" style="--a:0.3s;left:40px;right:40px;top:150px;padding:14px 20px;display:flex;align-items:center;gap:12px;border-radius:999px"><span class="emo" style="font-size:26px">🔍</span><span style="font:800 24px Inter;color:var(--white)">{TYP(1.0, 0.6, "нон", "нон")}</span></div>
<div class="slam shake" style="--a:{t_mil:.2f}s;top:290px;font-size:46px;line-height:1.05;color:var(--white)">МИЛЛИАРДҲО<br><span class="acc">САҲИФА</span></div>
<div class="slam shake" style="--a:{t_sec:.2f}s;top:470px;font-size:80px;line-height:1;color:var(--white)">⏱ <span class="acc">1 с</span></div>''', whoosh=False)
flash(0.3); sfx("hit", 0.3, 0.8); sfx("pop", 0.3, 0.6)
flash(t_mil); sfx("hit", t_mil, 1.0); flash(t_sec); sfx("hit", t_sec, 1.0); sfx("chime", t_sec + 0.1, 0.7)

# ===== A2 / A3 =====
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''<div class="slam shake" style="--a:{P1['start']:.2f}s;top:260px;font-size:80px;line-height:1.05;color:var(--white)"><span class="acc">ЧӢ ТАВР?</span></div>
<div class="fl" style="--a:{P1['start'] + 0.3:.2f}s;left:215px;top:450px;font-size:100px">🤔</div>''', whoosh=False)
flash(P1['start']); sfx("hit", P1['start'], 1.0)
scene(P2['start'] - 0.05, T[0] - 0.1, f'''<div class="slam shake" style="--a:{P2['start']:.2f}s;top:200px;font-size:42px;line-height:1.05;color:var(--white)">ЧӢ ТАВР<br><span class="acc" style="font-size:60px">GOOGLE</span><br>ҲАМАРО МЕЁБАД?</div>
<div class="fl" style="--a:{P2['start'] + 0.4:.2f}s;left:215px;top:520px;font-size:90px">🔍</div>''')
flash(P2['start']); sfx("hit", P2['start'], 1.0); sfx("chime", P2['start'] + 0.3, 0.7)

# ===== B: КИТОБХОНА (T0..T3) =====
books = "".join(f'<span class="fl" style="--a:{T[0] + 0.2 + k * 0.1:.2f}s;position:relative;display:inline-block;font-size:44px;margin:4px">{"📚" if k % 2 == 0 else "📖"}</span>' for k in range(12))
t_day = Wp(1, 'рӯз'); t_cat = Wp(2, 'каталог')
scene(T[0] - 0.1, T[3] - 0.1, f'''{KICK("КИТОБХОНА")}
<div class="abs" style="left:30px;right:30px;top:140px;text-align:center">{books}</div>
<div class="fl" style="--a:{T[1]:.2f}s;left:40px;top:340px;font-size:60px">🧑</div>
<div class="pill err pop" style="--a:{t_day:.2f}s;top:350px;left:130px;right:auto;margin:0;font-size:20px">ҳамаро гардед → як рӯз ❌</div>
<div class="card pop shake" style="--a:{t_cat:.2f}s;left:50px;right:50px;top:450px;text-align:center;padding:14px;border-color:var(--ok)"><div class="emo" style="font-size:40px">🗂️</div><div style="font:800 20px Inter;color:var(--white);margin-top:6px">каталог: шумора + раф ✓</div></div>''')
sfx("hit", T[0], 0.6); sfx("pop", T[1], 0.6); sfx("hit", t_day, 0.8); flash(t_cat); sfx("ding", t_cat, 0.9)

# ===== C: GOOGLE = КАТАЛОГ (T3..T5) =====
scene(T[3] - 0.1, T[5] - 0.1, f'''<div class="slam shake" style="--a:{T[3]:.2f}s;top:150px;font-size:34px;line-height:1.1;color:var(--white)">GOOGLE ҲАМ<br>ҲАМИН ТАВР</div>
<div class="pill err pop" style="--a:{Wp(4, 'намегардад'):.2f}s;top:330px;font-size:22px;padding:12px 28px">интернетро намегардад ✗</div>
<div class="card pop shake" style="--a:{Wp(4, 'каталоги'):.2f}s;left:50px;right:50px;top:420px;text-align:center;padding:16px;border-color:var(--ok)"><div class="emo" style="font-size:48px">🗂️</div><div style="font:900 24px Inter;color:var(--white);margin-top:6px">каталоги худро мекушояд ✓</div></div>''')
flash(T[3]); sfx("hit", T[3], 0.9); sfx("hit", Wp(4, 'намегардад'), 0.7); flash(Wp(4, 'каталоги')); sfx("ding", Wp(4, 'каталоги'), 0.9)

# ===== D: ҚАДАМИ 1 — ХОНДАН (T5..T7) =====
nodes = [(80, 190), (240, 150), (400, 210), (150, 330), (330, 340)]
edges = [(0, 1), (1, 2), (0, 3), (1, 4), (3, 4), (2, 4)]
svg = "".join(f'<line x1="{nodes[a][0] + 25}" y1="{nodes[a][1] + 25}" x2="{nodes[b][0] + 25}" y2="{nodes[b][1] + 25}" stroke="#BD93F9" stroke-width="2" stroke-dasharray="6 6" opacity=".7"/>' for a, b in edges)
pg = "".join(f'<div class="fl" style="--a:{T[5] + 0.3 + k * 0.15:.2f}s;left:{x}px;top:{y}px;font-size:50px">📄</div>' for k, (x, y) in enumerate(nodes))
hop = ""
for k, ni in enumerate([0, 1, 2, 4, 3]):
    x, y = nodes[ni]; ta = T[6] + 0.3 + k * 0.55
    hop += f'<div class="fl" style="--a:{ta:.2f}s;left:{x + 20}px;top:{y - 50}px;font-size:46px;animation:popin .3s var(--a) both,gone .2s {f(ta + 0.5)} forwards">🤖</div>'
    sfx("pop", ta, 0.45)
scene(T[5] - 0.1, T[7] - 0.1, f'''{KICK("ҚАДАМИ 1 · ХОНДАН")}
<svg class="abs" style="left:0;top:0;width:540px;height:520px">{svg}</svg>
{pg}{hop}
<div class="pill ok pop" style="--a:{T[6] + 0.2:.2f}s;top:520px;font-size:18px">роботҳо аз паси пайвандҳо мераванд</div>''')
sfx("hit", T[5], 0.7); sfx("riser", T[6], 0.3)

# ===== E: ҚАДАМИ 2 — КАТАЛОГ (T7..T10) =====
rowsT = [("нон", "📄📄📄", "3"), ("китоб", "📄📄", "2"), ("об", "📄📄📄📄", "4")]
rr = ""
t_non = Wp(9, 'нон')
for k, (w, p, n) in enumerate(rowsT):
    ta = T[8] + 0.4 + k * 0.7
    rr += f'<div class="rrow pop" style="--a:{ta:.2f}s;position:absolute;left:40px;right:40px;top:{170 + k * 85}px;padding:10px 16px"><b style="font:900 24px Inter;color:var(--white);width:110px">{w}</b><span style="font-size:20px;color:var(--purple)">→</span><span class="emo" style="font-size:26px;margin-left:8px">{p}</span><span style="margin-left:auto;font:900 22px var(--mono);color:var(--ok)">{n}</span></div>'
    sfx("pop", ta, 0.6)
scene(T[7] - 0.1, T[10] - 0.1, f'''{KICK("ҚАДАМИ 2 · КАТАЛОГ")}
{rr}
<div class="pill acc2 pop shake" style="--a:{t_non:.2f}s;top:460px;font-size:22px;padding:12px 30px">«нон» — се саҳифа ✓</div>''')
sfx("hit", T[7], 0.7); flash(t_non); sfx("hit", t_non, 0.8); sfx("chime", t_non + 0.1, 0.6)

# ===== F: ҚАДАМИ 3 — ТАРТИБ (T10..T12) =====
res = [("⭐⭐⭐", "муҳимтарин", T[11] + 0.3), ("⭐⭐", "муҳим", T[11] + 1.2), ("⭐", "камтар", T[11] + 2.1)]
rr = ""
for k, (st, lab, ta) in enumerate(res):
    rr += f'<div class="rrow pop" style="--a:{ta:.2f}s;position:absolute;left:40px;right:40px;top:{190 + k * 80}px;padding:10px 16px"><span class="emo" style="font-size:24px">{st}</span><b style="font:800 18px Inter;color:var(--white);margin-left:10px">{lab}</b><span style="margin-left:auto;font-size:22px">📄</span></div>'
    sfx("pop", ta, 0.6)
scene(T[10] - 0.1, T[12] - 0.1, f'''{KICK("ҚАДАМИ 3 · ТАРТИБ")}
<div class="slam shake" style="--a:{T[10]:.2f}s;top:140px;font-size:28px;color:var(--white)">МУҲИМТАРИН — <span class="acc">ДАР БОЛО</span></div>
{rr}
<div class="fl" style="--a:{Wp(11, 'боло'):.2f}s;left:430px;top:170px;font-size:40px;color:var(--ok)">↑</div>''')
sfx("hit", T[10], 0.7)

# ===== G: БАРНОМАСОЗ (T12..T14) =====
scene(T[12] - 0.1, T[14] - 0.1, f'''{KICK("ВА ҲАМАИ ИН?")}
<div class="slam shake" style="--a:{T[12]:.2f}s;top:130px;font-size:34px;line-height:1.1;color:var(--white)">ЧӢ ТАВР<br><span class="acc">СОХТА ШУДААСТ?</span></div>
<div class="fl" style="--a:{T[13] + 0.1:.2f}s;left:215px;top:290px;font-size:100px">🧑‍💻</div>
<div class="card pop" style="--a:{Wp(13, 'барномасоз'):.2f}s;left:40px;right:40px;top:440px;text-align:center;padding:14px"><div style="font:900 24px Inter;color:var(--purple)">БАРНОМАСОЗ</div><div style="font:700 17px Inter;color:var(--white);margin-top:6px">касе, ки ба компютер дастур менависад</div></div>''')
flash(T[12]); sfx("hit", T[12], 0.8); sfx("pop", T[13] + 0.1, 0.6); sfx("pop", Wp(13, 'барномасоз'), 0.8)

# ===== H: ШУМО ҲАМ МЕТАВОНЕД (T14..T16) =====
scene(T[14] - 0.1, T[16] - 0.1, f'''<div class="slam shake" style="--a:{T[14]:.2f}s;top:140px;font-size:38px;line-height:1.1;color:var(--white)">ОДАМОНИ<br>ОДДӢ ИНРО<br>СОХТААНД</div>
<div class="slam shake" style="--a:{T[15]:.2f}s;top:370px;font-size:46px;line-height:1.05;color:var(--white)">ШУМО ҲАМ<br><span class="acc">МЕТАВОНЕД!</span></div>
<div class="fl" style="--a:{T[15] + 0.5:.2f}s;left:215px;top:560px;font-size:100px">💪</div>''')
flash(T[14]); sfx("hit", T[14], 0.9); flash(T[15]); sfx("hit", T[15], 1.0); sfx("chime", T[15] + 0.5, 0.8)

# ===== I: САВОЛ (T16..T18) =====
scene(T[16] - 0.1, T[18] - 0.1, f'''{KICK("САВОЛ")}
<div class="card pop" style="--a:{T[16]:.2f}s;left:40px;right:40px;top:170px;padding:14px 20px;display:flex;align-items:center;gap:12px;border-radius:999px"><span class="emo" style="font-size:26px">🔍</span><span style="font:800 22px Inter;color:var(--muted)">охирин бор шумо чӣ пурсидед?</span></div>
<div class="h1 acc pop" style="--a:{T[16] + 0.8:.2f}s;top:290px;font-size:110px">?</div>
<div class="fl" style="--a:{T[17]:.2f}s;left:225px;top:480px;font-size:80px">👇</div>''')
sfx("hit", T[16], 0.6); sfx("pop", T[16] + 0.8, 0.8); sfx("pop", T[17], 0.8)

# ===== J: ОБУНА (T18..END) =====
scene(T[18] - 0.1, END + 5, f'''{KICK("БАРНОМАСОЗИРО АЗ СИФР")}
<div class="fl" style="--a:{T[18] + 0.1:.2f}s;left:215px;top:180px;font-size:100px">🔔</div>
<div class="slam" style="--a:{Wp(18, 'бо'):.2f}s;top:340px;font-size:30px;line-height:1.1;color:var(--white)">БО ҲАМ ОҒОЗ МЕКУНЕМ</div>
<div class="pill acc2 pop pulse" style="--a:{Wp(18, 'обуна'):.2f}s;top:460px;font-size:26px;padding:14px 34px">Обуна шавед</div>''')
flash(T[18] + 0.1); sfx("hit", T[18] + 0.1, 0.8); sfx("pop", Wp(18, 'обуна'), 0.9); sfx("ding", Wp(18, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
