"""Gera o .md e o .csv de programação dos curtos a partir de clips.json, textos.json e meta_*.json."""
import json, csv, os, sys, importlib.util
S = os.path.dirname(os.path.abspath(__file__)); WK = f"{S}/curtos"; OUT = "/home/user/Desenvolvemais/reels/curtos"
clips = json.load(open(f"{WK}/clips.json")); txt = json.load(open(f"{WK}/textos.json"))

def load_mod(path, name):
    spec = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m); return m
m1 = load_mod(f"{S}/build_hist2.py", "m1"); m2 = load_mod(f"{S}/build_part2.py", "m2")
tl1, _ = m1.build_timeline(); tl2, _ = m2.build_timeline()

def mmss(t): return f"{int(t // 60)}:{int(t % 60):02d}"
rows = []
for c in clips:
    meta = json.load(open(f"{WK}/meta_{c['id']}.json")); t = txt[c["id"]]
    o = (m1.src_to_out(tl1, c["a"] + 0.05) if c["part"] == 1 else m2.src_to_out(tl2, c["a"] + 0.05))
    rows.append(dict(ordem=t["ordem"], id=c["id"], parte=c["part"], arquivo=meta["file"], dur=meta["dur"],
                     titulo=c["title"], alt=t["alt"], desc=t["desc"], curta=t["curta"], tags=t["tags"],
                     nota=t["nota"], onde=mmss(o) if o is not None else "", quotes=len(meta["quotes"])))
rows.sort(key=lambda r: r["ordem"])

with open(f"{OUT}/programacao_curtos.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["ordem_sugerida", "id", "parte", "arquivo", "duracao_s", "titulo", "titulo_alternativo_1",
                "titulo_alternativo_2", "descricao", "legenda_curta", "hashtags", "no_video_completo", "observacao",
                "data_postagem", "plataforma", "status"])
    for r in rows:
        w.writerow([r["ordem"], r["id"], r["parte"], r["arquivo"], r["dur"], r["titulo"], r["alt"][0], r["alt"][1],
                    r["desc"], r["curta"], r["tags"], r["onde"], r["nota"], "", "", "a programar"])

L = ["# Vídeos curtos (16:9) da história da Ester: partes 1 e 2", "",
     "12 cortes horizontais, 1080p, com legenda, tarja de título já no primeiro quadro (serve de capa) e cartão final "
     "“vídeo completo no canal”. Os arquivos estão em `reels/curtos/parte1/` e `reels/curtos/parte2/`, nomeados "
     "`P{parte}-{nº}_{assunto}.mp4`; o `programacao_curtos.csv` tem as mesmas informações em planilha, com colunas "
     "vazias de **data**, **plataforma** e **status** para você preencher.", "",
     "> Textos em 1ª pessoa, para a Ester postar no próprio canal. Publicar depois dos vídeos completos, e a descrição "
     "de cada curto pode apontar para o vídeo completo.", "",
     "## Tabela de programação", "",
     "| Ordem sugerida | ID | Arquivo | Duração | Título | No vídeo completo |", "|---|---|---|---|---|---|"]
for r in rows:
    L.append(f"| {r['ordem']} | {r['id']} | `{r['arquivo']}` | {int(r['dur'])} s | {r['titulo']} | parte {r['parte']}, aos {r['onde']} |")
L += ["", "**Como montei a ordem:** alterno parte 1 e parte 2 para a série não ficar repetitiva, abro com os ganchos mais "
      "fortes (a parteira, “eu não chorava, eu batia”, o leão por dia) e deixo para o fim a mensagem de fechamento "
      "(“você não tem que ser perfeito”). É só uma sugestão: dá para postar em ordem cronológica de cada parte.", ""]
for part in (1, 2):
    L += [f"## Parte {part}", ""]
    for r in [x for x in rows if x["parte"] == part]:
        L += [f"### {r['id']}: {r['titulo']}", "",
              f"- **Arquivo:** `{r['arquivo']}` ({int(r['dur'])} s) · **Ordem sugerida:** {r['ordem']} · **No vídeo completo:** aos {r['onde']}",
              f"- **Título alternativo 1:** {r['alt'][0]}", f"- **Título alternativo 2:** {r['alt'][1]}", "",
              "**Descrição:**", "", r["desc"], "", "**Legenda curta (Facebook, Instagram, LinkedIn):**", "", r["curta"], "",
              f"**Hashtags:** {r['tags']}", ""]
        if r["nota"]: L += [f"**Atenção:** {r['nota']}", ""]
        L += ["---", ""]
L += ["## Revisar antes de programar", "",
      "- **A Ester precisa aprovar** os 12 cortes, os títulos e a ideia de usar trechos do relato dela.",
      "- **Legendas** automáticas, corrigidas por mim nos mesmos pontos listados nos arquivos de texto das partes 1 e 2 "
      "(`TITULOS_E_DESCRICOES.md` e `TITULOS_E_DESCRICOES_parte2.md`). O ponto mais incerto é “muito más” (P1-03, aos ~0:25 do corte).",
      "- **Nome da cidade:** no P1-06 a Ester cita uma cidade que não ficou legível. A legenda diz “pra lá”.",
      "- **Apelidos ofensivos:** aparecem na fala e na legenda de P2-01 e P2-02. Não estão em título nem em descrição.",
      "- **Cartão final e “parte 1/2”:** são nossos. O cartão diz “vídeo completo no canal” sem link; coloque o link na descrição ao programar.",
      "- **Miniaturas:** não fiz. A tarja de título no primeiro quadro funciona como capa; se quiser miniatura própria, é só pedir."]
open(f"{OUT}/TITULOS_E_DESCRICOES_curtos.md", "w").write("\n".join(L) + "\n")
print("ok", len(rows))
