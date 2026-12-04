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
