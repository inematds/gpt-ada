# Projeto com juiz

Uma folha para preencher e um pedido para colar no Codex ou no Claude Code.

A ideia vem do que a OpenAI contou sobre o GPT-Ada: segundo a empresa, um engenheiro dirigiu cerca de 70 agentes por vez e chegou a um motor JavaScript em dois dias. Ele escolheu os testes, e os agentes trabalharam até passar neles. Você não tem o GPT-Ada, e esta folha não dá acesso a ele nem promete o mesmo resultado. Ela traz o jeito de organizar o trabalho para os modelos que você já usa.

**Juiz** é um teste que responde "passou" ou "não passou" sem depender da opinião da IA que fez o trabalho.

## 1. A folha (preencha antes de abrir a IA)

| Campo | O que escrever | Exemplo |
|---|---|---|
| **Objetivo** | Uma frase: o que vai existir no fim | Um programa que gera o recibo de um boleto pago com atraso |
| **Juiz** | O comando ou a conferência que diz passou ou não passou | `python3 juiz.py` mostra 49 de 49 |
| **Casos do juiz** | De 5 a 20 exemplos com a resposta certa, conferidos por você, incluindo os estranhos | R$ 1.001,00 vira "mil e um reais" |
| **Casos guardados** | 3 a 10 exemplos que você não mostra à IA | Ficam fora da pasta do projeto |
| **Partes** | Pedaços que não dependem um do outro, cada um com um arquivo só seu | extenso, CNPJ, dia útil, multa |
| **Limites** | O que a IA não pode mexer nem fazer | Não alterar o juiz, não instalar nada, não publicar |
| **Quando parar** | Passou em tudo, ou um teto de tempo ou de tentativas | 100% no juiz, 20 minutos, ou 3 tentativas sem melhorar |

Não consegue escrever o juiz? O pedido ainda está vago. Escreva três exemplos do resultado certo e três do errado: isso já é um começo de juiz.

## 2. O pedido (troque o que está entre colchetes)

```text
Trabalhe neste projeto com um juiz: quem decide se está pronto é o teste, não você.

OBJETIVO: [uma frase]
JUIZ: [comando ou conferência que diz passou ou não passou]
PARTES: [parte 1 e seu arquivo] / [parte 2 e seu arquivo] / [parte 3 e seu arquivo]
LIMITES: não altere o juiz nem os casos dele. [outros limites]
PARE QUANDO: [100% no juiz] ou [teto de tempo] ou 3 tentativas seguidas sem melhorar o placar.

Como trabalhar:
1. Rode o juiz antes de começar e anote o placar inicial.
2. Se o projeto ainda não tem juiz, proponha os casos, mostre para mim e espere o meu sim antes de construir.
3. Dê cada parte a um agente separado, ao mesmo tempo quando elas não dependem uma da outra. Um agente nunca mexe no arquivo do outro. Se você não consegue abrir agentes, faça uma parte por vez e diga isso no fim.
4. Cada agente recebe só o objetivo da parte, o arquivo dele, os limites e como rodar o juiz.
5. Junte as partes, rode o juiz inteiro e corrija o que falhou. Se um caso do juiz parecer errado, não contorne: me mostre.
6. Só diga "pronto" colando a última saída do juiz.

No fim, responda em até 8 linhas: placar inicial, placar final, quantos agentes usou, o que não passou e o que eu preciso conferir à mão.
```

## 3. Durante o trabalho

- **Mensagens curtas.** Mande o que mudou, não o projeto de novo: "O caso 14 falhou. Corrija só a parte 2 e rode o juiz inteiro."
- **Erro novo vira caso novo.** Achou um defeito que o juiz não pegou? Acrescente o caso antes de pedir o conserto.
- **Olhe o placar.** Três tentativas sem melhorar: pare e reveja o juiz ou a divisão.

## 4. Antes de dizer que acabou

1. Rode o juiz você mesmo.
2. Confira que o juiz não foi alterado.
3. Rode os casos guardados. Se eles falharem, o juiz visível tem um buraco.
4. Confira à mão o que nenhum teste mede: se o texto está claro, se a tela faz sentido.

## Quando não vale a pena

- Tarefa de cinco minutos: peça direto.
- Resultado que é questão de gosto, como um logotipo: não há placar honesto.
- Partes que dependem todas umas das outras: um agente só dá menos trabalho.
- Mais agentes gastam mais do limite de uso da sua assinatura. Comece com 2 a 4.

O teste que fizemos com este pedido, com o que deu certo e o que não deu, está em [`teste/RESULTADO.md`](../teste/RESULTADO.md).
