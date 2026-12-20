# Engenharia reversa — 3 referências (humor bíblico animado, 9:16)

Método: ffprobe, detecção de corte (ffmpeg scene), loudness EBU R128, contact sheets a cada 3 s e leitura dos quadros.
Sem transcrição automática (não há Whisper no ambiente): falas lidas das legendas queimadas.

## Dados técnicos (iguais nos 3)
720x1280, 30 fps, H.264 + AAC 44,1 kHz estéreo, ~-14 LUFS integrado (padrão Reels/Shorts).

| | A "João escrevendo sobre Pedro" | B "TODA a Bíblia" (@feliz7play) | C "Confundindo o inimigo" (@brunozoinc) |
|---|---|---|---|
| Duração | 79,7 s | 89,0 s | 32,8 s |
| Cortes (scene>0.2) | ~2 (animação contínua em loop) | ~44 (≈1 a cada 2 s) | ~11 (≈1 a cada 3 s) |
| Formato | Letterbox: imagem quadrada no centro, faixa preta em cima e embaixo | Tela cheia | Tela cheia |
| Texto | Título fixo branco (Roboto-like) na faixa preta superior: "Como eu imaginava João escrevendo sobre Pedro:" | Legenda amarela pequena, centro-baixo, sem caixa | Título amarelo fixo no topo ("CONFUNDINDO O INIMIGO") + legenda branca MAIÚSCULA, fonte de quadrinho, contorno/brilho preto, ~1/3 da altura |
| Loudness | -14,0 LUFS, LRA 13 | -14,4 LUFS, LRA 7,1 | -14,2 LUFS, LRA 9,6 |

## Padrões comuns (a receita)
1. **Gancho em texto, não em fala**: premissa na tela nos primeiros 0–2 s (A: frase-título; C: título fixo; B: cena já em ação).
2. **Uma ideia, um personagem, uma tensão** (rivalidade, "ler só o que convém", pedido de bênção que vira confusão). Sem explicação teológica antes da piada.
3. **Legenda = ritmo**: frases de 2–5 palavras, trocam junto com a fala, contraste alto (amarelo ou branco com contorno). Máx. 2 linhas, nunca cobre o rosto.
4. **Cena troca a cada 2–3 s** (B/C) ou **um plano único com pequena animação** (A). Variação de plano: close no rosto para a reação, plano aberto para a situação.
5. **Virada/punchline no último terço**; B usa cartão preto "Mais tarde…" como elipse e fecha com cartão de marca (logo) de ~3 s.
6. **Áudio**: voz sempre ~-14 LUFS, silêncios curtos como "respiro" antes da piada; sem música alta competindo.
7. **Marca d'água discreta** (@perfil) no topo (B) ou lateral (C).

## Como aplicar no Seu Missias (proposta)
- Se for animação/ilustração: precisamos das artes. Eu não gero as cenas, só monto.
- Se for corte de vídeo seu: aplicar a receita (título fixo no topo, legenda curta amarela/branca com contorno, corte a cada 2–3 s com zoom 105–115% alternado, cartão final com marca, -14 LUFS).
- Pipeline: ffmpeg (corte, zoom, loudnorm=I=-14, legendas .ass) ou Remotion para tarjas/títulos animados.

## Limites
- Não copiei arte, roteiro nem marca dos criadores; só o padrão de edição.
- Fontes exatas não identificáveis (legenda B ~ rounded sans amarela; C ~ fonte de quadrinho condensada).
