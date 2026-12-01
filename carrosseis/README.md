# Carrosséis D+ — guia da identidade

Modelo: carrossel editorial de "conteúdo de marca" (referência: carrossel MegaFreio / BB Empresas, 8 slides).
Adaptado para a D+ **sem** o nome nem o logo do jornal. O logo da D+ aparece só como detalhe, no cabeçalho.

**Conteúdo:** siga o `ROTEIRO_CARROSSEL.md` (gancho, promessa, 3 blocos, exercício, fechamento). Exemplo completo: `2026-12_sei-mas-nao-faco/`.

## Como fazer um novo carrossel
1. Copie a pasta `2026-12_por-que-voce-diz-sim/` e dê um novo nome (`AAAA-MM_tema`).
2. Edite os textos no `carrossel.html` (cada `<section class="slide">` é um slide).
3. **Sem fotos (padrão):** use os blocos tipográficos abaixo no lugar da foto. **Com fotos:** parta de `com-fotos.html` e coloque as imagens em `fotos/`.
4. Gere os PNGs: `node carrosseis/gerar.js carrosseis/<pasta>` → saem em `<pasta>/png/` (1080×1440).
   Para outro arquivo: `node carrosseis/gerar.js carrosseis/<pasta> com-fotos.html`.

## Blocos sem foto (substituem a imagem)
| Bloco | Classe | Quando usar |
|---|---|---|
| Destaque escuro | `.destaque` + `.gigante` ou `.frase` | capa, a pergunta/frase-chave do carrossel |
| Destaque claro | `.destaque.claro` | contraste/conceito (ex.: "Influência ≠ manipulação") |
| Pensamento | `.destaque` com `.frase` entre aspas | o que a pessoa pensa na hora (cena reconhecível) |
| Escada | `.escada` (3 degraus) | algo que cresce aos poucos |
| Eco | `.eco` (frase repetida sumindo) | "todo mundo", repetição, padrão automático |

Regra: no máximo um bloco escuro grande por slide; o laranja só numa palavra ou num sinal.

## Identidade (não mudar sem decidir)
| Elemento | Valor |
|---|---|
| Formato | 1080×1440 (3:4), margem lateral de 80px |
| Fundo | `#ECECEA` (cinza-papel), igual em todos os slides |
| Títulos | Inter 800, tracking −3,5%, entrelinha 1,0; 72px (capa 80px) |
| Corpo | Inter 400, 34px, `#2B2B2B`; destaques em **negrito** preto |
| Rótulo (kicker) | Inter 600, 24px, CAIXA ALTA, espaçado, `#DB4721`: **o único uso de cor** |
| Cards | `#F7F7F5`, cantos de 28px, número/palavra grande + legenda cinza |
| Citação | barra laranja de 6px à esquerda, frase em 44px negrito, autoria em cinza |
| Fotos | cantos de 28px, foto real (nunca rosto inventado) |
| Cabeçalho | logo + Desenvolve Mais · divisor · tema …… `02/08` |
| Rodapé | legenda curta à esquerda · "Arraste →" à direita |
| Último slide | card preto de chamada com botão circular branco |
| Marca | **Logo oficial (silhueta de braços erguidos)**, sempre pequeno: 40px no cabeçalho, ao lado de "Desenvolve Mais". **Nunca em destaque.** Arquivos em `modelo/marca/`: `circulo.png` (padrão), `figura.png`, e versões `-branco` para fundo escuro. A marca tipográfica "D+" saiu de uso |

## Os 7 layouts disponíveis (no exemplo)
1. **Capa**: marca gigante, rótulo, título grande, foto grande.
2. **Gancho**: título + corpo + 3 cards + citação.
3. **Foto no topo + citação**: um mecanismo/ideia.
4. **Texto + foto + card largo**: palavra/número com legenda.
5. **Foto vertical + card gigante**: um número ou palavra de impacto.
6. **Lista numerada**: perguntas/passos (o slide mais salvável).
7. **Foto + 2 cards**: contraste (ex.: persuasão × pressão).
8. **Fechamento**: título + foto + chamada escura.

## Regras de conteúdo
- Um slide = uma ideia. Título curto (até ~8 palavras), corpo com 1 ou 2 frases.
- Voz do Manoel: conversa direta ("pensa comigo", "percebe?", "tá?"), admite a própria dificuldade antes de ensinar.
- Não inventar números, citações atribuídas a pessoas reais ou ofertas. Nada de preço enquanto a oferta não estiver fechada.
- Chamada final: convite honesto para conversa de orientação (WhatsApp na bio / descrição).
- Slide em vídeo (como o 07 do modelo): dá para fazer depois com o mesmo layout e um `<video>` dentro de `.foto`, exportando em MP4.
