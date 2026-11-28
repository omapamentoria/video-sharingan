"""Carrossel "Tudo que está incluso na Mentoria MAPA 2027" no visual da campanha Black Friday (mesmo CSS do contagem_bf.py).
Uso: python3 carrossel/incluso_bf.py <foto da turma> <pasta_saida>"""
import os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from contagem_bf import CSS, b64, M

EXTRA = """
.stack{position:absolute;left:84px;right:84px;display:flex;flex-direction:column;gap:24px}
.card{position:relative;background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.16);border-radius:30px;padding:30px 40px}
.card h3{font-size:42px;font-weight:800;line-height:1.1;margin-bottom:10px}
.card p{font-size:31px;font-weight:500;line-height:1.38;color:#CFE3FF}
.card p b{color:#fff;font-weight:700}
.n{display:inline-flex;width:52px;height:52px;border-radius:14px;background:#1677FF;align-items:center;justify-content:center;font-weight:800;font-size:28px;margin-right:18px;vertical-align:middle;position:relative;top:-4px}
.h1{position:absolute;left:84px;right:84px;font-size:78px;font-weight:800;line-height:1.04;letter-spacing:-1.5px}
.chk{list-style:none}
.chk li{position:relative;padding-left:72px;font-size:40px;font-weight:600;line-height:1.3;margin-bottom:34px}
.chk li:before{content:"";position:absolute;left:0;top:4px;width:42px;height:42px;border-radius:12px;background:#1677FF}
.chk li:after{content:"";position:absolute;left:14px;top:10px;width:11px;height:21px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(45deg)}
.dots{position:absolute;bottom:70px;left:0;right:0;display:flex;justify-content:center;gap:10px}
.dots i{width:12px;height:12px;border-radius:6px;background:rgba(255,255,255,.3)}.dots i.on{width:40px;background:#fff}
"""
def pagina(corpo, logo, i, n):
    dots = '<div class="dots">' + "".join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(1, n + 1)) + "</div>"
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}.logo{{z-index:5}}</style></head><body><div class="grade"></div>{corpo}<img class="logo" src="{logo}">{dots}</body></html>'

def gera(foto, saida):
    os.makedirs(saida, exist_ok=True)
    logo = b64(M + "/marca/logo_branca.png")
    S = []
    S.append(f"""
<div style="position:absolute;left:0;right:0;top:0;height:860px;background:url({b64(foto)}) center 45%/cover"></div>
<div style="position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(2,15,39,.85),rgba(2,15,39,0))"></div>
<div style="position:absolute;left:0;right:0;top:520px;height:345px;background:linear-gradient(180deg,rgba(4,33,79,0),#04214F 92%)"></div>
<div class="c" style="top:790px"><span class="tag">MENTORIA MAPA 2027</span></div>
<div class="c" style="top:880px;font-size:84px;font-weight:800;line-height:1.03;letter-spacing:-2px">Tudo que está<br>incluso na mentoria</div>
<div class="c" style="top:1105px;font-size:36px;font-weight:500;color:#CFE3FF">Arrasta pro lado e confere →</div>""")
    S.append("""
<div class="c" style="top:200px"><span class="tag">MENTORIA SEMANAL</span></div>
<div class="h1" style="top:290px;text-align:center">2 mentores olhando<br>para você</div>
<div class="stack" style="top:520px"><div class="card"><h3><span class="n">1</span>Reunião toda semana</h3><p>Um encontro semanal para ajustar o cronograma, as metas e o que fazer na semana seguinte.</p></div>
<div class="card"><h3><span class="n">2</span>Um mentor para cada frente</h3><p>Um mentor cuida dos seus <b>simulados</b>. O outro cuida do seu <b>planejamento</b>. Eles se revezam: semana azul e semana branca.</p></div></div>""")
    S.append("""
<div class="c" style="top:200px"><span class="tag">REDAÇÃO</span></div>
<div class="h1" style="top:290px;text-align:center">Redação corrigida<br>toda semana</div>
<div class="stack" style="top:520px">
<div class="card"><h3><span class="n">1</span>Você escreve</h3><p>Uma redação por semana, no ritmo da prova.</p></div>
<div class="card"><h3><span class="n">2</span>Recebe a correção</h3><p>Com o retorno do que melhorar.</p></div>
<div class="card"><h3><span class="n">3</span>Ajusta na próxima</h3><p>Redação também se treina com método.</p></div></div>""")
    S.append("""
<div class="c" style="top:200px"><span class="tag">PLATAFORMA INTELIGENTE</span></div>
<div class="h1" style="top:290px;text-align:center">Tudo num lugar só</div>
<div class="stack" style="top:410px"><div class="card"><h3>+26 mil questões</h3><p>Banco de questões com filtro por <b>matéria e assunto</b>.</p></div>
<div class="card"><h3>Seu cronograma</h3><p>O que estudar em cada semana, montado para você.</p></div>
<div class="card"><h3>Simulados e desempenho</h3><p>Resultados e gráficos para ver sua evolução.</p></div><div class="card"><h3>Aulas e materiais</h3><p>Intensivões e fichas de revisão.</p></div></div>""")
    S.append("""
<div class="c" style="top:200px"><span class="tag">RESUMINDO</span></div>
<div class="h1" style="top:290px;text-align:center;font-size:66px">Na Mentoria MAPA 2027<br>você tem:</div>
<div style="position:absolute;left:120px;right:84px;top:500px"><ul class="chk">
<li>Reunião de mentoria toda semana</li><li>2 mentores: simulados e planejamento</li><li>Redação corrigida toda semana</li>
<li>Plataforma com +26 mil questões</li><li>Cronograma individual</li><li>Simulados com análise de desempenho</li><li>Intensivões e fichas</li></ul></div>""")
    S.append("""
<div class="c" style="top:250px"><span class="tag">LOTE BLACK FRIDAY</span></div>
<div class="c" style="top:345px;font-size:100px;font-weight:800;line-height:1.02;letter-spacing:-2px">Tudo isso com<br>valor de<br>Black Friday.</div>
<div class="c" style="top:720px;font-size:40px;font-weight:500;line-height:1.4">O lote vira em <b>30/11 às 23h59</b>.<br>Depois disso, o valor muda.</div>
<div class="c" style="top:930px"><span class="btn">Garanta sua vaga · link na bio</span></div>
<div class="c nota" style="top:1070px">Vagas limitadas</div>""")
    for i, s in enumerate(S, 1):
        open(f"{saida}/slide-{i:02d}.html", "w").write(pagina(s, logo, i, len(S)))
    subprocess.run(["node", M + "/carrossel/shot.js", os.path.abspath(saida), str(len(S))], check=True)

if __name__ == "__main__":
    gera(sys.argv[1], sys.argv[2])
