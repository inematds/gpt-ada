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

## Quanto custa

O guia e o kit são gratuitos e não cobram por uso. Para usar o pedido, você precisa de uma assinatura com Codex ou Claude Code, e o trabalho gasta o limite do seu plano. O kit não traz o preço da assinatura: confira o preço no site oficial.

- **🧠 IA:** Ajuda a preencher a folha, propõe o teste, divide as partes entre agentes, faz e corrige. Cada agente a mais gasta mais do limite do seu plano.
- **⚙️ Programa, sem IA:** O juiz, um teste em Python que roda no seu computador. Ele compara cada resposta com o gabarito e mostra o placar, sem gastar IA.

## O que vem no kit

Este kit serve para você organizar um projeto com a IA de modo que um teste, e não a palavra dela, diga se cada caso passou, usando os modelos públicos de hoje. Para isso, você recebe:

**As peças principais**

- **[Folha do projeto com juiz](kit/projeto-com-juiz.md)**: mostra o que definir antes de abrir a IA: objetivo, teste, casos, partes, limites e hora de parar.
- **[Pedido para colar na IA](kit/projeto-com-juiz.md)**: orienta a IA a dividir o trabalho entre agentes, não mexer no teste e só dizer pronto com o placar colado.
- **[O limite do Claude Opus 5.6](kit/proximo-opus-bloqueia.md)**: mostra, caso a caso, o que a Anthropic bloqueia na criação de modelos de linguagem e o que não é alvo.
- **[Público ou fechado](kit/publico-ou-fechado.md)**: compara o que a OpenAI e a Anthropic liberam ao público e o que guardam, com data de 23/12/2026.

**O que vem junto**

- **[Playbook](PLAYBOOK.md)**: ensina a montar um projeto com juiz, da pasta vazia à conferência final, e o que fazer quando algo dá errado.
- **[Projeto de exemplo com juiz](teste/projeto)**: traz a descrição de um recibo de boleto atrasado, 49 casos e o programa que mostra o placar por parte.
- **[Conferência com casos guardados](teste/confere.sh)**: roda os 49 casos visíveis e mais 32 separados no código do exemplo, e avisa se o juiz da pasta foi alterado.
- **[Resultado do nosso teste](teste/RESULTADO.md)**: compara três rodadas, com e sem juiz, e conta também o que o teste não prova.
- **[Programas que as IAs entregaram](teste/saidas)**: guarda o código das três rodadas, para você ler ou conferir de novo.
- **[Lista de fontes](FONTES.md)**: reúne os links que sustentam as afirmações do kit, para você conferir por conta própria.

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
