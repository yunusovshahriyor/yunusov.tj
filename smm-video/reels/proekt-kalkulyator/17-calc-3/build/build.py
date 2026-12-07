# Ролик «Калкулятор, қисми 3» — стили «VS Code Dark + бунафш», диққатҷалбкунанда. Тайминг: timelineA.json.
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
KW = {"калкулятор", "инфинити", "беохир", "сифр", "тақсим", "санҷиш", "хатогӣ", "банкомат", "амал", "рақам", "матн", "калк", "пешакӣ"}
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
def Wpre(src, pre): return [w for w in src['words'] if norm(w['w']).startswith(pre)][0]['t0']

# ===== A: ХУК =====
scene(0, P1['start'] - 0.05, f'''{KICK("КАЛКУЛЯТОР · 3")}
{calc(150, 0.3, '10 ÷ 0 = <span style="color:var(--pink)">?</span>')}
<div class="slam shake" style="--a:0.5s;top:560px;font-size:46px;line-height:1.05;color:var(--white)">ДАҲ ÷ СИФР<br><span class="acc">= ЧӢ?</span></div>
<div class="fl" style="--a:{Wpre(P0, 'мешавад'):.2f}s;left:225px;top:700px;font-size:60px">😱</div>''', whoosh=False)
flash(0.3); sfx("hit", 0.3, 1.0); sfx("pop", 0.5, 0.7); sfx("riser", 1.0, 0.3)

# ===== A2: ЁДАТОН ҲАСТ =====
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''{KICK("ДАР ҚИСМИ ГУЗАШТА ПУРСИДЕМ")}
{calc(150, P1['start'], '10 ÷ 0 = <span style="color:var(--pink)">?</span>')}
<div class="pill acc2 pop pulse" style="--a:{P1['start'] + 0.3:.2f}s;top:560px;font-size:22px;padding:12px 30px">қисми 2 → тизер</div>''', whoosh=False)
sfx("pop", P1['start'] + 0.3, 0.7)

# ===== A3: КАЛКУЛЯТОР · 3 =====
scene(P2['start'] - 0.05, T[0] - 0.1, f'''<div class="slam shake" style="--a:{P2['start']:.2f}s;top:220px;font-size:46px;line-height:1.05;color:var(--white)">КАЛКУЛЯТОР<br><span class="acc" style="font-size:80px">қисми 3</span></div>
<div class="fl" style="--a:{P2['start'] + 0.4:.2f}s;left:222px;top:470px;font-size:90px">🧮</div>''')
flash(P2['start']); sfx("hit", P2['start'], 1.0); sfx("chime", P2['start'] + 0.3, 0.7)

# ===== B: INFINITY (T0..T2) =====
t_inf = Wp(0, 'инфинити'); t_bi = Wp(0, 'беохир'); t_mm = Wp(1, 'математика'); t_no = Wp(1, 'мумкин')
scene(T[0] - 0.1, T[2] - 0.1, f'''{KICK("КОМПЮТЕР МЕГӮЯД")}
{calc(150, T[0], f'<span style="opacity:0;animation:fadein .1s {f(t_inf)} both;color:var(--err);font-size:30px">Infinity</span>')}
<div class="slam shake" style="--a:{t_inf:.2f}s;top:440px;font-size:90px;line-height:1;color:var(--err)">∞</div>
<div class="pill pop" style="--a:{t_bi:.2f}s;top:560px;font-size:20px">беохир</div>
<div class="card pop" style="--a:{t_mm:.2f}s;left:40px;right:40px;top:630px;text-align:center;padding:10px;font:800 18px Inter;color:var(--white)">МАТЕМАТИКА: <span style="color:var(--err)">МУМКИН НЕСТ 🚫</span></div>''')
flash(t_inf); sfx("hit", t_inf, 1.0); sfx("pop", t_bi, 0.7); sfx("pop", t_mm, 0.7); flash(t_no); sfx("hit", t_no, 0.8)

# ===== C: БАНКОМАТ (T2..T4) =====
t_atm_msg = Wp(3, 'сабабашро')
scene(T[2] - 0.1, T[4] - 0.1, f'''{KICK("БАНКОМАТ")}
<div class="fl" style="--a:{T[2]:.2f}s;left:215px;top:150px;font-size:110px">🏧</div>
<div class="card pop" style="--a:{Wp(3, 'бештар'):.2f}s;left:50px;right:50px;top:330px;text-align:center;padding:12px;font:800 20px Inter;color:var(--white)">🧑 «Аз ҳисоб бештар пул!» 💸</div>
<div class="card pop" style="--a:{Wp(3, 'пулро'):.2f}s;left:50px;right:50px;top:420px;text-align:center;padding:12px;font:800 20px Inter;color:var(--err)">🏧 пул намедиҳад ✗</div>
<div class="card pop shake" style="--a:{t_atm_msg:.2f}s;left:50px;right:50px;top:510px;text-align:center;padding:14px;font:800 22px Inter;color:var(--ok);border-color:var(--ok)">«Маблағ кофӣ нест» ✓</div>''')
sfx("hit", T[2], 0.7); sfx("pop", Wp(3, 'бештар'), 0.6); sfx("hit", Wp(3, 'пулро'), 0.7); sfx("ding", t_atm_msg, 0.8)

# ===== D: ПЕШ АЗ АМАЛ — САНҶИШ + div (T4..T7) =====
DIV = [
 ('<span class="k">function</span> <span class="f">div</span>(<span class="p">a</span>, <span class="p">b</span>) {', 'function div(a, b) {', T[5] + 0.3, 1.0),
 ('  <span class="c">if</span> (<span class="p">b</span> === <span class="n">0</span>) { <span class="c">return</span> <span class="s">"тақсим ба сифр мумкин нест"</span>; }', '  if (b === 0) { return "тақсим ба сифр мумкин нест"; }', Wp(5, 'агар'), 3.0),
 ('  <span class="c">return</span> <span class="p">a</span> / <span class="p">b</span>', '  return a / b', T[6] + 0.1, 0.9),
 ('}', '}', T[6] + 1.2, 0.2)]
dh = "".join(code_ln(TYP(ta, du, h_, r_), 26) for h_, r_, ta, du in DIV)
t_zero = Wp(5, 'сифр')
scene(T[4] - 0.1, T[7] - 0.1, f'''<div class="slam shake" style="--a:{T[4]:.2f}s;top:120px;font-size:34px;line-height:1.1;color:var(--white)">ПЕШ АЗ АМАЛ —<br><span class="acc" style="font-size:48px">САНҶИШ!</span></div>
{ide(260, T[5], "calc.js", dh)}
<div class="pill err pop" style="--a:{t_zero:.2f}s;top:470px;font-size:20px">b === 0 ?</div>
<div class="pill ok pop" style="--a:{Wp(5, 'ҷавоб'):.2f}s;top:530px;font-size:18px">ҷавоб медиҳем ✓</div>
<div class="pill pop" style="--a:{T[6] + 0.1:.2f}s;top:590px;font-size:18px;border-color:var(--purple);color:var(--purple)">вагарна — тақсим</div>''')
flash(T[4]); sfx("hit", T[4], 1.0); sfx("pop", T[5], 0.6); sfx("hit", t_zero, 0.8); sfx("pop", Wp(5, 'ҷавоб'), 0.7); sfx("pop", T[6] + 0.1, 0.6)

# ===== E: ХАТОГИИ 2 — МАТН (T7..T10) =====
t_str = Wp(9, 'ҳамчун'); t_five = Wp(9, 'панҷ')
scene(T[7] - 0.1, T[10] - 0.1, f'''{KICK("ХАТОГИИ ДУЮМ")}
<div class="slam shake" style="--a:{T[7]:.2f}s;top:120px;font-size:34px;line-height:1.1;color:var(--white)">БА ҶОИ РАҚАМ<br><span class="acc" style="font-size:44px">МАТН ОЯД</span></div>
<div class="card pop" style="--a:{T[8]:.2f}s;left:70px;right:70px;top:290px;text-align:center;padding:18px;font:900 40px var(--mono);color:var(--white)"><span class="s">"2"</span> + <span class="n">3</span></div>
<div class="pill pop" style="--a:{Wp(8, 'дарси'):.2f}s;top:400px;font-size:17px;border-color:var(--purple);color:var(--purple)">дарси 8 · матн + рақам</div>
<div class="fl" style="--a:{Wp(9, 'ҷавоб'):.2f}s;left:240px;top:450px;font-size:44px;color:var(--purple)">↓</div>
<div class="card pop shake" style="--a:{Wp(9, 'дусаду'):.2f}s;left:70px;right:70px;top:520px;text-align:center;padding:14px;font:900 44px var(--mono);color:var(--err);border-color:var(--err)">"23" ✗</div>
<div class="pill err pop" style="--a:{t_five:.2f}s;top:640px;font-size:24px;padding:10px 26px">на 5! 😱</div>''')
sfx("hit", T[7], 0.8); sfx("pop", T[8], 0.7); sfx("pop", Wp(8, 'дарси'), 0.6); flash(Wp(9, 'дусаду')); sfx("hit", Wp(9, 'дусаду'), 1.0); sfx("pop", t_five, 0.8)

# ===== F: typeof (T10..T11) =====
TY = [
 ('<span class="k">function</span> <span class="f">calc</span>(<span class="p">a</span>, <span class="p">op</span>, <span class="p">b</span>) {', 'function calc(a, op, b) {', T[10] + 0.1, 0.9),
 ('  <span class="c">if</span> (<span class="k">typeof</span> <span class="p">a</span> !== <span class="s">"number"</span> ||', '  if (typeof a !== "number" ||', Wp(10, 'агар'), 1.1),
 ('      <span class="k">typeof</span> <span class="p">b</span> !== <span class="s">"number"</span>) {', '      typeof b !== "number") {', Wp(10, 'эй') + 0.4, 1.0),
 ('    <span class="c">return</span> <span class="s">"рақам лозим аст"</span>; }', '    return "рақам лозим аст"; }', Wp(10, 'рақам') if False else T[10] + 2.9, 1.2)]
th = "".join(code_ln(TYP(ta, du, h_, r_), 26) for h_, r_, ta, du in TY)
scene(T[10] - 0.1, T[11] + 1.0, f'''{KICK("ХАТОГИИ ДУЮМРО МЕГИРЕМ")}
{ide(150, T[10], "calc.js", th)}
<div class="pill ok pop" style="--a:{T[10] + 4.3:.2f}s;top:370px;font-size:19px">typeof a ≠ «рақам» → паём ✓</div>''')
sfx("pop", T[10], 0.6); sfx("pop", T[10] + 4.3, 0.7)

# ===== G: САНҶИШ (T11..T15) =====
res = [(12, 'calc(10, <span class="s">"/"</span>, 0)', 'тақсим ба сифр мумкин нест', False, 'сифр'), (13, 'calc(<span class="s">"2"</span>, <span class="s">"+"</span>, 3)', 'рақам лозим аст', False, 'рақам'), (14, 'calc(10, <span class="s">"/"</span>, 4)', '2.5', True, 'дуву')]
tl_ = []
for si, cmd, out, ok_, w_ in res:
    ta = T[si] + 0.1; tr = Wp(si, w_) + 0.5 if si != 14 else Wp(si, w_)
    tl_.append(tline(ta, cmd, out, ok_, max(0.3, tr - ta)))
    sfx("click", ta, 0.6); sfx("ding" if ok_ else "hit", tr, 0.7)
scene(T[11] + 0.9, T[15] - 0.1, f'''{KICK("САНҶЕМ")}
{ide(150, T[11] + 1.0, "calc.js", code_ln(TY[0][0].replace('{', '{ …'), 26), term(tl_))}
<div class="pill ok pop" style="--a:{Wp(14, 'ҳамааш'):.2f}s;top:420px;font-size:22px;padding:12px 30px">ҳамааш дуруст ✓</div>''')
sfx("pop", T[11] + 1.0, 0.6); sfx("chime", Wp(14, 'ҳамааш'), 0.7)

# ===== H: ПЕШАКӢ САНҶЕМ (T15..T16) =====
scene(T[15] - 0.1, T[16] - 0.1, f'''{KICK("КОМПЮТЕР")}
<div class="fl" style="--a:{T[15] + 0.1:.2f}s;left:130px;top:170px;font-size:90px">🤖</div>
<div class="fl" style="--a:{T[15] + 0.5:.2f}s;left:320px;top:190px;font-size:70px">🙈</div>
<div class="slam shake" style="--a:{Wp(15, 'мо'):.2f}s;top:400px;font-size:42px;line-height:1.05;color:var(--white)">МО БОЯД<br><span class="acc" style="font-size:54px">ПЕШАКӢ САНҶЕМ</span></div>
<div class="fl" style="--a:{Wp(15, 'санҷем'):.2f}s;left:225px;top:620px;font-size:70px">🛡️</div>''')
flash(Wp(15, 'мо')); sfx("hit", Wp(15, 'мо'), 0.9); sfx("pop", T[15] + 0.1, 0.6); sfx("pop", Wp(15, 'санҷем'), 0.7)

# ===== I: ХУЛОСА (T16..T17) =====
scene(T[16] - 0.1, T[17] - 0.1, f'''<div class="slam shake" style="--a:{T[16]:.2f}s;top:170px;font-size:50px;line-height:1.05;color:var(--white)">КАЛКУЛЯТОР</div>
<div class="h1 acc pop" style="--a:{Wp(16, 'амал'):.2f}s;top:260px;font-size:46px">= АМАЛ</div>
<div class="h1 acc pop" style="--a:{Wp(16, 'санҷиш'):.2f}s;top:330px;font-size:46px">+ САНҶИШ</div>''')
flash(T[16]); sfx("hit", T[16], 1.0); sfx("pop", Wp(16, 'амал'), 0.7); sfx("pop", Wp(16, 'санҷиш'), 0.7); sfx("chime", Wp(16, 'санҷиш') + 0.2, 0.6)

# ===== J: САВОЛ (T17..T19) =====
scene(T[17] - 0.1, T[19] - 0.1, f'''{KICK("САНҶИШ")}
{ide(150, T[17] + 0.1, "calc.js", code_ln(TY[0][0].replace('{', '{ …'), 26), term([f'<div class="ln" style="height:24px"><span class="pr">&gt;</span> calc(<span class="n">9</span>, <span class="s">"/"</span>, <span class="n">2</span>)</div>', '<div class="ln" style="height:24px;color:var(--purple);font-weight:900">???</div>']))}
<div class="h1 acc pop" style="--a:{T[17] + 1.0:.2f}s;top:340px;font-size:90px">?</div>
<div class="pill acc2 pop" style="--a:{T[18]:.2f}s;top:480px;font-size:18px">ҷавобро дар шарҳ нависед 👇</div>''')
sfx("hit", T[17] + 0.1, 0.6); sfx("pop", T[17] + 1.0, 0.8); sfx("pop", T[18], 0.7)

# ===== K: ҚИСМИ ОЯНДА (T19..T20) =====
scene(T[19] - 0.1, T[20] - 0.1, f'''<div class="slam shake" style="--a:{T[19]:.2f}s;top:120px;font-size:40px;line-height:1.05;color:var(--white)">ДАР ҚИСМИ ОЯНДА</div>
{calc(210, T[19] + 0.3, '12 × 5', hl={"×": Wp(19, 'тугмаҳо')})}
<div class="pill acc2 pop" style="--a:{Wp(19, 'намуд'):.2f}s;top:640px;font-size:20px;padding:12px 28px">🖥️ намуд + тугмаҳо</div>''')
flash(T[19]); sfx("hit", T[19], 0.9); sfx("pop", T[19] + 0.3, 0.6); sfx("click", Wp(19, 'тугмаҳо'), 0.8); sfx("pop", Wp(19, 'намуд'), 0.7)

# ===== L: ОБУНА (T20..END) =====
scene(T[20] - 0.1, END + 5, f'''{KICK("КАЛКУЛЯТОР")}
<div class="fl" style="--a:{T[20] + 0.1:.2f}s;left:215px;top:200px;font-size:100px">🔔</div>
<div class="pill acc2 pop pulse" style="--a:{Wp(20, 'обуна'):.2f}s;top:380px;font-size:26px;padding:14px 34px">Обуна шавед</div>''')
flash(T[20] + 0.1); sfx("hit", T[20] + 0.1, 0.8); sfx("pop", Wp(20, 'обуна'), 0.9); sfx("ding", Wp(20, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
