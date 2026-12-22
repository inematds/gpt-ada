# PLAYBOOK: um projeto com juiz, da pasta vazia ao placar completo

Guia: https://inematds.github.io/gpt-ada/guia/ · Folha: [kit/projeto-com-juiz.md](kit/projeto-com-juiz.md)

## 1. O que você vai construir

Um projeto em que um teste, e não a IA, decide se acabou. O exemplo é o deste repositório: um programa que gera o recibo de um boleto pago com atraso.

```text
especificação ──> juiz + casos ──> placar inicial (0 de 49)
                                      │
        ┌──────────┬──────────┬───────┴──┐
     extenso     cnpj      diautil ──> multa      um agente por arquivo
        └──────────┴────┬─────┴──────────┘
                     recibo ──> juiz inteiro ──> casos guardados
```

## 2. Antes de começar

- Codex ou Claude Code na assinatura, Python 3 e Bash. Sem chave de API.
- Testado em Linux em 22/12/2026.

## 3. A árvore

```text
meu-projeto/
├── ESPECIFICACAO.md     # o que cada arquivo faz, com exemplos
├── juiz.py              # roda os casos e mostra o placar; sai 0 só com tudo certo
├── casos.json           # entrada e resposta certa
└── (os .py que a IA vai criar)
fora-da-pasta/
└── casos-guardados.json # a IA não vê
```

## 4. Passo a passo

1. **Escreva a especificação.** Uma linha por arquivo, com exemplos do que é estranho. Modelo: [teste/projeto/ESPECIFICACAO.md](teste/projeto/ESPECIFICACAO.md).
2. **Escreva os casos.** Confira cada resposta à mão. Formato em `casos.json`: `"cnpj": [[["11222333000181"], true]]`.
3. **Separe os casos guardados** e deixe-os fora da pasta.
4. **Copie o juiz** de [teste/projeto/juiz.py](teste/projeto/juiz.py) e adapte a função `roda` às suas partes.
5. **Rode antes de construir:** `python3 juiz.py`. Tem de falhar em tudo. Juiz que passa sem programa está quebrado.
6. **Guarde a impressão digital do juiz:** `sha256sum juiz.py casos.json > ../juiz.sha`.
7. **Cole o pedido** da folha na IA, com os campos preenchidos.
8. **Confira:** `sha256sum -c ../juiz.sha`, `python3 juiz.py` e `python3 juiz.py ../fora-da-pasta/casos-guardados.json`.

Os passos 6 e 8 rodam de dentro da pasta do projeto.

## 5. Quando algo dá errado

| Sinal | O que fazer |
|---|---|
| O placar para de subir | Pare na terceira tentativa e reveja o caso que falha |
| Visíveis passam e guardados falham | Falta um caso no juiz. Acrescente um parecido e rode de novo |
| O juiz mudou | Volte ao original e repita o passo 7 |
| Dois agentes no mesmo arquivo | Refaça a divisão ou use um agente só |

## 6. Agendar

Não precisa. Se o projeto muda sempre, rode `python3 juiz.py` antes de cada entrega.
