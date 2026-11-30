# Ролик «Калкулятор, қисми 1» — стили «VS Code Dark + бунафш». Тайминг: timelineA.json.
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
KW = {"калкулятор", "функсия", "амал", "ҷамъ", "тарҳ", "зарб", "тақсим", "ҷавоб", "рақам", "тугма"}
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

KICK = lambda txt, top=104: f'<div class="kicker" style="top:{top}px">{txt}</div>'
p0, p1, p2 = PRE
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

# ===== A: ХУК =====
t_sh = WT(-1, "шаст", src=p0) if False else [w for w in p0['words'] if norm(w['w']).startswith('шаст')][0]['t0']
scene(0, p2['start'] - 0.1, f'''{KICK("КАЛКУЛЯТОР · 1")}
{calc(150, 0.3, f'12 × 5<span style="opacity:0;animation:fadein .1s {f(t_sh)} both"> = 60</span>')}
<div class="pill ok pop" style="--a:{p1['start'] + 0.3:.2f}s;top:560px;font-size:20px;padding:11px 26px">калкулятор ҳисоб мекунад ✓</div>''', whoosh=False)
sfx("hit", 0.3, 0.7); sfx("click", 0.8, 0.7); sfx("ding", t_sh, 0.8); sfx("chime", t_sh + 0.05, 0.6); sfx("pop", p1['start'] + 0.3, 0.6)
scene(p2['start'] - 0.1, T[0] - 0.1, f'''<div class="slam" style="--a:{p2['start']:.2f}s;top:230px;font-size:42px;color:var(--white)">МО ОНРО<br><span class="acc">ХУДАМОН МЕСОЗЕМ</span></div>
<div class="fl" style="--a:{p2['start'] + 0.4:.2f}s;left:222px;top:420px;font-size:90px">🛠️</div>''')
sfx("hit", p2['start'], 0.8); sfx("chime", p2['start'] + 0.4, 0.6)

# ===== B: ҚИСМИ 1 (T0..T1) =====
scene(T[0] - 0.1, T[1] - 0.1, f'''<div class="slam" style="--a:{T[0]:.2f}s;top:230px;font-size:38px;color:var(--white)">КАЛКУЛЯТОР</div>
<div class="h1 acc pop" style="--a:{T[0] + 0.3:.2f}s;top:300px;font-size:70px">қисми 1</div>
<div class="fl" style="--a:{T[0] + 0.5:.2f}s;left:222px;top:440px;font-size:80px">🧮</div>''')
sfx("hit", T[0], 0.9); sfx("pop", T[0] + 0.3, 0.7)

# ===== C: ТУГМАҲО (T1..T3) =====
ops = {"+": WT(2, "ҷамъ"), "−": WT(2, "тарҳ"), "×": WT(2, "зарб"), "÷": WT(2, "тақсим")}
scene(T[1] - 0.1, T[3] - 0.1, f'''{KICK("КАЛКУЛЯТОРИ ТЕЛЕФОН")}
{calc(150, T[1] + 0.1, "0", hl=ops)}
<div class="pill pop" style="--a:{T[2]:.2f}s;top:560px;font-size:16px;border-color:var(--purple);color:var(--purple)">ҳар тугма — як кор</div>''')
sfx("pop", T[1] + 0.1, 0.6)
for k_, t_ in ops.items(): sfx("click", t_, 0.7); sfx("pop", t_ + 0.05, 0.4)

# ===== D: ҲАР АМАЛ — ЯК ФУНКСИЯ (T3..T7) =====
scene(T[3] - 0.1, T[7] - 0.1, f'''{KICK("ДАР БАРНОМАСОЗӢ ҲАМ")}
<div class="h1 pop" style="--a:{T[4]:.2f}s;top:150px;font-size:40px">ҲАР АМАЛ —</div>
<div class="h1 acc pop" style="--a:{WT(4, 'функсия'):.2f}s;top:210px;font-size:56px">ЯК ФУНКСИЯ</div>
<div class="pill pop" style="--a:{T[5]:.2f}s;top:330px;font-size:16px;border-color:var(--purple);color:var(--purple)">дарси 5 · функсия</div>
<div class="abs pop" style="--a:{T[6]:.2f}s;left:30px;top:400px;font:800 22px var(--mono);color:var(--par)">a, b</div>
<div class="abs fade" style="--a:{T[6] + 0.2:.2f}s;left:110px;top:396px;font-size:34px;color:var(--purple)">→</div>
<div class="card pop" style="--a:{T[6] + 0.3:.2f}s;left:160px;width:140px;top:380px;text-align:center;padding:14px"><div class="emo" style="font-size:38px">⚙️</div><div style="font:800 12px var(--mono);color:var(--muted)">функсия</div></div>
<div class="abs fade" style="--a:{T[6] + 0.5:.2f}s;left:312px;top:396px;font-size:34px;color:var(--purple)">→</div>
<div class="abs pop" style="--a:{WT(6, 'ҷавоб'):.2f}s;left:372px;top:400px;font:800 22px var(--mono);color:var(--ok)">ҷавоб</div>''')
sfx("hit", T[4], 0.7); sfx("pop", WT(4, 'функсия'), 0.8); sfx("pop", T[5], 0.6)
for d_ in (0, 0.3, 0.5): sfx("pop", T[6] + d_, 0.5)
sfx("pop", WT(6, 'ҷавоб'), 0.7)

# ===== E: ЧОР ФУНКСИЯ (T7..T12) =====
def fn(name, op, a_kw=""):
    return (f'<span class="k">function</span> <span class="f">{name}</span>(<span class="p">a</span>, <span class="p">b</span>) {{ <span class="c">return</span> <span class="p">a</span> {op} <span class="p">b</span>; }}',
            f'function {name}(a, b) {{ return a {op.replace("&minus;","-")} b; }}')
rows = [("add", "+", T[7] + 0.7, 2.4), ("sub", "-", T[8] + 0.2, 1.0), ("mul", "*", T[9] + 0.2, 1.0), ("div", "/", T[10] + 0.2, 1.0)]
lines_html = ""
for name, op, ta, dur in rows:
    h_, raw_ = fn(name, op)
    lines_html += code_ln(TYP(ta, dur, h_, raw_), 26)
sym = {"add": "+", "sub": "−", "mul": "×", "div": "÷"}
badges = "".join(f'<div class="pill acc2 pop" style="--a:{ta + dur:.2f}s;left:auto;right:36px;margin:0;top:{191 + k * 26}px;font-size:13px;padding:2px 12px">{sym[n]}</div>' for k, (n, op, ta, dur) in enumerate(rows))
for n, op, ta, dur in rows: sfx("pop", ta + dur, 0.55)
scene(T[7] - 0.1, T[12] - 0.1, f'''{KICK("ЧОР ФУНКСИЯ")}
{ide(150, T[7], "calc.js", lines_html.replace('class="ln"', 'class="ln"'))}
{badges}
<div class="pill pop" style="--a:{T[11]:.2f}s;top:460px;font-size:16px;border-color:var(--purple);color:var(--purple)">ду рақам → ҷавоб</div>''')
sfx("pop", T[7], 0.6); sfx("pop", T[11], 0.6)

# ===== F: САНҶИШ (T12..T17) =====
tl_ = []
res = [(13, 'add(12, 5)', '17', "ҳабдаҳ"), (14, 'sub(12, 5)', '7', "ҳафт"), (15, 'mul(12, 5)', '60', "шаст"), (16, 'div(20, 4)', '5', "панҷ")]
for si, cmd, out, w_ in res:
    ta = T[si] + 0.1; tr = WT(si, w_)
    tl_.append(tline(ta, cmd.replace('(', '(').replace(')', ')'), out, True, max(0.3, tr - ta)))
    sfx("click", ta, 0.6); sfx("ding", tr, 0.6)
codeall = "".join(code_ln(fn(n, o)[0], 22) for n, o in [("add", "+"), ("sub", "-"), ("mul", "*"), ("div", "/")])
scene(T[12] - 0.1, T[17] - 0.1, f'''{KICK("АКНУН САНҶЕМ")}
{ide(150, T[12], "calc.js", codeall, term(tl_))}
<div class="h1 acc pop" style="--a:{WT(15, 'шаст'):.2f}s;top:470px;font-size:64px">60!</div>''')
sfx("pop", T[12], 0.6); sfx("hit", WT(15, 'шаст'), 0.8); sfx("pop", WT(15, 'шаст'), 0.6)

# ===== G: ЯК БОР НАВИШТЕМ (T17..T18) =====
rr = [('mul(2, 3)', '6', 0.2), ('mul(10, 10)', '100', 1.7), ('mul(7, 8)', '56', 3.2)]
scene(T[17] - 0.1, T[18] - 0.1, f'''{KICK("ЯК БОР — БОРҲО")}
{ide(150, T[17], "calc.js", code_ln(fn("mul", "*")[0]), term([tline(T[17] + a_, c_, o_, True, 0.5) for c_, o_, a_ in rr]))}
<div class="pill acc2 pop" style="--a:{T[17] + 0.5:.2f}s;top:330px;font-size:16px">як функсия — рақамҳои гуногун</div>''')
sfx("pop", T[17], 0.6)
for c_, o_, a_ in rr: sfx("click", T[17] + a_, 0.5); sfx("ding", T[17] + a_ + 0.5, 0.5)

# ===== H: ХУЛОСА (T18..T19) =====
scene(T[18] - 0.1, T[19] - 0.1, f'''{KICK("ХУЛОСА")}
<div class="h1 pop" style="--a:{T[18] + 0.05:.2f}s;top:190px;font-size:40px">КАЛКУЛЯТОР =</div>
<div class="h1 acc pop" style="--a:{WT(18, 'функсияҳо'):.2f}s;top:250px;font-size:46px">функсияҳо</div>
<div class="pill acc2 pop" style="--a:{WT(18, 'ҳар'):.2f}s;top:370px;font-size:18px">ҳар амал — як функсия</div>
<div class="abs fade" style="--a:{WT(18, 'ҳар') + 0.3:.2f}s;left:0;right:0;top:450px;text-align:center;font:900 40px var(--mono);color:var(--purple);letter-spacing:12px">+ − × ÷</div>''')
sfx("hit", T[18] + 0.05, 0.7); sfx("pop", WT(18, 'функсияҳо'), 0.7); sfx("pop", WT(18, 'ҳар'), 0.7); sfx("chime", WT(18, 'ҳар') + 0.3, 0.5)

# ===== I: САВОЛ (T19..T21) =====
scene(T[19] - 0.1, T[21] - 0.1, f'''{KICK("САНҶИШ")}
{ide(150, T[19] + 0.1, "calc.js", code_ln(fn("mul", "*")[0]), term([f'<div class="ln" style="height:24px"><span class="pr">&gt;</span> mul(<span class="n">7</span>, <span class="n">3</span>)</div>', '<div class="ln" style="height:24px;color:var(--purple);font-weight:900">???</div>']))}
<div class="h1 acc pop" style="--a:{T[19] + 1.0:.2f}s;top:340px;font-size:80px">?</div>
<div class="pill acc2 pop" style="--a:{T[20]:.2f}s;top:470px;font-size:18px">ҷавобро дар шарҳ нависед 👇</div>''')
sfx("hit", T[19] + 0.1, 0.6); sfx("pop", T[19] + 1.0, 0.8); sfx("pop", T[20], 0.7)

# ===== J: ҚИСМИ ОЯНДА (T21..T22) =====
scene(T[21] - 0.1, T[22] - 0.1, f'''{KICK("ҚИСМИ ОЯНДА")}
<div class="h1 pop" style="--a:{T[21] + 0.05:.2f}s;top:170px;font-size:40px">КАЛКУЛЯТОР</div>
<div class="h1 acc pop" style="--a:{WT(21, 'худаш'):.2f}s;top:230px;font-size:40px">худаш интихоб мекунад</div>
<div class="abs fade" style="--a:{T[21] + 0.3:.2f}s;left:0;right:0;top:360px;text-align:center;font:900 40px var(--mono);color:var(--purple);letter-spacing:12px">+ − × ÷</div>
<div class="fl" style="--a:{WT(21, 'амалро'):.2f}s;left:230px;top:440px;font:900 70px var(--mono);color:var(--pink)">?</div>''')
sfx("hit", T[21] + 0.05, 0.6); sfx("pop", WT(21, 'худаш'), 0.7); sfx("pop", WT(21, 'амалро'), 0.7)

# ===== K: ОБУНА (T22..END) =====
scene(T[22] - 0.1, END + 5, f'''{KICK("КАЛКУЛЯТОР")}
<div class="fl" style="--a:{T[22] + 0.1:.2f}s;left:222px;top:200px;font-size:90px">🧮</div>
<div class="pill acc2 pop" style="--a:{WT(22, 'обуна'):.2f}s;top:360px;font-size:22px;padding:12px 30px">🔔 Обуна шавед</div>''')
sfx("hit", T[22] + 0.1, 0.7); sfx("pop", WT(22, 'обуна'), 0.8); sfx("ding", WT(22, 'обуна') + 0.1, 0.6)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
