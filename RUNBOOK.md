# Publicador automático do Instagram do MAPA

Fila única: **Calendário de Posts MAPA** — artifact `https://claude.ai/artifact/32aVhi2usJ6EUvW8FrFC2r`,
banco do artifact, coleção `posts` (ler/escrever com a ferramenta ArtifactData).
Campos de cada post: `tipo` ("reel" | "carrossel"), `titulo`, `legenda`, `midia` (URLs públicas, na ordem),
`quando` (ISO com -03:00), `status` ("agendado" | "publicado" | "erro" | "perdido" | "rascunho"), `tentativas`, `origem`.

Credenciais (só no ambiente, nunca em arquivo ou chat): `IG_ACCESS_TOKEN`, `IG_USER_ID`
(token do "login do Instagram"; host padrão graph.instagram.com). Mídia pública: branch `instagram-midia`
deste repositório, servida em `https://raw.githubusercontent.com/omapamentoria/video-sharingan/instagram-midia/<caminho>`.

## Grade de horários (definida pelo dono em 13/11/2026)
- **12h – Notícia do dia** (hora do almoço). Nasce na rodada das 11h20.
- **15h – Reel da agência** (vídeos já editados, fila do `plano_reels.json`).
- **19h – Conteúdo do roteiro** (página https://claude.ai/artifact/LzEcaehDNmrc23ouJWbXRK: vídeos 001–070 do Drive
  e carrosséis que o MAPA monta), com `origem: "roteiro"`. É o horário de maior alcance. Se o post do roteiro do
  dia não estiver pronto, o carrossel da agência (`car-AAAA-MM-DD`) segura as 19h; se estiver, o `car-` do dia
  vira `rascunho` (fica guardado para outro dia).
- **Prioridade é do roteiro.** Dia com 2 posts no roteiro: o 1º vai às 19h e o 2º ocupa as **15h** no lugar do Reel
  da agência (o Reel volta para a fila). Com 3 ou mais, os extras também saem na rodada das 15h. Vídeos "ao vivo"
  (análise de prova, resultado) saem assim que ficarem prontos, sem esperar horário.
- **Carrosséis do roteiro: quem monta é o publicador** (o dono decidiu em 13/11; ninguém manda texto). O tema, o
  gancho e o CTA estão no "Calendário de posts" da página do roteiro e na planilha
  https://claude.ai/artifact/UVmZJgpB4Vhpk6r4B5dUBe (aba "Cronograma"; lida pelo conector Claude Docs). Pesquise e
  confira o conteúdo em fontes confiáveis (edital, Inep, UPE, FPS; livros e sites de referência nas matérias),
  monte com `carrossel/gerar.py` no visual dos carrosséis do MAPA e agende **2 dias antes**. Nada inventado:
  carrossel com dado do MAPA (resultados, prints, números de lote, vagas, preço) só com material real do dono —
  se faltar, peça e não publique.

## Avisos do dono
- 31/12: **post apagado não volta.** A verificação não republica mais posts que sumiram da conta; ela só tenta de novo os que deram erro ao publicar.
- 16/12: **só publicar o que o dono mandar.** Todos os posts que estavam agendados viraram `rascunho`. As rotinas das 7h (agendamento) e das 11h20 (notícia) foram desligadas. As rodadas de publicação/verificação só publicam posts que o dono pediu nesta conversa; não criar post, Reel, carrossel ou notícia por conta própria e não tirar nada de `rascunho`.
- 19/11: o 1º lote já foi lançado pelo time como **lote Black Friday** (post próprio, ~17/11). Não postar "lançamento" do lote de novo; em legenda/arte, chamar de lote Black Friday. Preço, vagas e prazo só com dado real do dono.
- 26/11: o post de 27/11 virou contagem "faltam 3 dias" do lote Black Friday (arte do dono como referência: vira em 30/11 às 23h59, vagas limitadas). Gerador: `python3 carrossel/contagem_bf.py <dia> <foto> <pasta>`.

## Rodada de DESEMPENHO (toda segunda no agendamento das 7h, e sempre que o dono pedir)
Objetivo: medir o que trouxe **seguidores, comentários, compartilhamentos, salvamentos e curtidas** e usar isso no
planejamento. O foco é conteúdo de alto engajamento.
1. Exporte do calendário todos os posts com `status: "publicado"` (com `id`; sem `previa`/`legenda`) para
   `cal_pub.json` e rode `timeout 900 python3 desempenho.py cal_pub.json desempenho` (roda em segundo plano se passar
   de 2 min). Ele consulta a API do Instagram post a post e também compara com os posts da conta fora do calendário.
2. Leia `desempenho/relatorio.md`: top 5, os 5 mais fracos, médias por categoria, formato, origem, horário e dia.
   A nota pesa curtida 1, comentário 3, salvo 3, compartilhamento 4, seguidor ganho 10. Post com menos de 48 h
   não entra nas médias.
3. Aplique no planejamento da semana (sem inventar conteúdo e sem mexer na grade de horários do dono):
   - **Fila de Reels** (`plano_reels.json`): suba na ordem os Reels prontos das categorias com maior nota e
     empurre para o fim os das categorias mais fracas. Commit com o motivo ("desempenho de DD/MM: …").
   - **Carrosséis que eu monto**: copie o que funcionou (formato de "salvar pra depois", gancho em pergunta,
     lista por assunto). Nos assuntos fracos, troque o gancho e o ângulo.
   - **Legendas**: se comentário for o ponto fraco, feche com pergunta direta ("comenta aí…").
   - Nunca repita o mesmo post. Repita a categoria com ângulo novo.
4. Salve uma cópia de `desempenho/relatorio.md` em `relatorios/desempenho-AAAA-MM-DD.md` (commit na mapa-posts) e
   responda ao dono com 3–5 linhas: o que mais trouxe seguidor/engajamento, o que caiu e o que muda na semana.

## Rodada de AGENDAMENTO (todo dia às 7h, e sempre que o dono pedir "agende mais")
Objetivo: deixar no calendário os posts do dia (ou dos próximos N dias, quando pedido), seguindo o planejamento.
1. `git pull`. Leia `plano_reels.json` (ordem oficial dos Reels) e os `posts` do calendário.
2. **Reel das 15h**: se ainda não houver post `tipo: "reel"` para o dia, pegue o primeiro Reel do plano com
   `pronto: true`, sem `ja_postado`, que ainda não está no calendário (conta como "no calendário" só um `reel-` com
   `plano_id` igual e `status` "agendado", "publicado" ou "erro"; um Reel "perdido" volta para a fila) e crie o documento `reel-AAAA-MM-DD`:
   `tipo: "reel"`, `titulo`, `legenda` (a do plano), `midia: [video]`, `capa`, `quando: "AAAA-MM-DDT15:00:00-03:00"`,
   `status: "agendado"`, `origem: "videos"`, `plano_id` (o `id` do plano). Sem Reel pronto disponível: não crie nada e avise na resposta.
3. **Carrosséis do roteiro**: monte os de hoje+2 dias que ainda não existem (veja "Grade de horários"), usando o
   último `relatorios/desempenho-*.md` para escolher gancho e formato. Segunda-feira: rode antes a Rodada de DESEMPENHO.
   **19h**: veja no "Calendário de posts" da página do roteiro o que vai ao ar hoje. Se o post do roteiro estiver
   pronto (vídeo no Drive editado, ou carrossel montado), ele fica às 19h (`origem: "roteiro"`) e o `car-` do dia
   vira `rascunho`. Senão, confirme o `car-AAAA-MM-DD` agendado às 19h. Se faltar tudo, avise (não invente conteúdo).
4. **Notícia das 12h**: não crie aqui; ela nasce na rodada das 11h20. Só confirme que não há outro post às 12h.
5. Pedido "agende os próximos N dias": repita 2–4 para cada dia, nunca dois Reels no mesmo dia.
6. **Dias de prova** (8/11 e 15/11 ENEM; 6/12 e 13/12 SSA 1 e 2 — lista em `DIAS_DE_PROVA`, no `revisar.py`):
   o carrossel de "Boa prova" sai às **12h** (antes do portão do ENEM fechar, às 13h, e antes do SSA 2, à tarde),
   a notícia vai para as **15h** e o Reel da agência não sai (volta para a fila). 19h segue com o conteúdo do roteiro.
   Nunca publicar "Boa prova hoje" depois que a prova começou.
7. No fim, rode a REVISÃO dos posts do dia (ou do período agendado).

## Rodada de REVISÃO (depois do agendamento das 7h, depois da notícia das 11h20 e sob demanda)
1. Exporte para `revisao.json` os posts a revisar (com `id`), rode `python3 revisar.py revisao.json`.
2. Para cada problema:
   - com `legenda_corrigida`: aplique com `update` (ou `str_replace`) no documento.
   - "hoje/amanhã", coerência de datas, fatos de notícia: leia o post e a data; corrija o texto só se estiver
     errado na data em que vai sair (ex.: "amanhã" que já passou). Notícia: confira de novo na fonte.
   - mídia fora do ar / tamanho errado / Reel inválido: marque `status: "erro"` com o motivo (não publique quebrado).
   - horário fora do plano: ajuste `quando` para o horário do plano no mesmo dia.
3. Revise também o sentido: legenda combina com o título e as imagens? Sem repetir o mesmo assunto de um post
   recente? Tom do MAPA, sem promessas (nada de "garantido", números inventados). Edite o necessário.
4. Resposta: lista curta do que foi revisado e do que mudou.

## Rodada de PUBLICAÇÃO (12h, 15h, 19h)
0. `git pull` antes de tudo (o `publicar.py` pode ter sido corrigido).
1. Token: use `IG_ACCESS_TOKEN` do ambiente; se não existir, use o arquivo `~/.mapa/ig_token` (fora do repositório,
   permissão 600). Se o arquivo sumiu (container novo), recrie-o com o token que o dono passou nesta conversa.
   Rode o publicador com `IG_ACCESS_TOKEN="$(cat ~/.mapa/ig_token)" python3 publicar.py post.json`.
   Nunca imprima, faça commit ou repita o token em mensagens. Sem token nenhum: responda "sem token" e pare.
2. Leia `posts` com `status == "agendado"`. Publique os que têm `quando` entre agora − 6 h e agora + 5 min,
   em ordem de horário. Nunca publique o mesmo documento duas vezes (confira `status` logo antes).
3. Para cada um: grave `{tipo, legenda, midia}` em `post.json` e rode `python3 publicar.py post.json`.
   O `publicar.py` já tenta 3 vezes (espera 1 e 3 min) e, antes de cada tentativa, procura na conta um post com a
   mesma legenda, para nunca duplicar (se achar, devolve `ja_estava_publicado: true` com o link).
   - ok → `update` do documento: `status: "publicado"`, `ig_media_id`, `permalink`, `publicado_em` (ISO), apague `erro`.
   - erro → `update`: `status: "erro"`, `erro` (a mensagem), `tentativas` (+1). A rodada de VERIFICAÇÃO tenta de novo.
4. No fim, rode a VERIFICAÇÃO (abaixo) do dia.
5. Resposta final: uma linha por post (publicado / erro).

## Rodada de VERIFICAÇÃO (12h31, 15h31, 19h31 e 21h31; também no fim de cada PUBLICAÇÃO e do AGENDAMENTO das 7h)
Objetivo: nenhum Reel ou carrossel fica sem sair. Se algo falhou, trabalhar até postar.
0. `git pull`. Token como na PUBLICAÇÃO.
1. Exporte para `verifica.json` os posts dos últimos 3 dias e de hoje (com `id`) e rode
   `python3 verificar.py verifica.json`. Para cada item:
   - `publicar`: confira o `status` de novo (não pode ter virado "publicado") e publique como na PUBLICAÇÃO
     (`tentativas` +1 em caso de erro). Antes, entenda o erro anterior e corrija a causa se estiver ao seu alcance:
     URL de mídia fora do ar (confira com curl; se a imagem/vídeo sumiu da branch `instagram-midia`, recoloque),
     legenda acima de 2.200 caracteres ou com mais de 30 hashtags (encurte), imagem fora de 1080x1350/1080x1080
     (corrija o arquivo), token expirado (avise o dono). Erros temporários da Meta (5xx, "try again", limite de taxa):
     só tente de novo.
   - `marcar_publicado`: o post já está na conta; só atualize o documento (`status: "publicado"`, `ig_media_id`,
     `permalink`).
   - Post `publicado` que sumiu da conta: **não republicar** (o dono apaga de propósito).
   - `perdido`: `update` com `status: "perdido"` e o motivo em `erro`. Reel perdido volta para a fila do plano (a
     rodada das 7h o agenda de novo num dia livre). Carrossel ou notícia perdidos: avise o dono na resposta.
2. Resposta: uma linha por item tratado; se não houver nada, responda "tudo publicado".

## Rodada da NOTÍCIA DO DIA (11h20, para publicar às 12h; em dia de prova, às 15h)
**Só notícia forte** (desempenho de 13/11: notícia diária é o formato mais fraco da conta). Forte = fato oficial
novo que muda algo para o aluno (gabarito, nota, prazo, inscrição, data, regra). Sem isso, não crie notícia: crie
`reel-AAAA-MM-DD-12h` com o próximo Reel pronto da fila (mesmas regras do agendamento, `quando` às 12h) e responda
"sem notícia forte hoje; 12h com o Reel X". Em dia de prova do ENEM não há notícia (alunos em prova).
1. Pesquise as notícias das últimas 24 h sobre **ENEM, SSA (UPE) e FPS** (WebSearch, modo extended).
   Prefira fontes oficiais (gov.br/inep, gov.br/mec, processodeingresso.upe.pe.gov.br, fps.edu.br) e veículos
   sérios (Agência Brasil, G1, JC, Diario de Pernambuco, CBN Recife). Abra a fonte (WebFetch) e confira cada
   número, data e horário. **Nada inventado**: só entra o que está escrito na fonte. Se não houver notícia nova
   e útil, faça um post de agenda/contagem regressiva com datas oficiais conferidas.
2. Escolha o ângulo mais útil e interessante para o aluno (o que muda pra ele, o que fazer agora).
3. Monte `spec.json` (veja `noticia_post.py`): capa (selo "NOTÍCIA DO DIA · DD/MM", título curto e forte,
   subtítulo; use `numero`/`numero_txt` para contagens), 2–3 slides `lista` e o slide `cta`. No topo do spec:
   `fonte` (ex.: "Inep, 10/11/2026", aparece em todo slide), `tema` (ex.: "ENEM 2026", "SSA 2026", "FPS 2027") e
   `data` ("DD/MM"). Modelo escuro "Plantão MAPA" aprovado pelo dono em 13/11; não mude o visual sem pedido.
   Renderize: `python3 noticia_post.py spec.json slides`.
4. Publique as imagens na branch `instagram-midia` em `noticias/AAAA-MM-DD/` (commit + push) e confira que as URLs
   raw respondem 200 com `image/jpeg`.
5. Crie o documento `not-AAAA-MM-DD` em `posts`: `tipo: "carrossel"`, `titulo`, `midia` (URLs), `quando:
   "AAAA-MM-DDT12:00:00-03:00"` (dia de prova: 15h), `status: "agendado"`, `origem: "noticias"`, e a `legenda`: gancho forte,
   2–4 frases com os fatos, chamada para salvar/compartilhar, depois
   "📍 As inscrições da Mentoria MAPA 2027 estão abertas.\n👉 Link na bio.", "Fontes: ..." e 4–5 hashtags.
   Nunca mencionar live. Tom: próximo, direto, sem exagero.
   Inclua também o campo `previa`: `python3 previa.py slides/slide_*.jpg` (o Calendário de Posts não carrega
   imagens externas; sem a prévia, a notícia aparece sem imagens na página).
6. Rode a REVISÃO só da notícia criada.

## Regras
- Nunca escrever o token em arquivo, commit, log ou mensagem.
- Não alterar posts com `origem` diferente da rodada, exceto o `status` na publicação.
