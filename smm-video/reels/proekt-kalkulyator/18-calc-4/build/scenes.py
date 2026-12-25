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
