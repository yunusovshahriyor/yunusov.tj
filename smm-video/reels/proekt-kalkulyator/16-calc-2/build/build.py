# Ролик «Калкулятор, қисми 2» — стили «VS Code Dark + бунафш». Тайминг: timelineA.json.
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
KW = {"калкулятор", "шарт", "функсия", "функсияҳо", "амал", "амали", "номаълум", "плюс", "минус", "зарб", "тақсим", "калк", "баробарӣ", "тугмаро"}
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

# ===== A: ХУК =====
t_btn = [w for w in P0['words'] if norm(w['w']).startswith('тугмаро')][0]['t0']
scene(0, P1['start'] - 0.05, f'''{KICK("КАЛКУЛЯТОР · 2")}
{calc(150, 0.3, '<span style="color:var(--pink)">?</span>', hl={"+": t_btn})}
<div class="fl" style="--a:{t_btn - 0.3:.2f}s;left:340px;top:330px;font-size:70px">👆</div>
<div class="slam" style="--a:0.5s;top:560px;font-size:34px;line-height:1.1;color:var(--white)">КАДОМ <span class="acc">ТУГМА?</span></div>''', whoosh=False)
flash(0.3); sfx("hit", 0.3, 0.9); sfx("click", t_btn, 0.8); sfx("pop", 0.5, 0.6)

# ===== A2: «ҚИСМИ ДУЮМ» =====
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''<div class="slam shake" style="--a:{P1['start']:.2f}s;top:220px;font-size:46px;line-height:1.05;color:var(--white)">КАЛКУЛЯТОР<br><span class="acc" style="font-size:80px">қисми 2</span></div>
<div class="fl" style="--a:{P1['start'] + 0.4:.2f}s;left:222px;top:470px;font-size:90px">🧮</div>''')
flash(P1['start']); sfx("hit", P1['start'], 1.0); sfx("chime", P1['start'] + 0.3, 0.7)

# ===== A3: РОҲНАМО (s2 .. T1) =====
t_r, t_l = WTe(0, 'рост'), WTe(0, 'чап')
scene(P2['start'] - 0.05, T[1] - 0.1, f'''{KICK("ЧОРРАҲА")}
<div class="fl" style="--a:{P2['start']:.2f}s;left:215px;top:150px;font-size:100px">🪧</div>
<div class="abs" style="left:268px;top:270px;width:6px;height:320px;background:repeating-linear-gradient(var(--line) 0 12px,transparent 12px 22px)"></div>
<div class="pill ok pop" style="--a:{t_r:.2f}s;top:330px;left:300px;right:auto;margin:0;font-size:22px;padding:12px 24px">як роҳ ➡️</div>
<div class="pill err pop" style="--a:{t_l:.2f}s;top:420px;left:30px;right:auto;margin:0;font-size:22px;padding:12px 24px">⬅️ дигар</div>''')
sfx("pop", P2['start'], 0.6); sfx("pop", t_r, 0.7); sfx("pop", t_l, 0.7)

# ===== A4: КАЛКУЛЯТОР ҲАМ ҲАМИН ТАВР (T1..T2) =====
t_op = WTe(1, 'амал')
fnn = [("+", "add", T[1] + 0.4), ("−", "sub", T[1] + 0.8), ("×", "mul", T[1] + 1.2), ("÷", "div", T[1] + 1.6)]
rowz = ""
for k, (s_, n_, ta) in enumerate(fnn):
    rowz += (f'<div class="rrow pop" style="--a:{ta:.2f}s;position:absolute;left:60px;right:60px;top:{170 + k * 78}px;padding:8px 16px"><span class="e" style="font:900 28px var(--mono);color:var(--purple);width:46px">{s_}</span><span style="font:800 20px var(--mono);color:var(--white)">→ {n_}()</span></div>')
    sfx("pop", ta, 0.55)
scene(T[1] - 0.1, T[2] - 0.1, f'''{KICK("КАЛКУЛЯТОР ҲАМ ҲАМИН ТАВР")}{rowz}
<div class="pill acc2 pop" style="--a:{WTe(1, 'интихоб') if False else T[1] + 2.4:.2f}s;top:520px;font-size:20px">роҳи худро интихоб мекунад</div>''')
sfx("hit", T[1], 0.6); sfx("chime", T[1] + 2.4, 0.6)

# ===== B: ҚИСМИ 1 + calc (T2..T4) =====
chips = ["add", "sub", "mul", "div"]
ch = ""
for k, n_ in enumerate(chips):
    ta = T[2] + 0.5 + k * 0.35
    ch += f'<div class="fcd pop" style="--a:{ta:.2f}s;left:{20 + k * 125}px;top:170px;width:112px;padding:10px 4px"><b style="font-size:15px">{n_}</b></div>'
    sfx("pop", ta, 0.55)
scene(T[2] - 0.1, T[4] - 0.1, f'''{KICK("ҚИСМИ 1 → ҚИСМИ 2")}{ch}
<div class="fl" style="--a:{T[3] + 0.2:.2f}s;left:240px;top:280px;font-size:50px;color:var(--purple)">↓</div>
<div class="card pop" style="--a:{WTe(3, 'калк'):.2f}s;left:60px;right:60px;top:350px;text-align:center;padding:18px"><div style="font:900 26px var(--mono);color:var(--white)"><span class="f">calc</span>(<span class="p">a</span>, <span class="p">op</span>, <span class="p">b</span>)</div><div style="font:700 14px Inter;color:var(--muted);margin-top:8px">ду рақам + амал</div></div>''')
sfx("hit", T[2], 0.6); sfx("hit", WTe(3, 'калк'), 0.9); flash(WTe(3, 'калк'))

# ===== C: КОД (T4..T12) =====
L = [
 ('<span class="k">function</span> <span class="f">calc</span>(<span class="p">a</span>, <span class="p">op</span>, <span class="p">b</span>) {', 'function calc(a, op, b) {', T[3] + 1.0, 1.6, None),
 ('  <span class="c">if</span> (<span class="p">op</span> === <span class="s">"+"</span>) { <span class="c">return</span> <span class="f">add</span>(<span class="p">a</span>, <span class="p">b</span>); }', '  if (op === "+") { return add(a, b); }', T[5] + 0.5, 1.7, "ҷамъ"),
 ('  <span class="c">else if</span> (<span class="p">op</span> === <span class="s">"-"</span>) { <span class="c">return</span> <span class="f">sub</span>(<span class="p">a</span>, <span class="p">b</span>); }', '  else if (op === "-") { return sub(a, b); }', T[6] + 0.3, 1.5, "тарҳ"),
 ('  <span class="c">else if</span> (<span class="p">op</span> === <span class="s">"*"</span>) { <span class="c">return</span> <span class="f">mul</span>(<span class="p">a</span>, <span class="p">b</span>); }', '  else if (op === "*") { return mul(a, b); }', T[7] + 0.3, 1.5, "зарб"),
 ('  <span class="c">else if</span> (<span class="p">op</span> === <span class="s">"/"</span>) { <span class="c">return</span> <span class="f">div</span>(<span class="p">a</span>, <span class="p">b</span>); }', '  else if (op === "/") { return div(a, b); }', T[8] + 0.3, 1.5, "тақсим"),
 ('  <span class="c">else</span> { <span class="c">return</span> <span class="s">"амали номаълум"</span>; }', '  else { return "амали номаълум"; }', T[9] + 0.6, 1.6, "⚠"),
 ('}', '}', T[9] + 2.4, 0.2, None)]
code_h = ""; bd = ""
for k, (h_, raw_, ta, dur, lab) in enumerate(L):
    code_h += code_ln(TYP(ta, dur, h_, raw_), 24)
    if lab:
        cls = "err" if lab == "⚠" else "ok"
        bd += f'<div class="pill {cls} pop" style="--a:{ta + dur:.2f}s;left:auto;right:30px;margin:0;top:{200 + k * 24}px;font-size:11px;padding:1px 10px">{lab}</div>'
        sfx("pop", ta + dur, 0.5)
t_eq = WTe(11, 'се')
scene(T[4] - 0.1, T[12] - 0.1, f'''{KICK("КОД")}
{ide(140, T[4], "calc.js", code_h)}
{bd}
<div class="pill pop" style="--a:{T[10]:.2f}s;top:400px;font-size:17px;border-color:var(--purple);color:var(--purple)">дарси 7 · муқоиса</div>
<div class="card pop" style="--a:{T[11]:.2f}s;left:40px;width:210px;top:460px;text-align:center;padding:12px"><div style="font:900 28px var(--mono);color:var(--err)">=</div><div style="font:700 13px Inter;color:var(--muted)">гузоштани қимат</div></div>
<div class="card pop" style="--a:{t_eq:.2f}s;left:290px;width:210px;top:460px;text-align:center;padding:12px"><div style="font:900 28px var(--mono);color:var(--ok)">===</div><div style="font:700 13px Inter;color:var(--muted)">муқоиса</div></div>''')
sfx("pop", T[4], 0.5); sfx("pop", T[10], 0.6); sfx("pop", T[11], 0.6); sfx("pop", t_eq, 0.8); sfx("chime", t_eq, 0.5)

# ===== D: САНҶИШ (T12..T16) =====
tl_ = []
res = [(13, 'calc(12, <span class="s">"+"</span>, 5)', '17', "ҳабдаҳ", True), (14, 'calc(12, <span class="s">"*"</span>, 5)', '60', "шаст", True), (15, 'calc(5, <span class="s">"%"</span>, 2)', 'амали номаълум', "амали", False)]
for si, cmd, out, w_, ok_ in res:
    ta = T[si] + 0.1; tr = WT(si, w_)
    tl_.append(tline(ta, cmd, out, ok_, max(0.3, tr - ta)))
    sfx("click", ta, 0.6); sfx("ding" if ok_ else "hit", tr, 0.6)
scene(T[12] - 0.1, T[16] - 0.1, f'''{KICK("САНҶЕМ")}
{ide(150, T[12], "calc.js", code_ln(L[0][0].replace('{', '{ …'), 24), term(tl_))}
<div class="h1 acc pop" style="--a:{WT(14, 'шаст'):.2f}s;top:420px;font-size:80px">60!</div>
<div class="pill err pop" style="--a:{WT(15, 'амали'):.2f}s;top:420px;font-size:20px">⚠ амали номаълум</div>''')
sfx("pop", T[12], 0.6); flash(WT(14, 'шаст')); sfx("hit", WT(14, 'шаст'), 0.8)

# ===== E: КОМПЮТЕР ЧӢ ТАВР МЕБИНАД (T16..T17) =====
t_pl, t_mi, t_ha, t_st = WT(16, 'плюс'), WT(16, 'минус'), WTe(16, 'ҳа'), WT(16, 'меистад')
def rw(k, txt, ta, mark, col):
    return f'<div class="rrow pop" style="--a:{ta:.2f}s;position:absolute;left:50px;right:50px;top:{170 + k * 80}px;padding:10px 16px"><b style="font:800 20px var(--mono)">{txt}</b><span style="margin-left:auto;font:900 28px var(--mono);color:{col};opacity:0;animation:fadein .2s {f(ta + 0.5)} both">{mark}</span></div>'
scene(T[16] - 0.1, T[17] - 0.1, f'''{KICK("КОМПЮТЕР АЗ БОЛО БА ПОЁН")}
{rw(0, 'op === "+" ?', t_pl, "✗", "var(--err)")}
{rw(1, 'op === "-" ?', t_mi, "✗", "var(--err)")}
{rw(2, 'op === "*" ?', t_ha - 0.8, "✓", "var(--ok)")}
<div class="pill ok pop" style="--a:{t_st:.2f}s;top:440px;font-size:22px;padding:12px 30px">🛑 меистад</div>''')
for t_ in (t_pl, t_mi): sfx("pop", t_, 0.6); sfx("hit", t_ + 0.5, 0.4)
sfx("pop", t_ha - 0.8, 0.6); sfx("ding", t_ha - 0.3, 0.8); sfx("hit", t_st, 0.8)

# ===== F: ХУЛОСА (T17..T18) =====
scene(T[17] - 0.1, T[18] - 0.1, f'''<div class="slam shake" style="--a:{T[17]:.2f}s;top:170px;font-size:50px;line-height:1.05;color:var(--white)">КАЛКУЛЯТОР</div>
<div class="h1 acc pop" style="--a:{WT(17, 'шарт'):.2f}s;top:260px;font-size:46px">= ШАРТ</div>
<div class="h1 acc pop" style="--a:{WT(17, 'функсияҳо'):.2f}s;top:330px;font-size:46px">+ ФУНКСИЯҲО</div>''')
flash(T[17]); sfx("hit", T[17], 1.0); sfx("pop", WT(17, 'шарт'), 0.7); sfx("pop", WT(17, 'функсияҳо'), 0.7); sfx("chime", WT(17, 'функсияҳо') + 0.2, 0.6)

# ===== G: САВОЛ (T18..T20) =====
scene(T[18] - 0.1, T[20] - 0.1, f'''{KICK("САНҶИШ")}
{ide(150, T[18] + 0.1, "calc.js", code_ln(L[0][0].replace('{', '{ …'), 24), term([f'<div class="ln" style="height:24px"><span class="pr">&gt;</span> calc(<span class="n">9</span>, <span class="s">"-"</span>, <span class="n">4</span>)</div>', '<div class="ln" style="height:24px;color:var(--purple);font-weight:900">???</div>']))}
<div class="h1 acc pop" style="--a:{T[18] + 1.0:.2f}s;top:340px;font-size:90px">?</div>
<div class="pill acc2 pop" style="--a:{T[19]:.2f}s;top:480px;font-size:18px">ҷавобро дар шарҳ нависед 👇</div>''')
sfx("hit", T[18] + 0.1, 0.6); sfx("pop", T[18] + 1.0, 0.8); sfx("pop", T[19], 0.7)

# ===== H: ТИЗЕР (T20..T21) =====
t_ten = WT(20, 'даҳро'); t_nul = WT(20, 'нул')
scene(T[20] - 0.1, T[21] - 0.1, f'''{KICK("ЯК ХАТОГӢ ҲАНӮЗ МОНДААСТ")}
{calc(150, T[20] + 0.1, f'10 ÷ <span style="opacity:0;animation:fadein .1s {f(t_nul)} both">0</span>')}
<div class="fl" style="--a:{t_nul + 0.2:.2f}s;left:225px;top:520px;font-size:90px">😱</div>
<div class="slam shake" style="--a:{t_nul + 0.3:.2f}s;top:640px;font-size:40px;color:var(--pink)">ЧӢ МЕШАВАД?</div>''')
sfx("pop", T[20] + 0.1, 0.6); sfx("pop", t_ten, 0.5); flash(t_nul); sfx("hit", t_nul, 0.9)

# ===== I: ҚИСМИ ОЯНДА (T21..T22) =====
scene(T[21] - 0.1, T[22] - 0.1, f'''<div class="slam shake" style="--a:{T[21]:.2f}s;top:230px;font-size:46px;line-height:1.05;color:var(--white)">ДАР<br><span class="acc">ҚИСМИ ОЯНДА</span></div>
<div class="fl" style="--a:{T[21] + 0.4:.2f}s;left:222px;top:440px;font-size:90px">⏭️</div>''')
flash(T[21]); sfx("hit", T[21], 0.9)

# ===== J: ОБУНА (T22..END) =====
scene(T[22] - 0.1, END + 5, f'''{KICK("КАЛКУЛЯТОР")}
<div class="fl" style="--a:{T[22] + 0.1:.2f}s;left:215px;top:200px;font-size:100px">🔔</div>
<div class="pill acc2 pop pulse" style="--a:{WT(22, 'обуна'):.2f}s;top:380px;font-size:26px;padding:14px 34px">Обуна шавед</div>''')
flash(T[22] + 0.1); sfx("hit", T[22] + 0.1, 0.8); sfx("pop", WT(22, 'обуна'), 0.9); sfx("ding", WT(22, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
