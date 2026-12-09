# Posts do PRUMO Hub: como gerar, aprovar e publicar

Este repositório guarda tudo o que a tarefa agendada precisa para fazer os posts do PRUMO Hub,
e as artes de cada post publicado (o Instagram puxa as imagens daqui, pelo link público).

Calendário: **terça (carrossel)**, **quinta (imagem única)** e **sábado (Reels)**, sempre com aprovação do Alexandre antes de publicar.

Para ideias de cena e de post, use `catalogo-telas.md` (como são as telas reais do Hub). Nunca publicar print real:
recriar sempre com dados fictícios.

## Público e tom

- Quem lê: engenheiros florestais, agrônomos, consultores ambientais e donos de consultoria rural no Brasil.
  Entendem de licenciamento, CAR e campo; não entendem de tecnologia.
- Tom: direto, prático, de quem roda consultoria no dia a dia. Nada de jargão de startup
  ("revolucione", "potencialize", "solução inovadora"). Frases curtas.
- Gancho da capa: no máximo 8 palavras na primeira frase.
- O post sempre fecha com o Prumo Hub resolvendo a dor (CTA para hub.prumo.site).

## Os 8 pilares (rodar; não repetir o mesmo pilar em posts seguidos)

1. Controle de prazos (licenças, condicionantes, renovações, prazos de processo)
2. Risco e monitoramento (MapBiomas, autos de infração, DOE, fiscalização)
3. Escala do escritório (mais clientes sem mais retrabalho)
4. Organização e histórico (documentos espalhados, planilhas soltas, histórico do cliente)
5. Comercial e financeiro (orçamento, contrato, cobrança, inadimplência)
6. Técnico e regulatório (regras que o consultor precisa saber)
7. Ativos ambientais (excedente de RL, CRA, servidão, PSA, carbono)
8. Geotecnologia (CAR, georreferenciamento, mapas, drone)

Antes de escolher o tema, ler `historico.md`: não repetir pilar do último post nem tema dos últimos 12.

## Regras de conteúdo

- Toda citação de lei, artigo, prazo ou número deve ser **conferida na web antes** (planalto.gov.br,
  site do órgão, diário oficial). Se não conseguir confirmar, não cite o artigo; fale da regra em termos gerais.
- Não inventar estatística. Nada de "80% dos consultores...".
- Funcionalidades do Prumo Hub que podem ser citadas: gestão de CAR, licenças com alerta de vencimento,
  acompanhamento de processos, alertas MapBiomas, monitoramento do DOE/FEPAM, CRM e pipeline, orçamentos e
  contratos, cobrança integrada, emissão de NF, equipe, portal do cliente, Rute (assistente no WhatsApp).
- **Mostrar o produto.** Pedido do Alexandre (09/12/2026): os posts devem mostrar funcionalidades reais do Hub de
  forma criativa, não só falar da dor. Pelo menos metade dos carrosséis usa slides `tela` (telas do Hub recriadas
  com dados fictícios) contando uma pequena história (ex.: "Segunda, 7h40" → dashboard → cartão crítico → alerta
  → termômetro). Ideias prontas em `catalogo-telas.md`, seção "Pauta de funcionalidades".
- Sem foto gerada por IA. Artes com tipografia e telas desenhadas em código (modelo em `sistema/render.py` e
  `sistema/telas.py`).
  Se o Alexandre mandar foto dele, pode usar como fundo (pedir antes).
- Legenda: 600 a 1.200 caracteres, parágrafos curtos, termina com "Teste em hub.prumo.site" e 4 a 6 hashtags de nicho.

## Formatos

**Terça: carrossel (5 a 7 slides).** `capa` → 3 a 5 `texto` → `cta`.
**Quinta: imagem única.** um slide `unico` com frase forte; a legenda carrega a explicação.

Modelo do `post.json` (ver exemplo real em `posts/2026-11-22-prazo-120-dias/post.json`):

```json
{
  "pilar": "Controle de prazos",
  "formato": "carrossel",
  "slides": [
    {"tipo": "capa", "selo": "CONTROLE DE PRAZOS", "titulo": "...", "destaque": ["palavras", "em", "dourado"], "sub": "..."},
    {"tipo": "texto", "num": 1, "titulo": "...", "destaque": ["..."], "texto": "...", "fonte": "LC 140/2011, art. 14, §4º"},
    {"tipo": "cta", "titulo": "...", "texto": "...", "botao": "Conheça o Prumo Hub", "site": "hub.prumo.site"}
  ],
  "legenda": "..."
}
```

Imagem única: `{"tipo": "unico", "selo": "...", "titulo": "...", "destaque": [...], "sub": "..."}`.

Slide com tela do Hub (conta como slide do meio do carrossel; exemplo completo em
`posts/2026-12-09-carteira-numa-tela/post.json`):

```json
{"tipo": "tela", "titulo": "O satélite viu.\nO sistema avisou.", "destaque": ["satélite"],
 "modulo": "alertas", "caminho": "Central da propriedade  ›  Alertas de Infrações",
 "dados": {...}, "texto": "Uma ou duas linhas curtas."}
```

Módulos prontos em `sistema/telas.py`: `indicadores` (dashboard da carteira), `cartoes` (cartões de propriedade
com selo e anel de %), `alertas` (mapa com alerta MapBiomas), `termometro` (Termômetro de Regularidade),
`licencas` (vencidas / a vencer / vigentes + lista). Para outra tela (CRM, processos, financeiro...), criar uma
função nova em `telas.py` no mesmo estilo, sempre com dados fictícios. Título da tela com até 2 linhas e texto
com até 2 linhas, senão a janela fica apertada.

Gerar as artes: `python3 sistema/render.py posts/AAAA-MM-DD-slug/post.json posts/AAAA-MM-DD-slug`
(precisa de `pip install --break-system-packages cairosvg` se não estiver instalado).
Sempre abrir as imagens e conferir: texto cortado, sobreposição, linha órfã. Ajustar e renderizar de novo.

## Reels de sábado (vídeo 9:16, 20 a 35 s)

Projeto em `video/` (Remotion, sem custo de geração). Roteiro em JSON, no modelo de `video/exemplo.json`:

- `gancho`: frase de abertura, palavra por palavra; a última linha sai em dourado. Até 8 palavras no total.
- `modulo`: cena ilustrada do Hub com dados fictícios. Opções de `modulo`: crm, contrato, financeiro, processos,
  alertas, termometro, mapa, geo, drone, clima, credito, ativos, relatorios, equipe. Precisa de `legenda` (2 linhas),
  `caminho` (ex.: "Central da propriedade › Processos"), `titulo` e `icone`
  (users, doc, chart, scale, alert, gauge, map, pin, upload, cloud, sprout, leaf, bell, cal).
- `lista`: legenda (2 linhas) + 2 a 4 itens curtos (até ~60 caracteres cada), bom para dicas e regras.
- `rute`: conversa com a IA Rute no WhatsApp (pergunta sobre renovação de LO). Não usar enquanto o WhatsApp do Hub
  estiver fora do ar.
- `fim`: cartão final com logo, 2 linhas e botão "Agende uma demonstração" + hub.prumo.site.
- `dur` (opcional, em quadros a 30 por segundo) para alongar ou encurtar uma cena.

Estrutura que funciona: gancho → 2 a 4 cenas (módulo ou lista) → fim. Não repetir o mesmo módulo em Reels seguidos
(ver `historico.md`).

Gerar: `bash video/gerar.sh posts/AAAA-MM-DD-slug/roteiro.json posts/AAAA-MM-DD-slug/reel.mp4` (leva uns 2 minutos;
instala o que faltar). Conferir tirando quadros com ffmpeg (`-ss` em 4 ou 5 pontos) e olhando cada um.
Para mostrar ao Alexandre: mandar o MP4 com SendUserFile (status proactive) e a legenda.

Publicar (depois do OK):
1. Commit de `posts/AAAA-MM-DD-slug/` (roteiro.json + reel.mp4) e push.
2. O link do vídeo é pelo GitHub Pages (que entrega o arquivo como vídeo; o link raw não serve para vídeo):
   `https://alexandrejriela-prumo.github.io/prumo-conteudo/posts/AAAA-MM-DD-slug/reel.mp4`
   O Pages leva 1 a 3 minutos para atualizar depois do push; esperar 3 minutos antes de publicar
   (este ambiente não consegue abrir o github.io para conferir).
3. Instagram (Zapier, "Instagram for Business" → Publish Video): `instagramPageId = 17841401347529719`,
   `video` = link acima, `caption` = legenda. Se der erro de arquivo não encontrado, esperar mais 3 minutos e tentar
   de novo uma única vez.
4. Facebook (Zapier, "Facebook Pages" → Create Page Video): `page = 973039659228877`, `source` = mesmo link,
   `description` = legenda.

## Aprovação

1. Mandar ao Alexandre as artes (SendUserFile, status proactive) e, em mensagem, a legenda completa e o pilar.
2. Mandar notificação no celular avisando que o post está esperando aprovação.
3. Esperar a resposta. Ajustes pedidos ("troca o título do slide 2") mexem só no que foi pedido.
4. **Só publicar com aprovação explícita** ("aprovado", "pode publicar"). Sem resposta, não publica.

## Publicação (só depois do OK)

1. Commit da pasta `posts/AAAA-MM-DD-slug/` (post.json + JPGs) e push para `main`.
2. Links das imagens, sempre com o hash do commit (evita cache):
   `https://raw.githubusercontent.com/alexandrejriela-PRUMO/prumo-conteudo/<HASH>/posts/AAAA-MM-DD-slug/slide_01.jpg`
   Conferir com curl que cada link responde 200 image/jpeg.
3. Instagram (Zapier, "Instagram for Business" → Publish Photo(s)):
   conta **PRUMO** `instagramPageId = 17841401347529719`; `media` = lista de links na ordem; `caption` = legenda.
4. Facebook (Zapier, "Facebook Pages" → Create Page Photo):
   página **Prumo** `page = 973039659228877`; `source` = **só o link do slide_01**; `message` = legenda.
5. Pegar o link do post no Instagram (Make API GET Request em
   `https://graph.facebook.com/v21.0/<id>?fields=permalink`) e responder ao Alexandre com ele.
6. Acrescentar a linha em `historico.md`, commit e push.
