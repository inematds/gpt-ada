# Resultado do teste do pedido

22/12/2026, Linux. Uma rodada de cada. O projeto é pequeno: cinco arquivos em Python que geram o recibo de um boleto pago com atraso ([especificação](projeto/ESPECIFICACAO.md)).

| | Codex com juiz | Claude Code com juiz | Claude Code sem juiz |
|---|---|---|---|
| Placar inicial | 0 de 49 | 0 de 49 | não tinha juiz |
| Casos visíveis | 49 de 49 | 49 de 49 | 49 de 49 (conferidos depois) |
| Casos guardados, que a IA não viu | 32 de 32 | 32 de 32 | 32 de 32 |
| Agentes abertos | 5 | 5, sendo 3 ao mesmo tempo | nenhum |
| Tempo | 67 s | 224 s | 52 s |
| Mensagens nossas | 1 | 1 | 1 |
| Juiz alterado? | não | não | não se aplica |

Modelos: `gpt-6.3-astra` no Codex 0.179.0 e `claude-opus-5-6` no Claude Code 2.1.356.

## O que isso mostra

- **O pedido funciona.** As duas IAs abriram os agentes, não mexeram no juiz e colaram o placar no fim.
- **O juiz não melhorou o resultado aqui.** Sem ele, o Claude Code também acertou tudo, em menos de um quarto do tempo. A especificação já trazia os casos estranhos.
- **O que ele trouxe foi a prova.** Com juiz, o placar já veio na resposta, e o Claude Code disse o que o juiz não cobria: feriados fora de 2027 e valores quebrados em milhões.

## O que isso não mostra

- Uma rodada por caso não mede qual IA é melhor nem quanto o tempo varia.
- Não testamos um projeto grande, que é onde a divisão deveria ajudar. Não sabemos se ajuda.
- As sessões rodaram num computador que já tinha instruções próprias para as IAs, o que pode mudar tempo e jeito de responder.
- Isto não é comparação com o GPT-Ada, a que não temos acesso.

## Como repetir

Pedidos: [com juiz](pedido-com-juiz.txt) e [sem juiz](pedido-sem-juiz.txt). Código que saiu: [saidas/](saidas/). Conferência: `bash teste/confere.sh teste/saidas/claude-com`.
