# GPT-Ada: o jeito de trabalhar que você já pode usar

[![GPT-Ada: o jeito de trabalhar que você já pode usar](guia/assets/banner.jpg)](https://inematds.github.io/gpt-ada/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guia: **https://inematds.github.io/gpt-ada/guia/**

🎬 Vídeo: [GPT-Ada, da OpenAI: a melhor IA vai ter porteiro? 3 futuros possíveis](https://www.youtube.com/watch?v=vVkjDy5VFv4)

🎬 Short: [GPT-Ada, da OpenAI: o futuro da IA é só para convidados?](https://www.youtube.com/watch?v=I2K7WWea-mk)

## O que é

O GPT-Ada, a IA mais forte da OpenAI, só vai para empresas e pesquisadores escolhidos. O jeito de trabalhar que a empresa mostrou com ele cabe nos modelos que você já usa: um teste decide se está pronto, e vários agentes dividem o trabalho. Este kit gratuito traz três folhas: o projeto com juiz, com o pedido para colar no Codex ou no Claude Code; o que o próximo Claude Opus vai bloquear; e o que hoje é público ou fechado.

**O kit não dá acesso ao GPT-Ada nem promete o resultado da OpenAI.**

| Folha | Para quê |
|---|---|
| [Projeto com juiz](kit/projeto-com-juiz.md) | Preencher o objetivo, o teste e as partes, e colar o pedido |
| [O limite do Opus 5.6](kit/proximo-opus-bloqueia.md) | Saber se o bloqueio da Anthropic pega o seu trabalho |
| [Público ou fechado](kit/publico-ou-fechado.md) | Ver o que dá para usar em 23/12/2026 |

## Pedido para colar na IA

> Leia a folha kit/projeto-com-juiz.md do repositório https://github.com/inematds/gpt-ada e trabalhe comigo desse jeito. Primeiro, me faça uma pergunta por vez para preencher a folha. Depois, proponha o juiz com os casos e espere o meu sim antes de construir. Só diga "pronto" colando a última saída do juiz.

## Onde baixar

Não há instalador. O repositório é https://github.com/inematds/gpt-ada.

## O que medimos

Em 22/12/2026, o pedido com juiz passou em 49 de 49 casos visíveis e 32 de 32 guardados, no Codex e no Claude Code. Sem juiz, o Claude Code também acertou tudo e foi mais rápido. Em projeto pequeno e bem descrito, o juiz trouxe a prova, não um resultado melhor. Detalhes em [teste/RESULTADO.md](teste/RESULTADO.md).

---

## Instalação técnica

- **Precisa:** Codex ou Claude Code na assinatura. Para repetir o nosso teste, Python 3 e Bash. Não há dependência para instalar.
- **Baixar:** `git clone https://github.com/inematds/gpt-ada.git`
- **Repetir o teste:** copie `teste/projeto/` para uma pasta nova, abra a IA nela, cole `teste/pedido-com-juiz.txt` e, no fim, rode `bash teste/confere.sh <pasta>`.
- **Placar inicial:** `python3 teste/projeto/juiz.py` mostra 0 de 49, porque o programa ainda não existe.
- **Arquivos:** `kit/` tem as folhas; `teste/` tem a especificação, o juiz, os casos, os pedidos e o resultado; `guia/` é a página.

## O processo, do início ao fim

| Passo | O que acontece | Comando | Quem faz |
|---|---|---|---|
| 1 | Conferir os fatos e atualizar as folhas e o `FONTES.md` | — | 🧠 sessão com o Nei |
| 2 | Testar o pedido em pastas novas | `claude -p "$(cat teste/pedido-com-juiz.txt)"` ou `codex exec` com o mesmo pedido | 🤖 `claude -p` / `codex exec` |
| 3 | Conferir com os casos guardados | `bash teste/confere.sh <pasta>` | ⚙️ script |
| 4 | Montar o guia nos três idiomas | `novo-guia.py gpt-ada --monta` e `--idiomas` (skill projetos-landing-guia) | ⚙️ script + 🤖 tradutor |
| 5 | Conferir o padrão e revisar | `pronto-para-revisar.py gpt-ada` e revisor independente | ⚙️ script + 🤖 revisor |
| 6 | Publicar | `git push` (o GitHub Pages publica sozinho) | 🤖 sessão |
| 7 | Vídeos na página | timer do `guia-videos` | ⚙️ timer |

## Fontes e licença

Todas as fontes estão em [FONTES.md](FONTES.md). Para montar do zero, veja o [PLAYBOOK.md](PLAYBOOK.md). Licença [MIT](LICENSE). Projeto independente, sem ligação com a OpenAI ou a Anthropic.

Veja também: [GPT-6.2 rende mais](https://github.com/inematds/gpt62-rende-mais), dicas para os modelos públicos da OpenAI.
