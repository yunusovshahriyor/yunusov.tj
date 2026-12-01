# Ролик «QR-код чӣ тавр кор мекунад?» — стили «VS Code Dark + бунафш», диққатҷалбкунанда. Тайминг: timelineA.json.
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
KW = {"qr-код", "qr", "код", "квадрат", "квадратҳо", "матн", "пайванд", "камера", "сиёҳ", "сафед", "захираи", "хатогӣ", "ҷопон", "аввалин"}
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

import qrcode
KICK = lambda txt, top=104: f'<div class="kicker" style="top:{top}px;font-size:14px">{txt}</div>'
P0, P1, P2 = PRE
FL = []
def flash(t): FL.append(f'<div class="flashov" style="--a:{t:.2f}s"></div>'); 
URL = "https://yunusov.tj"
_q = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H, border=0, box_size=1); _q.add_data(URL); _q.make(fit=True)
M = _q.get_matrix(); N = len(M); Q = 2  # тихая зона
VB = N + 2 * Q
def qr_svg(a=None, dt=0.05, logo=False, damage=False, rings=None, extra=""):
    rows = ""
    for r in range(N):
        rects = ""
        for c in range(N):
            if not M[r][c]: continue
            if logo and 11 <= r <= 17 and 11 <= c <= 17: continue
            rects += f'<rect x="{c + Q}" y="{r + Q}" width="1.02" height="1.02"/>'
        st = f' class="qrr" style="--a:{a + r * dt:.2f}s"' if a is not None else ''
        rows += f'<g{st}>{rects}</g>'
    cover = ""
    if logo:
        cx = Q + N / 2
        cover += f'<rect x="{Q + 11}" y="{Q + 11}" width="7" height="7" fill="#fff"/><circle cx="{cx}" cy="{cx}" r="3" fill="#BD93F9"/><text x="{cx}" y="{cx + 1.3}" text-anchor="middle" font-size="3.8" fill="#1E1E1E" font-family="Inter" font-weight="900">QR</text>'
    if damage:
        for (x, y, w, h, t_) in damage:
            cover += f'<rect x="{Q + x}" y="{Q + y}" width="{w}" height="{h}" fill="#FF79C6" opacity="0" style="animation:fadein .15s {t_:.2f}s forwards"/>'
    rg = ""
    for (x, y, t_) in (rings or []):
        rg += f'<rect class="fr" x="{Q + x - 0.7}" y="{Q + y - 0.7}" width="8.4" height="8.4" rx="1" style="--a:{t_:.2f}s"/>'
    return f'<svg viewBox="0 0 {VB} {VB}" xmlns="http://www.w3.org/2000/svg"><rect width="{VB}" height="{VB}" fill="#fff"/><g fill="#111">{rows}</g>{cover}{rg}{extra}</svg>'
def qrbox(top, size, a, cls="pop", svg=None, left=None, style="", inner=""):
    left = (540 - size) // 2 if left is None else left
    return f'<div class="qrbox {cls}" style="--a:{a:.2f}s;top:{top}px;left:{left}px;width:{size}px;height:{size}px;{style}">{svg or qr_svg()}{inner}</div>'
W0 = lambda pre: [w for w in P0['words'] if norm(w['w']).startswith(pre)][0]['t0']

# ===== A1: ХУК — ТАЪРИХ (0..«ҳоло») =====
t_jp, t_car, t_kod, t_now, t_day = W0('ҷопон'), W0('мошин'), W0('коди'), W0('ҳоло'), W0('ҳар')
scene(0, t_now - 0.1, f'''{KICK("ТАЪРИХ")}
<div class="slam" style="--a:0.35s;top:120px;font-size:150px;line-height:1"><span class="acc">1994</span></div>
<div class="pill err pop" style="--a:{t_jp:.2f}s;top:315px;font-size:24px;padding:12px 30px">🇯🇵 ҶОПОН</div>
<div class="fl" style="--a:{t_car:.2f}s;left:120px;top:390px;font-size:90px">🚗</div>
<div class="fl" style="--a:{t_car + 0.3:.2f}s;left:240px;top:410px;font-size:70px">📦</div>
<div class="fl" style="--a:{t_car + 0.6:.2f}s;left:340px;top:390px;font-size:90px">🏭</div>
<div class="slam" style="--a:{t_kod:.2f}s;top:520px;font-size:56px;color:var(--white)">КОДИ <span class="acc">НАВ!</span></div>''', whoosh=False)
flash(0.35); sfx("hit", 0.35, 1.0); sfx("pop", t_jp, 0.7); sfx("pop", t_car, 0.6); sfx("pop", t_car + 0.3, 0.6); sfx("pop", t_car + 0.6, 0.6); flash(t_kod); sfx("hit", t_kod, 0.9)

# ===== A2: «ВА ҲОЛО ШУМО ОНРО ҲАР РӮЗ…» =====
scene(t_now - 0.1, P1['start'] - 0.05, f'''{KICK("ВА ҲОЛО")}
{qrbox(140, 330, t_now, "pop pulse", qr_svg(), style="")}
<div class="pill acc2 pop" style="--a:{t_day:.2f}s;top:520px;font-size:24px;padding:12px 30px">ҲАР РӮЗ 📲</div>
<div class="fl" style="--a:{t_day + 0.2:.2f}s;left:80px;top:590px;font-size:50px">☕</div>
<div class="fl" style="--a:{t_day + 0.4:.2f}s;left:230px;top:590px;font-size:50px">🛒</div>
<div class="fl" style="--a:{t_day + 0.6:.2f}s;left:380px;top:590px;font-size:50px">🎫</div>''')
flash(t_now); sfx("hit", t_now, 0.8); sfx("pop", t_day, 0.8)
for k_ in range(3): sfx("pop", t_day + 0.2 + 0.2 * k_, 0.5)

# ===== A3: «ОН QR-КОД ҲАСТ» =====
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''{qrbox(110, 330, P1['start'] - 0.05, "pulse", qr_svg())}
<div class="slam shake" style="--a:{P1['start']:.2f}s;top:480px;font-size:70px;line-height:1.05;color:var(--white)">ОН<br><span class="acc">QR-КОД!</span></div>''', whoosh=False)
flash(P1['start']); sfx("hit", P1['start'], 1.0); sfx("chime", P1['start'] + 0.1, 0.7)

# ===== A4: САРЛАВҲА =====
scene(P2['start'] - 0.05, T[0] - 0.1, f'''<div class="slam shake" style="--a:{P2['start']:.2f}s;top:200px;font-size:58px;line-height:1.05;color:var(--white)">ЧӢ ТАВР<br><span class="acc">КОР МЕКУНАД?</span></div>
<div class="fl" style="--a:{P2['start'] + 0.4:.2f}s;left:215px;top:440px;font-size:100px">🤔</div>''')
flash(P2['start']); sfx("hit", P2['start'], 1.0)

# ===== B: КОРХОНА (T0..T3) =====
t_boxes = [T[0] + 0.2 + k * 0.28 for k in range(9)]
bx = ""
for k, tb in enumerate(t_boxes):
    col, row = k % 3, k // 3
    bx += f'<div class="qrbox pop" style="--a:{tb:.2f}s;left:{70 + col * 140}px;top:{150 + row * 125}px;width:100px;height:100px;border-radius:12px">{qr_svg()}</div>'
    sfx("pop", tb, 0.45)
t_cam = T[1] + 0.2
scene(T[0] - 0.1, T[3] - 0.1, f'''{KICK("ДАР КОРХОНАИ МОШИНСОЗӢ")}
{bx}
<div class="fl" style="--a:{t_cam:.2f}s;left:20px;top:535px;font-size:70px">👷</div>
<div class="fl" style="--a:{t_cam + 0.3:.2f}s;left:110px;top:535px;font-size:70px">📷</div>
<div class="abs" style="left:70px;top:150px;width:420px;height:352px;overflow:hidden;pointer-events:none"><div class="scanline" style="--a:{t_cam + 0.4:.2f}s;--d:.9s;box-shadow:0 0 22px #FF79C6;height:5px"></div></div>
<div class="slam shake" style="--a:{T[2]:.2f}s;top:640px;font-size:30px;line-height:1.1;color:var(--white);z-index:3">ИН <span class="acc">АВВАЛИН QR-КОД</span> БУД 🏆</div>''')
flash(T[2]); sfx("hit", T[2], 1.0); sfx("chime", T[2] + 0.1, 0.8); sfx("pop", t_cam, 0.6); sfx("whoosh", t_cam + 0.4, 0.6); sfx("riser", t_cam, 0.3)

# ===== C: ХАТ БО РАНГ (T3..T5) =====
bits = [1, 0, 1, 1, 0, 0, 1, 0]
tb0 = T[4] + 0.6
bhtml = ""
for k, b_ in enumerate(bits):
    tb = tb0 + k * 0.15
    bhtml += f'<div class="bit {"k" if b_ else "w"}" style="--a:{tb:.2f}s;left:{50 + k * 54}px;top:260px">{b_}</div>'
    sfx("key", tb, 0.5)
t_blk, t_one, t_wht, t_zero = WT(4, "сиёҳ"), WT(4, "рақами"), WT(4, "сафед"), WT(4, "сифр")
scene(T[3] - 0.1, T[5] - 0.1, f'''{KICK("АКНУН БУБИНЕД")}
<div class="h1 pop" style="--a:{T[4]:.2f}s;top:130px;font-size:42px;padding:0 20px">ХАТ <span class="acc">БО РАНГ</span></div>
{bhtml}
<div class="pill pop" style="--a:{t_blk:.2f}s;top:360px;font-size:26px;left:40px;right:auto;margin:0;background:#111;color:#fff;border:2px solid #fff;padding:10px 24px">■ = 1</div>
<div class="pill pop" style="--a:{t_wht:.2f}s;top:360px;font-size:26px;left:auto;right:40px;margin:0;background:#fff;color:#111;border:2px solid #fff;padding:10px 24px">□ = 0</div>
<div class="fl" style="--a:{T[4] + 0.3:.2f}s;left:225px;top:450px;font-size:80px">✉️</div>''')
sfx("hit", T[3], 0.6); sfx("pop", T[4], 0.7); sfx("pop", t_blk, 0.7); sfx("pop", t_wht, 0.7)

# ===== D: МАТН → КВАДРАТҲО (T5..T7) =====
t_sq = WT(5, "квадратҳои")
scene(T[5] - 0.1, T[7] - 0.1, f'''{KICK("QR-КОД = МАТН")}
<div class="card pop" style="--a:{T[5]:.2f}s;left:50px;right:50px;top:140px;padding:10px 14px;text-align:center;font:800 19px var(--mono);color:var(--str)">{TYP(T[5] + 0.3, 1.4, URL, URL)}</div>
<div class="fl" style="--a:{T[5] + 1.8:.2f}s;left:240px;top:200px;font-size:40px;color:var(--purple)">↓</div>
{qrbox(255, 300, t_sq, "fade", qr_svg(a=t_sq, dt=0.12))}
<div class="pill acc2 pop" style="--a:{T[6]:.2f}s;top:580px;font-size:20px">🔗 пайванди сайт</div>''')
flash(T[5]); sfx("hit", T[5], 0.8); sfx("riser", t_sq, 0.35); sfx("pop", T[6], 0.7); sfx("chime", T[6] + 0.1, 0.5)

# ===== E: ҚАДАМИ 1 — КАМЕРА (T7..T10) =====
t_up, t_dn, t_bd, t_ok = WT(8, "боло"), WT(8, "поён"), WT(8, "ҳудуди"), WT(9, "мефаҳмад")
rings = [(0, 0, t_up), (N - 7, 0, t_dn), (0, N - 7, t_bd)]
scene(T[7] - 0.1, T[10] - 0.1, f'''{KICK("ҚАДАМИ 1 · КАМЕРА")}
<div class="slam" style="--a:{T[7]:.2f}s;top:120px;font-size:40px;color:var(--white)">📷 КАМЕРА <span class="acc">МЕГИРАД</span></div>
<div class="abs" style="left:0;top:0;width:540px;height:960px;rotate:-14deg;transform-origin:270px 440px;animation:untilt .5s cubic-bezier(.3,1.5,.5,1) {f(t_ok - 0.2)} forwards">
{qrbox(215, 280, T[7] + 0.2, "pop", qr_svg(rings=rings))}
</div>
<div class="viewfinder pop" style="--a:{T[7] + 0.2:.2f}s;left:110px;top:190px;width:320px;height:330px"><i></i><i></i><i></i><i></i></div>
<div class="pill ok pop" style="--a:{t_up:.2f}s;top:560px;font-size:17px;left:30px;right:auto;margin:0">боло ↖</div>
<div class="pill ok pop" style="--a:{t_dn:.2f}s;top:560px;font-size:17px;left:200px;right:auto;margin:0">поён ↗</div>
<div class="pill ok pop" style="--a:{t_bd:.2f}s;top:560px;font-size:17px;left:360px;right:auto;margin:0">ҳудуд ↙</div>
<div class="slam" style="--a:{t_ok:.2f}s;top:620px;font-size:34px;color:var(--ok)">ҲАТТО КАҶ — ФАҲМИД ✓</div>''')
sfx("hit", T[7], 0.8); sfx("pop", T[7] + 0.2, 0.6)
for t_ in (t_up, t_dn, t_bd): sfx("pop", t_, 0.7); sfx("click", t_, 0.6)
flash(t_ok); sfx("ding", t_ok, 0.9); sfx("whoosh", t_ok - 0.2, 0.6)

# ===== F: ҚАДАМИ 2 — ЯКУ СИФР (T10..T12) =====
r0, c0, K = 9, 9, 8
cells = ""
for r in range(K):
    for c in range(K):
        v = 1 if M[r0 + r][c0 + c] else 0
        ta = T[10] + 0.5 + (r * K + c) * 0.045
        cells += (f'<div class="bit {"k" if v else "w"}" style="--a:{ta:.2f}s;width:42px;height:42px;font-size:19px;line-height:38px;left:{60 + c * 46}px;top:{150 + r * 46}px">{v}</div>')
        if c == 0: sfx("tick2", ta, 0.3)
t_seq = WT(11, "якҳову")
scene(T[10] - 0.1, T[12] - 0.1, f'''{KICK("ҚАДАМИ 2 · БАРНОМА ЯКУ СИФРРО МЕХОНАД")}
{cells}
<div class="pill acc2 pop" style="--a:{T[11]:.2f}s;top:555px;font-size:22px">1 0 1 1 0 … → ✉️</div>
<div class="card pop" style="--a:{t_seq + 0.4:.2f}s;left:70px;right:70px;top:610px;padding:8px;text-align:center;font:800 18px var(--mono);color:var(--str)">{URL}</div>''')
sfx("hit", T[10], 0.6); sfx("riser", T[10] + 0.3, 0.3); sfx("pop", T[11], 0.7); sfx("chime", t_seq + 0.4, 0.6)

# ===== G: ҚАДАМИ 3 — ПАЙВАНД (T12..T14) =====
t_ask = WT(13, "кушоям"); t_site = WT(13, "сайтро")
scene(T[12] - 0.1, T[14] - 0.1, f'''{KICK("ҚАДАМИ 3 · ПАЙВАНД")}
<div class="slam" style="--a:{T[12]:.2f}s;top:120px;font-size:36px;color:var(--white)">МАТН = <span class="acc">ПАЙВАНД</span></div>
<div class="phone pop" style="--a:{T[12] + 0.2:.2f}s;top:200px">
 <div style="position:absolute;inset:0;background:#1d1d22"></div>
 <div style="position:absolute;left:30px;top:50px;width:180px;height:180px;border-radius:14px;overflow:hidden;animation:gone .2s {f(t_site)} forwards">{qr_svg()}</div>
 <div class="card pop" style="--a:{t_ask:.2f}s;position:absolute;left:14px;right:14px;top:250px;padding:14px;text-align:center;font:800 18px Inter;color:var(--white)">🔗 yunusov.tj<br><span class="gbtn pulse" style="--a:{t_ask:.2f}s;margin-top:8px;font-size:15px;padding:6px 20px">Кушоям?</span></div>
 <div style="position:absolute;inset:0;background:#fff;opacity:0;animation:fadein .3s {f(t_site)} both;color:#222;font:900 26px Inter;text-align:center;padding-top:150px">yunusov.tj<div style="font:600 14px Inter;margin-top:14px;color:#555">сайт кушода шуд ✅</div></div>
</div>''')
sfx("hit", T[12], 0.7); sfx("pop", T[12] + 0.2, 0.6); sfx("pop", t_ask, 0.8); sfx("ding", t_ask + 0.1, 0.6)
flash(t_site); sfx("whoosh", t_site, 0.7); sfx("chime", t_site + 0.1, 0.8)

# ===== H: ЗАХИРАИ ХАТОГӢ (T14..T15) =====
t_pic, t_bad, t_pct = WT(14, "миёнаш"), WT(14, "хароб"), WT(14, "сӣ")
dmg = [(9, 3, 3, 2, t_bad), (18, 12, 3, 3, t_bad + 0.25), (5, 20, 3, 2, t_bad + 0.5)]
scene(T[14] - 0.1, T[15] - 0.1, f'''{KICK("ЗАХИРАИ ХАТОГӢ")}
{qrbox(140, 320, T[14] + 0.1, "pop", qr_svg(logo=True, damage=dmg))}
<div class="slam shake" style="--a:{t_pct:.2f}s;top:520px;font-size:90px;line-height:1"><span class="acc">30%</span></div>
<div class="pill ok pop" style="--a:{t_pct + 0.5:.2f}s;top:640px;font-size:19px">ҳанӯз ҳам кор мекунад ✓</div>''')
sfx("hit", T[14], 0.6); sfx("pop", t_pic, 0.6); sfx("riser", t_bad - 0.2, 0.3)
for d_ in (0, 0.25, 0.5): sfx("hit", t_bad + d_, 0.5)
flash(t_pct); sfx("hit", t_pct, 1.0); sfx("ding", t_pct + 0.5, 0.7)

# ===== I: БАРНОМАСОЗ НАВИШТААСТ (T15..T16) =====
scene(T[15] - 0.1, T[16] - 0.1, f'''{KICK("ВА ҲАМАИ ИН")}
<div class="fl" style="--a:{T[15] + 0.2:.2f}s;left:215px;top:170px;font-size:110px">💻</div>
<div class="slam" style="--a:{WT(15, 'барномаест'):.2f}s;top:340px;font-size:44px;line-height:1.1;color:var(--white)">БАРНОМАЕСТ,<br><span class="acc">КИ БАРНОМАСОЗ<br>НАВИШТААСТ</span></div>''')
sfx("hit", T[15], 0.6); sfx("pop", T[15] + 0.2, 0.7); flash(WT(15, 'барномаест')); sfx("hit", WT(15, 'барномаест'), 0.9)

# ===== J: ХУЛОСА (T16..T17) =====
scene(T[16] - 0.1, T[17] - 0.1, f'''<div class="slam shake" style="--a:{T[16]:.2f}s;top:130px;font-size:56px;line-height:1.05;color:var(--white)">QR-КОД =<br><span class="acc">МАТН</span></div>
<div class="h1 pop" style="--a:{WT(16, 'квадратҳое'):.2f}s;top:310px;font-size:34px;padding:0 20px">дар шакли <span class="acc">квадратҳо</span></div>
{qrbox(420, 200, T[16] + 0.4, "pop pulse", qr_svg())}''')
flash(T[16]); sfx("hit", T[16], 1.0); sfx("pop", WT(16, 'квадратҳое'), 0.7); sfx("chime", T[16] + 0.5, 0.7)

# ===== K: ОБУНА (T17..END) =====
scene(T[17] - 0.1, END + 5, f'''{KICK("БАРНОМАСОЗӢ")}
<div class="fl" style="--a:{T[17] + 0.1:.2f}s;left:215px;top:180px;font-size:100px">🔔</div>
<div class="pill acc2 pop pulse" style="--a:{WT(17, 'обуна'):.2f}s;top:360px;font-size:26px;padding:14px 34px">Обуна шавед</div>
{qrbox(470, 160, T[17] + 0.3, "pop", qr_svg())}''')
flash(T[17] + 0.1); sfx("hit", T[17] + 0.1, 0.8); sfx("pop", WT(17, 'обуна'), 0.9); sfx("ding", WT(17, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
