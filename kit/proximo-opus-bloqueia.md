# O que o Claude Opus 5.6 bloqueia e o que não bloqueia

Fonte: post da Anthropic de 18/12/2026, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research). O modelo saiu em 21/12/2026, com o bloqueio em vigor: [Claude Opus 5.6 e Sonnet 5.6](https://www.anthropic.com/news/claude-opus-5-6). Conferido em 23/12/2026.

**LLM** é o modelo de linguagem, a tecnologia por trás do Claude e do ChatGPT. O bloqueio é sobre **criar** esses modelos, não sobre usá-los.

| Você quer… | O que acontece no Opus 5.6 |
|---|---|
| Programar um site, um app ou uma automação | Não é alvo |
| Treinar um modelo que não é de linguagem: financeiro, recomendação, antifraude | Não é alvo |
| Preparar dados para o pré-treino de um LLM (a primeira etapa da criação dele) | Bloqueado, em qualquer tamanho de modelo |
| Pesquisar tokenizador de LLM (a parte que corta o texto em pedaços) | Bloqueado, em qualquer tamanho |
| Pesquisar arquitetura, otimizador ou escala de LLM | Bloqueado, em qualquer tamanho |
| Ajuste fino (fine-tuning) de um modelo pronto | Não é alvo |
| Aprendizado por reforço (RL) e código de baixo nível para chip (kernel) | A maior parte não é bloqueada; kernel para certos chips fora do padrão é. A empresa espera novos bloqueios em modelos futuros |

## Quando o bloqueio aparece

- **É raro.** A empresa estima menos de 0,1% das sessões.
- **Você vê.** O aviso aparece na conversa.
- **Nos apps do Claude,** o pedido bloqueado passa sozinho para o Claude Opus 5.5.
- **Na API** (o acesso para programadores), quem desenvolve pode optar por essa troca.
- **Há engano.** A empresa admite que parte da pesquisa legítima é bloqueada, e às vezes trabalho sem relação.

## O que muda além do bloqueio

- Desde o Claude Fable 5.2, o treino dos modelos públicos segura a melhora em pesquisa de LLM, para ficar perto do Claude Opus 5.5 nessa área.
- Os modelos de pesquisa internos da Anthropic não têm esses limites. A própria empresa reconhece que é razoável alguém reclamar que ela guarda uma capacidade para si.
- Ela adiou o próximo grande pré-treino em pelo menos seis semanas.

## O que fazer

1. Seu trabalho está nas duas primeiras linhas? Você não é o alvo. Siga normalmente.
2. Está nas linhas bloqueadas? Anote com qual modelo o seu processo funciona hoje e planeje a troca.
3. Apareceu um bloqueio sem relação com LLM? Guarde o pedido e o aviso, e avise a empresa.
