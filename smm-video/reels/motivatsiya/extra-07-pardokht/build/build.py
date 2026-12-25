# Ролик (мотиватсионӣ): extra-07-pardokht — стили «VS Code Dark + бунафш», диққатҷалбкунанда. Тайминг: timelineA.json.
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

import qrcode
def Wp(i, pre, nth=0): return [w for w in SN[i]['words'] if norm(w['w']).startswith(pre)][nth]['t0']
def Wpre(src, pre, nth=0): return [w for w in src['words'] if norm(w['w']).startswith(pre)][nth]['t0']
_q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, border=0, box_size=1); _q.add_data("DEMO-PAY"); _q.make(fit=True)
M = _q.get_matrix(); N = len(M); Q = 2; VB = N + 2 * Q
def qr_svg():
    r = "".join(f'<rect x="{c + Q}" y="{r_ + Q}" width="1.02" height="1.02"/>' for r_ in range(N) for c in range(N) if M[r_][c])
    return f'<svg viewBox="0 0 {VB} {VB}" xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;height:100%"><rect width="{VB}" height="{VB}" fill="#fff"/><g fill="#111">{r}</g></svg>'
def qrbox(top, size, a, cls="pop"):
    return f'<div class="qrbox {cls}" style="--a:{a:.2f}s;top:{top}px;left:{(540 - size) // 2}px;width:{size}px;height:{size}px">{qr_svg()}</div>'

# ===== A: ХУК =====
t_money, t_sec = Wpre(P0, 'пул'), Wpre(P0, 'сония')
scene(0, P1['start'] - 0.05, f'''{KICK("ПАРДОХТ")}
<div class="fl" style="--a:0.3s;left:14px;top:180px;font-size:70px">📱</div>
{qrbox(150, 220, 0.6)}
<div class="fl" style="--a:{t_money:.2f}s;left:410px;top:170px;font-size:70px">💸</div>
<div class="slam shake" style="--a:{t_sec:.2f}s;top:430px;font-size:80px;line-height:1;color:var(--white)">⏱ <span class="acc">1 с</span></div>''', whoosh=False)
flash(0.3); sfx("hit", 0.3, 0.8); sfx("pop", 0.6, 0.6); sfx("pop", t_money, 0.7); flash(t_sec); sfx("hit", t_sec, 1.0); sfx("ding", t_sec + 0.1, 0.8)
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''<div class="slam shake" style="--a:{P1['start']:.2f}s;top:260px;font-size:80px;line-height:1.05;color:var(--white)"><span class="acc">ЧӢ ТАВР?</span></div>
<div class="fl" style="--a:{P1['start'] + 0.3:.2f}s;left:215px;top:450px;font-size:100px">🤔</div>''', whoosh=False)
flash(P1['start']); sfx("hit", P1['start'], 1.0)
scene(P2['start'] - 0.05, T[0] - 0.1, f'''<div class="slam shake" style="--a:{P2['start']:.2f}s;top:200px;font-size:40px;line-height:1.05;color:var(--white)">ПАРДОХТ БО<br><span class="acc" style="font-size:56px">QR ВА КОРТ</span><br>ЧӢ ТАВР КОР МЕКУНАД?</div>
<div class="fl" style="--a:{P2['start'] + 0.4:.2f}s;left:215px;top:540px;font-size:90px">💳</div>''')
flash(P2['start']); sfx("hit", P2['start'], 1.0); sfx("chime", P2['start'] + 0.3, 0.7)

# ===== B: МАҒОЗА + СЕ ҚАДАМ (T0..T2) =====
scene(T[0] - 0.1, T[2] - 0.1, f'''{KICK("ДАР МАҒОЗА")}
<div class="fl" style="--a:{T[0] + 0.1:.2f}s;left:130px;top:170px;font-size:90px">🏪</div>
<div class="fl" style="--a:{T[0] + 0.5:.2f}s;left:310px;top:190px;font-size:80px">🛒</div>
<div class="slam shake" style="--a:{T[1]:.2f}s;top:400px;font-size:44px;line-height:1.05;color:var(--white)">ҲАМААШ<br><span class="acc" style="font-size:80px">3 ҚАДАМ</span></div>''')
sfx("pop", T[0] + 0.1, 0.6); sfx("pop", T[0] + 0.5, 0.6); flash(T[1]); sfx("hit", T[1], 1.0)

# ===== C: ҚАДАМИ 1 — ДАРХОСТ (T2..T5) =====
t_req, t_lock = Wp(3, 'терминал'), Wp(4, 'пинҳон')
scene(T[2] - 0.1, T[5] - 0.1, f'''{KICK("ҚАДАМИ 1 · ДАРХОСТ")}
<div class="fl" style="--a:{T[2]:.2f}s;left:40px;top:180px;font-size:80px">📱</div>
<div class="fl" style="--a:{T[3] + 0.5:.2f}s;left:215px;top:200px;font-size:60px;animation:popin .3s var(--a) both">✉️</div>
<div class="fl" style="--a:{T[3] + 1.0:.2f}s;left:400px;top:180px;font-size:80px">🏦</div>
<div class="pill pop" style="--a:{T[3] + 1.5:.2f}s;top:330px;font-size:18px;border-color:var(--purple);color:var(--purple)">маблағ + мағоза</div>
<div class="card pop shake" style="--a:{t_lock:.2f}s;left:110px;right:110px;top:420px;text-align:center;padding:14px;border-color:var(--ok)"><span class="emo" style="font-size:40px">🔒</span><div style="font:800 20px Inter;color:var(--white);margin-top:4px">пинҳон мефиристад</div></div>''')
sfx("hit", T[2], 0.7); sfx("pop", T[2], 0.6); sfx("whoosh", T[3] + 0.5, 0.6); sfx("pop", T[3] + 1.0, 0.6); sfx("pop", T[3] + 1.5, 0.6); flash(t_lock); sfx("ding", t_lock, 0.8)

# ===== D: ҚАДАМИ 2 — САНҶИШ (T5..T10) =====
def q(k, txt, ta): sfx("pop", ta, 0.6); sfx("ding", ta + 0.4, 0.4); return f'<div class="rrow pop" style="--a:{ta:.2f}s;position:absolute;left:40px;right:40px;top:{170 + k * 78}px;padding:10px 16px"><b style="font:800 20px Inter;color:var(--white)">{txt}</b><span style="margin-left:auto;font:900 28px var(--mono);color:var(--ok);opacity:0;animation:fadein .2s {f(ta + 0.4)} both">✓</span></div>'
t_ha, t_ne = Wp(9, 'ҳа'), Wp(9, 'не')
t_ha = [w for w in SN[9]['words'] if norm(w['w']) == 'ҳа'][0]['t0']
t_ne = [w for w in SN[9]['words'] if norm(w['w']) == 'не'][0]['t0']
scene(T[5] - 0.1, T[10] - 0.1, f'''{KICK("ҚАДАМИ 2 · САНҶИШ")}
<div class="fl" style="--a:{T[5]:.2f}s;left:215px;top:120px;font-size:50px">🏦</div>
{q(0, "Корт дуруст аст?", T[6] + 0.4)}
{q(1, "Пул кофӣ аст?", T[7])}
{q(2, "Худи шумо тасдиқ кардед?", T[8])}
<div class="pill ok pop shake" style="--a:{t_ha:.2f}s;top:440px;left:40px;right:auto;margin:0;font-size:24px;padding:12px 40px">ҳа ✓</div>
<div class="pill err pop shake" style="--a:{t_ne:.2f}s;top:440px;left:auto;right:40px;margin:0;font-size:24px;padding:12px 40px">не ✗</div>
<div class="card pop" style="--a:{T[9]:.2f}s;left:50px;right:50px;top:540px;text-align:center;padding:10px;font:700 17px Inter;color:var(--white)">агар пул кофӣ бошад → «ҳа»</div>''')
sfx("hit", T[5], 0.7); flash(t_ha); sfx("ding", t_ha, 0.9); sfx("hit", t_ne, 0.8)

# ===== E: ҚАДАМИ 3 — ҶАВОБ (T10..T12) =====
t_ok, t_no = Wp(11, 'қабул'), Wp(11, 'рад')
scene(T[10] - 0.1, T[12] - 0.1, f'''{KICK("ҚАДАМИ 3 · ҶАВОБ")}
<div class="phone pop" style="--a:{T[10]:.2f}s;top:150px;left:60px;width:190px;height:330px;border-radius:28px"><div style="position:absolute;inset:0;background:#102418"></div><div class="pop" style="--a:{t_ok:.2f}s;position:absolute;left:12px;right:12px;top:110px;text-align:center;font:900 26px Inter;color:var(--ok)">Қабул шуд<div style="font-size:60px;margin-top:10px">✅</div></div></div>
<div class="phone pop" style="--a:{t_no:.2f}s;top:150px;left:290px;width:190px;height:330px;border-radius:28px"><div style="position:absolute;inset:0;background:#2a1414"></div><div style="position:absolute;left:12px;right:12px;top:110px;text-align:center;font:900 26px Inter;color:var(--err)">Рад шуд<div style="font-size:60px;margin-top:10px">❌</div></div></div>
<div class="pill acc2 pop" style="--a:{Wp(11, 'сония'):.2f}s;top:540px;font-size:20px;padding:12px 30px">⏱ дар як сония</div>''')
sfx("hit", T[10], 0.7); flash(t_ok); sfx("ding", t_ok, 1.0); sfx("hit", t_no, 0.8); sfx("pop", Wp(11, 'сония'), 0.7)

# ===== F: РАҚАМИ БЕНАЗИР (T12..T13) =====
scene(T[12] - 0.1, T[13] - 0.1, f'''{KICK("ДУ БОР НЕ")}
<div class="card pop shake" style="--a:{T[12] + 0.3:.2f}s;left:80px;right:80px;top:170px;text-align:center;padding:20px"><div style="font:700 14px var(--mono);color:var(--muted);letter-spacing:2px">РАҚАМИ ПАРДОХТ</div><div style="font:900 52px var(--mono);color:var(--white);margin-top:6px">№ 48271</div></div>
<div class="pill err pop" style="--a:{Wp(12, 'ду'):.2f}s;top:360px;font-size:24px;padding:12px 30px">🚫 2 × ҳисоб нашавад</div>
<div class="fl" style="--a:{Wp(12, 'беназир'):.2f}s;left:225px;top:460px;font-size:70px">⭐</div>''')
sfx("hit", T[12], 0.7); sfx("pop", T[12] + 0.3, 0.8); sfx("hit", Wp(12, 'ду'), 0.8); sfx("chime", Wp(12, 'беназир'), 0.6)

# ===== G: ХУЛОСА (T13..T14) =====
scene(T[13] - 0.1, T[14] - 0.1, f'''<div class="slam shake" style="--a:{T[13]:.2f}s;top:140px;font-size:48px;line-height:1.05;color:var(--white)">ПАРДОХТ</div>
<div class="h1 acc pop" style="--a:{Wp(13, 'дархост'):.2f}s;top:230px;font-size:40px">= ДАРХОСТ</div>
<div class="h1 acc pop" style="--a:{Wp(13, 'санҷиш'):.2f}s;top:290px;font-size:40px">+ САНҶИШ</div>
<div class="h1 acc pop" style="--a:{Wp(13, 'ҷавоб'):.2f}s;top:350px;font-size:40px">+ ҶАВОБ</div>''')
flash(T[13]); sfx("hit", T[13], 1.0)
for w_ in ('дархост', 'санҷиш', 'ҷавоб'): sfx("pop", Wp(13, w_), 0.7)

# ===== H: БАРНОМАСОЗ (T14..T16) =====
scene(T[14] - 0.1, T[16] - 0.1, f'''{KICK("ИН ҚОИДАҲОРО КИ НАВИШТААСТ?")}
<div class="h1 acc pop" style="--a:{T[14] + 0.2:.2f}s;top:150px;font-size:100px">?</div>
<div class="fl" style="--a:{T[15] + 0.1:.2f}s;left:215px;top:300px;font-size:100px">🧑‍💻</div>
<div class="card pop" style="--a:{Wp(15, 'барномасоз'):.2f}s;left:40px;right:40px;top:450px;text-align:center;padding:14px"><div style="font:900 24px Inter;color:var(--purple)">БАРНОМАСОЗ</div><div style="font:700 17px Inter;color:var(--white);margin-top:6px">касе, ки ба компютер дастур менависад</div></div>''')
sfx("hit", T[14], 0.6); sfx("pop", T[14] + 0.2, 0.7); sfx("pop", T[15] + 0.1, 0.6); sfx("pop", Wp(15, 'барномасоз'), 0.8)

# ===== I: ҲАВАСМАНДКУНӢ (T16..T18) =====
scene(T[16] - 0.1, T[18] - 0.1, f'''<div class="slam shake" style="--a:{T[16]:.2f}s;top:140px;font-size:38px;line-height:1.1;color:var(--white)">ОДАМОНИ<br>ОДДӢ ИНРО<br>СОХТААНД</div>
<div class="slam shake" style="--a:{T[17]:.2f}s;top:370px;font-size:46px;line-height:1.05;color:var(--white)">ШУМО ҲАМ<br><span class="acc">МЕТАВОНЕД!</span></div>
<div class="fl" style="--a:{T[17] + 0.5:.2f}s;left:215px;top:560px;font-size:100px">💪</div>''')
flash(T[16]); sfx("hit", T[16], 0.9); flash(T[17]); sfx("hit", T[17], 1.0); sfx("chime", T[17] + 0.5, 0.8)

# ===== J: САВОЛ (T18..T20) =====
cards = [("💵", "нақд", 0.5), ("💳", "корт", 1.0), ("📲", "QR", 1.5)]
cc = "".join(f'<div class="card pop" style="--a:{T[18] + ta:.2f}s;left:{30 + k * 170}px;width:150px;top:200px;text-align:center;padding:16px 4px"><div class="emo" style="font-size:44px">{e}</div><b style="font:900 18px Inter;color:var(--white)">{n}</b></div>' for k, (e, n, ta) in enumerate(cards))
for k_ in range(3): sfx("pop", T[18] + 0.5 + k_ * 0.5, 0.6)
scene(T[18] - 0.1, T[20] - 0.1, f'''{KICK("САВОЛ")}{cc}
<div class="h1 acc pop" style="--a:{T[18] + 2.0:.2f}s;top:380px;font-size:90px">?</div>
<div class="fl" style="--a:{T[19]:.2f}s;left:225px;top:520px;font-size:80px">👇</div>''')
sfx("hit", T[18], 0.6); sfx("pop", T[19], 0.8)

# ===== K: ОБУНА =====
scene(T[20] - 0.1, END + 5, f'''{KICK("БАРНОМАСОЗИРО АЗ СИФР")}
<div class="fl" style="--a:{T[20] + 0.1:.2f}s;left:215px;top:180px;font-size:100px">🔔</div>
<div class="slam" style="--a:{Wp(20, 'бо'):.2f}s;top:340px;font-size:30px;line-height:1.1;color:var(--white)">БО ҲАМ ОҒОЗ МЕКУНЕМ</div>
<div class="pill acc2 pop pulse" style="--a:{Wp(20, 'обуна'):.2f}s;top:460px;font-size:26px;padding:14px 34px">Обуна шавед</div>''')
flash(T[20] + 0.1); sfx("hit", T[20] + 0.1, 0.8); sfx("pop", Wp(20, 'обуна'), 0.9); sfx("ding", Wp(20, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
