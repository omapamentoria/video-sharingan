"""Carrossel de contagem do lote Black Friday no visual da arte do time (fundo navy, número gigante, faixa de dias).
Uso: python3 carrossel/contagem_bf.py <dia de hoje, ex. 27> <foto da turma> <pasta_saida>
Gera slide-01..03.jpg (1080x1350): contagem, foto da turma, chamada final.
Dados fixos vindos da arte do time: lote Black Friday vira em 30/11 às 23h59, vagas limitadas."""
import os, sys, base64, subprocess, shutil
M = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FD = M + "/marca/fontes/"
FIM = 30

def b64(p):
    ext = os.path.splitext(p)[1].lower().strip(".")
    mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "webp": "webp"}[ext]
    return f"data:image/{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()

CSS = f"""
@font-face{{font-family:P;src:url(file://{FD}Poppins-Medium.ttf);font-weight:500}}
@font-face{{font-family:P;src:url(file://{FD}Poppins-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:P;src:url(file://{FD}Poppins-Bold.ttf);font-weight:700}}
@font-face{{font-family:P;src:url(file://{FD}Poppins-ExtraBold.ttf);font-weight:800}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;font-family:P,sans-serif;color:#fff;
 background:radial-gradient(ellipse 75% 55% at 50% 42%,#0B57C9 0%,#073A8E 38%,#04214F 72%,#020F27 100%)}}
.grade{{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.035) 2px,transparent 2px),
 linear-gradient(90deg,rgba(255,255,255,.035) 2px,transparent 2px);background-size:90px 90px}}
.logo{{position:absolute;top:84px;left:50%;transform:translateX(-50%);height:58px}}
.tag{{display:inline-block;background:#1677FF;color:#fff;font-weight:800;font-size:28px;letter-spacing:3px;padding:12px 30px;border-radius:40px}}
.c{{position:absolute;left:0;right:0;text-align:center}}
.dias{{display:flex;justify-content:center;gap:12px}}
.d{{width:108px;height:98px;border-radius:16px;border:3px solid rgba(255,255,255,.35);display:flex;flex-direction:column;align-items:center;justify-content:center;color:rgba(255,255,255,.85)}}
.d b{{font-size:38px;font-weight:700;line-height:1}}.d small{{font-size:19px;font-weight:600;margin-top:6px}}
.d.p{{border-color:transparent;background:rgba(255,255,255,.06);color:rgba(255,255,255,.25)}}.d.p b,.d.p small{{text-decoration:line-through}}
.d.h{{background:#1677FF;border-color:#1677FF;color:#fff;box-shadow:0 0 0 6px rgba(22,119,255,.25),0 12px 40px rgba(22,119,255,.5)}}
.d.f{{border-color:#fff;color:#fff}}
.btn{{display:inline-block;background:#fff;color:#04173A;font-weight:700;font-size:40px;padding:24px 56px;border-radius:18px}}
.nota{{font-size:30px;font-weight:600;color:#8EC2FF}}
.num{{font-weight:800;font-size:560px;line-height:.82;letter-spacing:-20px;background:linear-gradient(180deg,#B9DCFF 0%,#4FA3FF 45%,#1677FF 100%);
 -webkit-background-clip:text;background-clip:text;color:transparent;filter:drop-shadow(0 20px 60px rgba(22,119,255,.45))}}
"""

def faixa(hoje):
    out = []
    for d in range(hoje - 1, FIM + 1):
        cls = "p" if d < hoje else "h" if d == hoje else "f" if d == FIM else ""
        out.append(f'<div class="d {cls}"><b>{d}</b><small>{"FIM" if d == FIM else "NOV"}</small></div>')
    return '<div class="dias">' + "".join(out) + "</div>"

def pagina(corpo, logo):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="grade"></div><img class="logo" src="{logo}">{corpo}</body></html>'

def gera(hoje, foto, saida):
    os.makedirs(saida, exist_ok=True)
    falta = FIM - hoje
    logo = b64(M + "/marca/logo_branca.png")
    s1 = f"""
<div class="c" style="top:212px"><span class="tag">LOTE BLACK FRIDAY</span></div>
<div class="c" style="top:300px;font-size:92px;font-weight:800;line-height:1">Faltam</div>
<div class="c num" style="top:400px">{falta}</div>
<div class="c" style="top:868px;font-size:110px;font-weight:800;line-height:1;letter-spacing:-3px">dias</div>
<div class="c" style="top:1010px;font-size:40px;font-weight:500;line-height:1.35">para <b>acabar o lote Black Friday</b><br>do MAPA. Depois, o valor muda.</div>
<div class="c" style="top:1160px">{faixa(hoje)}</div>"""
    s2 = f"""
<div style="position:absolute;left:0;right:0;top:0;height:900px;background:url({b64(foto)}) center 40%/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,rgba(2,15,39,.85),rgba(2,15,39,0))"></div>
<div style="position:absolute;left:0;right:0;top:560px;height:345px;background:linear-gradient(180deg,rgba(4,33,79,0),#04214F 92%)"></div>
<div class="c" style="top:860px"><span class="tag">TURMA MAPA</span></div>
<div class="c" style="top:950px;font-size:76px;font-weight:800;line-height:1.05;letter-spacing:-1px">Seu lugar nessa<br>foto em 2027.</div>
<div class="c" style="top:1150px;font-size:36px;font-weight:500;line-height:1.35;color:#CFE3FF">Mentores, plano e plataforma do lado<br>de quem vai para a prova com direção.</div>"""
    s3 = f"""
<div class="c" style="top:250px"><span class="tag">ÚLTIMOS {falta} DIAS</span></div>
<div class="c" style="top:345px;font-size:104px;font-weight:800;line-height:1.02;letter-spacing:-2px">O lote Black<br>Friday acaba<br>em 30/11.</div>
<div class="c" style="top:720px;font-size:40px;font-weight:500;line-height:1.4">Vira às <b>23h59</b>. Depois disso,<br>o valor do lote muda.</div>
<div class="c" style="top:910px">{faixa(hoje)}</div>
<div class="c" style="top:1070px"><span class="btn">Garanta sua vaga · link na bio</span></div>
<div class="c nota" style="top:1205px">Vagas limitadas · vira em 30/11 às 23h59</div>"""
    for i, s in enumerate([s1, s2, s3], 1):
        open(f"{saida}/slide-{i:02d}.html", "w").write(pagina(s, logo))
    subprocess.run(["node", M + "/carrossel/shot.js", os.path.abspath(saida), "3"], check=True)

if __name__ == "__main__":
    gera(int(sys.argv[1]), sys.argv[2], sys.argv[3])
