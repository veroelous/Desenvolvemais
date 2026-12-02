# Modelo de edição "enriquecido" (vídeos longos da Ester)

Pipeline usado nas partes 1 e 2 da história da Ester. Os scripts têm caminhos da sessão em que foram feitos
(`SRC`, `WK`, `FONTS`): ajustar no topo de `montar_video.py` e em `gerar_graficos.js` antes de rodar.
`montar_video_v1_com_gancho.py` é a versão da parte 1 (abre com uma frase-gancho antes do cartão); `montar_video.py` é a da parte 2 (abre direto no cartão).

## Etapas
1. `transcrever.py`: faster-whisper "small", pt, com tempos por palavra. O Hugging Face é bloqueado no ambiente; o modelo vem dos pacotes npm `@skillninja/shortmovie-telop-model-p0..p3` (concatenar as 4 partes em `model.bin`, conferir o sha256).
2. Revisar a transcrição: refazer os trechos duvidosos com `beam_size=10`, `temperature=0` e `initial_prompt` com o contexto. Corrigir por lista de substituições com tempo (`TIMED`) e **listar toda correção no arquivo de textos**. Nome de lugar ilegível sai da legenda, não se chuta.
3. `gerar_graficos.js` (Playwright/Chromium): tarjas de capítulo, frases em destaque e fundo dos cartões, a partir do `assets.json`.
4. `montar_video.py`: cortes, aproximação, dissolves, áudio, legendas e sobreposições.

## Parâmetros
- **Paleta:** Carvão #1A1C1B, Osso #F3EFE6, Petróleo #173F42, Cinza quente #B5AEA3, Cobre #A86B45 (cobre claro #D08A5C para texto sobre fundo escuro).
- **Fontes:** Archivo (títulos e legenda) e Source Serif 4 itálico (frases e subtítulos), de `@fontsource/archivo` e `@fontsource/source-serif-4`.
- **Cortes:** silêncios ≥ 0,9 s cortados deixando ~0,5 s; não cortar se sobrar trecho < 3 s (fala lenta). Fala dela inteira, sem tirar palavras.
- **Enquadramento:** troca a cada 7 a 20 s, em fim de frase. Padrão de 4 níveis de aproximação, com foco no rosto; em plano aberto, aproximação de 1,6 a 2,1×.
- **Transições:** dissolve de 6 quadros (0,2 s) nos cortes reais; fade de 0,35 s antes e depois dos cartões.
- **Legenda:** Archivo 54 px, até 6 palavras ou 34 caracteres por linha, palavra atual em cobre claro, fundo Carvão 80%.
- **Tarjas de capítulo:** canto superior esquerdo, título quebrando em 2 linhas (largura máx. 470 px) para não encostar no rosto, 4,4 s, entrando com deslize.
- **Frases em destaque:** 6 por vídeo, falas dela (permitido tirar só vícios como "né"), na lateral esquerda, no momento em que ela diz.
- **Cartões:** abertura e fechamento ("A HISTÓRIA CONTINUA"), fundo em degradê, linha em cobre.
- **Áudio:** montado à parte em PCM e codificado uma vez só; passa-altas 70 Hz e loudnorm I=-14, TP=-1,5.
- **Vídeo:** 1080p, 30 fps, cortes em quadros exatos (1/30 s), x264 crf 22 com `maxrate 9M`.
- **Sem:** música, efeitos sonoros e imagens de banco.

## Entrega (para cada vídeo)
Arquivo final, prévia leve (640 px, crf 32), `.srt`, e um `.md` com título + 2 alternativas, descrição, capítulos (≥ 10 s cada), tags, comentário fixado e **tabela de legendas corrigidas e pendências para a Ester aprovar**.

## Lições
- `anullsrc` causou "NaN" no AAC; usar `anoisesrc=a=0.00003` ou `aevalsrc=0`.
- Os tempos por palavra do Whisper esticam as palavras depois de pausas: detectar silêncio pelo áudio (`silencedetect`), não pelas palavras.
- Preview de 360p para mandar ao usuário; o final fica na pasta (fora do git: `*.mp4`).

## Vídeos curtos horizontais (montar_curtos.py)
Corta "melhores momentos" de um vídeo longo mantendo o mesmo acabamento. Entrada: `clips.json` (id, parte, início e fim em segundos do bruto, slug, título) e as transcrições/áudio de cada parte; `textos.json` (descrição, legenda curta, hashtags, ordem sugerida).
- **Escolha dos trechos:** fim e começo ajustados para limite de frase (palavra após `. ? !`); ~40 a 95 s; priorizar trechos que contêm uma frase em destaque.
- **Capa:** a tarja com o título já está visível no 1º quadro (sem fade-in) e some aos ~5 s; cartão final de 2,4 s ("vídeo completo no canal").
- **Cuidados:** cortar só palavras da própria frase (`pre`: 0 quando a palavra anterior termina colada), nada de palavra solta da frase anterior na legenda, sem fragmentos < 3 s depois de cortar silêncios.
- **Entrega:** vídeos em `reels/curtos/parte{N}/ID_slug.mp4` (fora do git), `TITULOS_E_DESCRICOES_curtos.md` e `programacao_curtos.csv` (colunas vazias de data, plataforma e status para a programação) via `gerar_textos_curtos.py`.
