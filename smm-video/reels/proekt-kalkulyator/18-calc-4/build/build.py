# Ролик «Калкулятор, қисми 4» — HTML. Тайминг: timelineA.json.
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
KW = {"калкулятор", "скелет", "html", "тег", "див", "инпут", "батан", "тугмаҳо", "экран", "корпус", "css", "javascript", "намуд", "либос"}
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

import html as _h
def Wp(i, pre, nth=0): return [w for w in SN[i]['words'] if norm(w['w']).startswith(pre)][nth]['t0']
def Wpre(src, pre): return [w for w in src['words'] if norm(w['w']).startswith(pre)][0]['t0']
def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
FULL = open('../html/index.html', encoding='utf8').read()
INP = '<div id="calc"><input id="display" value="0" readonly></div>'
def frame(srcdoc, h):
    return f'<iframe srcdoc="{_h.escape("<body style=margin:10px;zoom:1.9>" + srcdoc, quote=True)}" style="width:100%;height:{h}px;border:0;background:#fff;display:block"></iframe>'
def browser(top, a, srcdoc, h, label="🔒 index.html", extra=""):
    inner = frame(srcdoc, h) if srcdoc else f'<div style="height:{h}px"></div>'
    return f'<div class="brw pop" style="--a:{a:.2f}s;top:{top}px;left:60px;right:60px"><div class="tb"><i></i><i></i><i></i><div class="url">{label}</div></div><div style="position:relative">{inner}{extra}</div></div>'
def tag_line(html_, raw, ta, du): return code_ln(TYP(ta, du, html_, raw), 26)
TG = lambda s: f'<span class="k">{esc(s)}</span>'

# ===== A: ХУК =====
scene(0, P1['start'] - 0.05, f'''{KICK("КАЛКУЛЯТОР · 4")}
<div class="card pop" style="--a:0.3s;left:130px;width:280px;top:150px;padding:14px;filter:blur(8px) brightness(.6);height:260px"></div>
<div class="fl" style="--a:0.6s;left:215px;top:240px;font-size:100px">👀</div>
<div class="slam shake" style="--a:0.8s;top:480px;font-size:50px;line-height:1.05;color:var(--white)">ӮРО<br><span class="acc">НАМЕБИНЕМ!</span></div>''', whoosh=False)
flash(0.3); sfx("hit", 0.3, 0.9); sfx("pop", 0.6, 0.6); flash(0.8); sfx("hit", 0.8, 1.0)

# ===== A2 =====
scene(P1['start'] - 0.05, P2['start'] - 0.05, f'''<div class="slam shake" style="--a:{P1['start']:.2f}s;top:230px;font-size:46px;line-height:1.05;color:var(--white)">ЧӢ ТАВР<br><span class="acc" style="font-size:70px">НАМУД?</span></div>
<div class="fl" style="--a:{P1['start'] + 0.4:.2f}s;left:215px;top:470px;font-size:100px">🤔</div>''')
flash(P1['start']); sfx("hit", P1['start'], 1.0)

# ===== A3 =====
scene(P2['start'] - 0.05, T[0] - 0.1, f'''<div class="slam shake" style="--a:{P2['start']:.2f}s;top:220px;font-size:46px;line-height:1.05;color:var(--white)">КАЛКУЛЯТОР<br><span class="acc" style="font-size:80px">қисми 4</span></div>
<div class="fl" style="--a:{P2['start'] + 0.4:.2f}s;left:222px;top:470px;font-size:90px">🧮</div>''')
flash(P2['start']); sfx("hit", P2['start'], 1.0); sfx("chime", P2['start'] + 0.3, 0.7)

# ===== B: КОРПУС / ЭКРАН / ТУГМАҲО (T0..T2) =====
t_k, t_e, t_t = Wp(0, 'корпус'), Wp(0, 'экран'), Wp(0, 'тугмаҳо')
def dbox(l, t, w, h, col, a): return f'<div class="abs pop" style="--a:{a:.2f}s;left:{l}px;top:{t}px;width:{w}px;height:{h}px;border:3px dashed {col};border-radius:12px"></div>'
scene(T[0] - 0.1, T[2] - 0.1, f'''{KICK("КАЛКУЛЯТОРИ ВОҚЕӢ")}
{calc(150, T[0], "0")}
{dbox(116, 136, 308, 290, "var(--purple)", t_k)}
{dbox(138, 158, 264, 66, "var(--ok)", t_e)}
{dbox(138, 232, 264, 184, "var(--pink)", t_t)}
<div class="pill pop" style="--a:{t_k:.2f}s;top:450px;left:30px;right:auto;margin:0;font-size:16px;border-color:var(--purple);color:var(--purple)">📦 корпус</div>
<div class="pill ok pop" style="--a:{t_e:.2f}s;top:450px;left:190px;right:auto;margin:0;font-size:16px">🖥️ экран</div>
<div class="pill err pop" style="--a:{t_t:.2f}s;top:450px;left:340px;right:auto;margin:0;font-size:16px;color:var(--pink)">🔘 тугмаҳо</div>
<div class="slam" style="--a:{T[1]:.2f}s;top:540px;font-size:30px;line-height:1.1;color:var(--white)">АВВАЛ ҶИСМ —<br><span class="acc">БАЪД РАНГ ВА КОР</span></div>''')
sfx("pop", T[0], 0.6)
for t_ in (t_k, t_e, t_t): sfx("pop", t_, 0.7); sfx("click", t_, 0.5)
flash(T[1]); sfx("hit", T[1], 0.8)

# ===== C: ДАРСИ 11 — СКЕЛЕТ (T2..T4) =====
scene(T[2] - 0.1, T[4] - 0.1, f'''{KICK("ДАРСИ 11")}
<div class="fl" style="--a:{T[2] + 0.2:.2f}s;left:215px;top:160px;font-size:100px">🦴</div>
<div class="slam shake" style="--a:{Wp(3, 'эйч') if False else T[3]:.2f}s;top:320px;font-size:56px;color:var(--white)"><span class="acc">HTML</span></div>
<div class="h1 pop" style="--a:{Wp(3, 'скелет'):.2f}s;top:410px;font-size:38px;padding:0 20px">= СКЕЛЕТ</div>
<div class="card pop" style="--a:{Wp(3, 'нишон'):.2f}s;left:50px;right:50px;top:500px;text-align:center;padding:12px;font:700 17px Inter;color:var(--white)">дар саҳифа чӣ ҳаст</div>''')
flash(T[3]); sfx("hit", T[3], 1.0); sfx("pop", T[2] + 0.2, 0.6); sfx("pop", Wp(3, 'скелет'), 0.7)

# ===== D: ҚАДАМИ 1 — div (T4..T6) =====
L1 = [(f'{TG("<div")} <span class="p">id</span>=<span class="s">"calc"</span>{TG(">")}', '<div id="calc">', T[5] + 0.7, 1.4),
      (f'{TG("</div>")}', '</div>', T[5] + 2.4, 0.6)]
scene(T[4] - 0.1, T[6] - 0.1, f'''{KICK("ҚАДАМИ 1 · ҚУТТӢ")}
{ide(140, T[4], "index.html", "".join(tag_line(h_, r_, ta, du) for h_, r_, ta, du in L1))}
{browser(300, T[5] + 0.3, "", 170, extra=f'<div class="abs pop" style="--a:{T[5] + 2.2:.2f}s;left:20px;right:20px;top:20px;bottom:20px;border:3px dashed var(--purple);border-radius:10px"></div><div class="pill pop" style="--a:{T[5] + 2.4:.2f}s;top:55px;font-size:13px;border-color:var(--purple);color:var(--purple);background:#fff">дида намешавад — ҷисм</div>')}''')
sfx("hit", T[4], 0.7); sfx("pop", T[5] + 0.3, 0.6); sfx("pop", T[5] + 2.2, 0.7)

# ===== E: ҚАДАМИ 2 — input (T6..T8) =====
L2 = [(f'{TG("<div")} <span class="p">id</span>=<span class="s">"calc"</span>{TG(">")}', '<div id="calc">', 0, 0),
      (f'  {TG("<input")} <span class="p">id</span>=<span class="s">"display"</span> <span class="p">value</span>=<span class="s">"0"</span> <span class="p">readonly</span>{TG(">")}', '  <input id="display" value="0" readonly>', T[7] + 0.3, 2.4),
      (f'{TG("</div>")}', '</div>', 0, 0)]
code2 = code_ln(L2[0][0], 26) + tag_line(L2[1][0], L2[1][1], L2[1][2], L2[1][3]) + code_ln(L2[2][0], 26)
scene(T[6] - 0.1, T[8] - 0.1, f'''{KICK("ҚАДАМИ 2 · ЭКРАН")}
{ide(140, T[6], "index.html", code2)}
{browser(310, T[7] + 2.6, INP, 110)}''')
sfx("hit", T[6], 0.7); sfx("pop", T[7] + 2.6, 0.8); sfx("ding", T[7] + 2.7, 0.6)

# ===== F: ҚАДАМИ 3 — button (T8..T10) =====
BT = lambda n: f'{TG("<button>")}{n}{TG("</button>")}'
rowsb = [("7",), ("8",), ("9",)]
L3 = []
tt = T[9] + 0.4
for k, r in enumerate(rowsb):
    h_ = "  " + " ".join(BT(x) for x in r); raw_ = "  " + " ".join(f"<button>{x}</button>" for x in r)
    L3.append((h_, raw_, tt + k * 1.3, 1.1))
code3 = code_ln(L2[0][0], 26) + code_ln('  ' + TG('<input …>'), 26) + "".join(tag_line(*x) for x in L3) + code_ln('  …', 26) + code_ln(L2[2][0], 26)
for x_ in L3: sfx("pop", x_[2] + 1.1, 0.6)
t_show = Wp(9, 'плюс')
scene(T[8] - 0.1, T[10] - 0.1, f'''{KICK("ҚАДАМИ 3 · ТУГМАҲО")}
{ide(140, T[8], "index.html", code3)}
{browser(400, T[9] + 0.2, FULL, 270, extra="")}
<div class="pill acc2 pop" style="--a:{t_show:.2f}s;top:705px;font-size:16px;z-index:5">ҳар тугма — як тег</div>''')
sfx("hit", T[8], 0.7); sfx("pop", T[9] + 0.2, 0.7); sfx("chime", t_show, 0.7)

# ===== G: index.html → браузер (T10..T11) =====
scene(T[10] - 0.1, T[11] - 0.1, f'''{KICK("ФАЙЛ → БРАУЗЕР")}
<div class="fcd pop" style="--a:{T[10]:.2f}s;left:70px;top:170px;width:180px"><span class="ic emo">📄</span><b>index.html</b><small>скелет · HTML</small></div>
<div class="fl" style="--a:{T[10] + 0.6:.2f}s;left:255px;top:215px;font-size:50px;color:var(--purple)">→</div>
<div class="fcd pop" style="--a:{T[10] + 0.9:.2f}s;left:320px;top:170px;width:160px"><span class="ic emo">🌐</span><b>браузер</b><small>мекушояд</small></div>''')
sfx("pop", T[10], 0.6); sfx("whoosh", T[10] + 0.6, 0.6); sfx("pop", T[10] + 0.9, 0.7)

# ===== H: МО ТУГМАҲОРО МЕБИНЕМ — ВАЛЕ КОР НАМЕКУНАД (T11..T13) =====
t_cs, t_js = Wp(12, 'си'), Wp(12, 'ҷаваскрипт') if False else [w for w in SN[12]['words'] if norm(w['w']).startswith('ҷаваскрипт')][0]['t0']
t_nowork = Wp(12, 'кор', 0)
scene(T[11] - 0.1, T[13] - 0.1, f'''{KICK("МО ТУГМАҲОРО МЕБИНЕМ!")}
{browser(140, T[11], FULL, 300)}
<div class="fl" style="--a:{T[12]:.2f}s;left:330px;top:330px;font-size:50px">👆</div>
<div class="pill err pop" style="--a:{Wp(12, 'кор'):.2f}s;top:470px;font-size:20px;padding:10px 26px">тугмаҳо кор намекунанд ✗</div>
<div class="card pop" style="--a:{t_cs:.2f}s;left:40px;width:225px;top:530px;text-align:center;padding:12px"><div class="emo" style="font-size:30px">🎨</div><b style="font:900 20px var(--mono);color:var(--white)">CSS</b><div style="font:700 13px Inter;color:var(--muted)">либос</div></div>
<div class="card pop" style="--a:{t_js:.2f}s;left:275px;width:225px;top:530px;text-align:center;padding:12px"><div class="emo" style="font-size:30px">⚡</div><b style="font:900 20px var(--mono);color:var(--white)">JavaScript</b><div style="font:700 13px Inter;color:var(--muted)">рафтор</div></div>''')
flash(T[11]); sfx("hit", T[11], 0.9); sfx("click", T[12] + 0.2, 0.8); sfx("hit", Wp(12, 'кор'), 0.7); sfx("pop", t_cs, 0.7); sfx("pop", t_js, 0.7)

# ===== I: ХУЛОСА (T13..T14) =====
scene(T[13] - 0.1, T[14] - 0.1, f'''<div class="slam shake" style="--a:{T[13]:.2f}s;top:170px;font-size:52px;line-height:1.05;color:var(--white)"><span class="acc">HTML</span> =</div>
<div class="h1 pop" style="--a:{Wp(13, 'скелети'):.2f}s;top:270px;font-size:44px">СКЕЛЕТИ<br>КАЛКУЛЯТОР</div>
<div class="fl" style="--a:{Wp(13, 'скелети'):.2f}s;left:215px;top:440px;font-size:90px">🦴</div>''')
flash(T[13]); sfx("hit", T[13], 1.0); sfx("pop", Wp(13, 'скелети'), 0.7); sfx("chime", Wp(13, 'скелети') + 0.2, 0.6)

# ===== J: САВОЛ (T14..T16) =====
scene(T[14] - 0.1, T[16] - 0.1, f'''{KICK("САНҶИШ")}
<div class="card pop" style="--a:{T[14]:.2f}s;left:150px;width:240px;top:150px;text-align:center;padding:30px"><div style="display:inline-block;background:#E9E9EE;border:2px solid #999;border-radius:6px;padding:10px 34px;font:700 36px Arial;color:#111">9</div></div>
<div class="h1 acc pop" style="--a:{T[14] + 0.8:.2f}s;top:340px;font:900 90px var(--mono)">&lt;?&gt;</div>
<div class="pill pop" style="--a:{Wp(14, 'тег'):.2f}s;top:480px;font-size:20px;border-color:var(--purple);color:var(--purple)">кадом тег?</div>
<div class="pill acc2 pop" style="--a:{T[15]:.2f}s;top:550px;font-size:18px">ҷавобро дар шарҳ нависед 👇</div>''')
sfx("hit", T[14], 0.6); sfx("pop", T[14] + 0.8, 0.8); sfx("pop", Wp(14, 'тег'), 0.7); sfx("pop", T[15], 0.7)

# ===== K: ҚИСМИ ОЯНДА — ЛИБОС (T16..T17) =====
scene(T[16] - 0.1, T[17] - 0.1, f'''<div class="slam shake" style="--a:{T[16]:.2f}s;top:110px;font-size:36px;line-height:1.05;color:var(--white)">ДАР ҚИСМИ ОЯНДА</div>
{calc(190, T[16] + 0.3, '0')}
<div class="pill acc2 pop" style="--a:{Wp(16, 'либос'):.2f}s;top:520px;font-size:22px;padding:12px 30px">🎨 либос — CSS</div>''')
flash(T[16]); sfx("hit", T[16], 0.9); sfx("pop", T[16] + 0.3, 0.6); sfx("pop", Wp(16, 'либос'), 0.8); sfx("chime", Wp(16, 'либос') + 0.2, 0.6)

# ===== L: ОБУНА (T17..END) =====
scene(T[17] - 0.1, END + 5, f'''{KICK("КАЛКУЛЯТОР")}
<div class="fl" style="--a:{T[17] + 0.1:.2f}s;left:215px;top:200px;font-size:100px">🔔</div>
<div class="pill acc2 pop pulse" style="--a:{Wp(17, 'обуна'):.2f}s;top:380px;font-size:26px;padding:14px 34px">Обуна шавед</div>''')
flash(T[17] + 0.1); sfx("hit", T[17] + 0.1, 0.8); sfx("pop", Wp(17, 'обуна'), 0.9); sfx("ding", Wp(17, 'обуна') + 0.1, 0.7)

html = f'''<!doctype html><html lang="tg"><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>
{"".join(H)}
{"".join(FL)}
{"".join(cap_html)}
</body></html>'''
open('reel.html', 'w', encoding='utf-8').write(html)
json.dump(dict(end=END, sfx=SFX), open('sfx.json', 'w'))
print('END', END, 'sfx', len(SFX), 'captions', len(cap_html))
