# Fontes e regras dos posts do LinkedIn

## Para quem falamos (ICP realinhado em 29/11/2026 — ver `contexto/01_DOCUMENTOS_CONTEXTO/DESENVOLVE_MAIS_ICP_REALINHADO_2026-11-29.pdf`)
- **ICP central: o adulto em construção.** Pessoa física, economicamente ativa, com responsabilidades reais, que sente distância entre a vida atual e a que quer construir. Quer clareza, direção e coerência; reconhece padrões que a travam.
- Portas de entrada (hipóteses, não segmentos validados): profissionais em busca de direção; autônomos e liberais; pessoas em transição; pessoas que querem sair do automático.
- **NÃO é o público:** dono de empresa, gestor de equipe, RH, comprador de consultoria (território da Genoma); quem busca tratamento clínico; consumidor de motivação passiva.
- Tradução de linguagem: dono sobrecarregado → pessoa sobrecarregada; gestor que não delega → pessoa que não organiza prioridades; empresa dependente do dono → pessoa presa a padrões; crescimento empresarial → crescimento pessoal e profissional; liderança de equipes → autoliderança; decisões empresariais → decisões de vida e carreira.
- Começar pelo problema reconhecível, não pelo livro/método/ferramenta. A referência explica; a experiência do Manoel dá concretude; termina numa ação observável.
- Tese: "Existe uma vida só" — demonstrar com decisões concretas, não só como slogan.
- Manoel trabalha sozinho, de forma independente: não falar como dono de empresa estruturada nem citar "meu trabalho com empresas" como credencial do Desenvolve Mais.
- CTA: conversa individual de orientação pelo WhatsApp. Sem promessa clínica, sem preço inventado.

## Duas fontes, mesmo peso (decisão do Manoel em 25/11/2026)
1. **Vídeos do Desenvolve Mais** — "ali também é o ouro"; é o que mais tem a ver com o LinkedIn. Cada vídeo rende vários posts (um por descoberta/bloco), e o post pode apontar para o vídeo.
   Vídeos publicados até 11/11/2026: "Eu sei, mas não faço"; "O que você não vê" (ser bom em algo não basta); "O teste de 7 dias"; "Como saber se você está no caminho certo"; "Por que escrever um diário"; "Ikigai – 4 perguntas para começar"; "O Poder do Hábito" (gatilho → rotina → recompensa); "As Armas da Persuasão" (reciprocidade, coerência, prova social). Conferir no canal quais saíram depois.
2. **Diário de Bordo** (Google Drive) — princípios e aprendizados profissionais, com o filtro de privacidade abaixo.

Mistura sugerida por lote de 7: ~4 posts de vídeos do canal + ~3 do Diário de Bordo. Não repetir tema já publicado.

# Regras para usar o Diário de Bordo como fonte de posts (LinkedIn)

Decisão do Manoel em 25/11/2026: a pasta "Diário de Bordo" no Google Drive pode ser fonte de temas,
separando o pessoal do profissional. **Todo lote passa pela aprovação dele antes de ser agendado.**

## Nunca expor
- Nomes de pessoas: família, sócios, parceiros, colegas, pastores, clientes ou funcionários de clientes.
- Nomes de empresas clientes ou parceiras e detalhes de projetos/diagnósticos delas.
- Finanças pessoais: dívidas, cartão, faturamento, valores, metas financeiras pessoais.
- Igreja: situação da comunidade, prédio, conversas com liderança.
- Lutas e hábitos pessoais (mesmo quando o diário fala "sem entrar em detalhes").
- Saúde, idade, vida dos filhos, relacionamento conjugal.
- Tensões de parceria/sociedade (ex.: dependência de sócio, divisão de clientes).
- Ferramentas internas e automações pessoais (nomes de bots, sistemas de organização).

## Pode aproveitar
- Princípios e aprendizados gerais (ex.: "entender antes de sair fazendo", "obesidade intelectual").
- Decisões de método de trabalho, contadas em 1ª pessoa sem identificar terceiros.
- Perguntas de reflexão que o próprio Manoel se fez, quando servem ao leitor.
- Referências bíblicas com moderação (o LinkedIn é do Desenvolve Mais; fé pode embasar o tom, não ser o assunto).

## Voz do Manoel (pedido de 29/11/2026: "trabalha cada vez mais a minha forma de falar")
Escrever como ele fala nos vídeos, não como "post de LinkedIn". Marcas reais tiradas das transcrições:
- Conversa direta com o leitor: "Deixa eu te fazer uma pergunta…", "Pensa comigo…", "Vou dar um exemplo.", "E aí eu te pergunto…"
- Checagens e pausas: "Percebe?", "tá?", "né?", "beleza?", "olha só que interessante", "presta atenção numa coisa".
- Admite a própria dificuldade antes de ensinar: "Comigo, se eu não tomar cuidado, acontece toda hora.", "Estou falando de mim.", "Eu também caio nessa."
- Repetição para martelar: "o tempo vai passar… daqui seis meses vão ter passado seis meses… o tempo vai passar."
- Exemplos de vida comum (emprego ruim que a pessoa reclama mas não atualiza o currículo; abrir negócio e passar meses escolhendo o nome e o logo; WhatsApp e Instagram na hora da tarefa).
- Fechamentos curtos e firmes: "Não basta saber o que precisa ser feito, é preciso começar a fazer.", "Existe uma vida só."
- Contrastes e humor leve ("um pode ser corintiano e o outro palmeirense dentro da mesma casa").
- Evitar: tom de guru/coach de palco, jargão corporativo, frases de efeito genéricas, listas frias sem a conversa em volta.
- Sempre que possível, usar uma frase que ele realmente disse no vídeo (entre aspas ou parafraseada de perto).

## Formato dos posts
- Voz do Manoel (skill estilo-manoel), adaptada ao LinkedIn: direto, caloroso, perguntas, imagens do cotidiano.
- 1 linha em branco entre parágrafos, frases curtas, emojis pontuais (👉 ✅ ❌ 🔸 💬 📲), sem poluir.
- Fecha com pergunta ao leitor + convite curto para o WhatsApp (https://wa.me/5512991337474) + 3 hashtags.
- O convite vai no corpo do post (o mLabs não publica 1º comentário no LinkedIn).
- Arte 1080x1350 na **identidade D+** (guia em `carrosseis/README.md`): gerar com `node linkedin/artes/gerar_post_dmais.js <lote.json>`, campos por post: `tema`, `kicker`, `titulo`, `frase`. Fundo cinza-papel, Inter 800, laranja só no rótulo, logo pequeno no cabeçalho (nunca em destaque). O modelo antigo (`gerar_lote.js`, azul/ciano/amarelo) está aposentado desde 30/11/2026.
- Não inventar histórias, números, clientes ou resultados.

## Agenda
- 1 post por dia, 15h (Brasília) — mudado de 8h para 15h pelo Manoel em 30/11/2026, LinkedIn pessoal "Manoel Gonçalves" (perfil mLabs "Planejamento", canal linkedin_personal).
