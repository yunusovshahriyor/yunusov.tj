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

