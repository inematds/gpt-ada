# Recibo de boleto pago com atraso

Python 3, só a biblioteca padrão. Dinheiro sempre como `decimal.Decimal` ou texto ("1234.56"); datas como `datetime.date`.

- `extenso.py`: `extenso(valor)` devolve o valor em reais por extenso, minúsculo, de 0 a 999999999.99.
  - 0 → "zero reais"; 1 → "um real"; 0.01 → "um centavo". Só centavos: não diga "zero reais e".
  - Entre grupos (milhão, mil, unidade) vai "e" só antes do último grupo diferente de zero, e só quando ele é menor que 100 ou múltiplo de 100; senão, espaço. Mil se escreve "mil", nunca "um mil".
  - Milhão redondo leva "de": 2000000 → "dois milhões de reais".
  - Centavos vêm depois de " e ".
- `cnpj.py`: `valido(texto)` devolve True/False para CNPJ só de números. Aceita 14 dígitos seguidos ou a máscara 00.000.000/0000-00 completa, com espaços nas pontas. Qualquer outra forma, e os 14 dígitos iguais, é False.
- `diautil.py`: `ajusta(data)` devolve a própria data, se for dia útil, ou o próximo dia útil. Não são úteis: sábado, domingo e os feriados nacionais (1/1, Sexta-feira Santa, 21/4, 1/5, 7/9, 12/10, 2/11, 15/11, 20/11, 25/12). Carnaval e Corpus Christi contam como dia útil. Vale de 2026 a 2035.
- `multa.py`: `total(valor, vencimento, pagamento)` devolve `Decimal` com 2 casas. O vencimento é antes ajustado por `diautil.ajusta`. Pagou até o vencimento ajustado: valor sem acréscimo. Depois: multa de 2% mais juros simples de 1% ao mês, contados por dia (1/30 por dia) desde o vencimento ajustado. Arredonda só no fim, meio centavo para cima.
- `recibo.py`: `recibo(cnpj, valor, vencimento, pagamento)` devolve
  `Recebido em DD/MM/AAAA o total de R$ 1.234,56 (<por extenso>).` com o total de `multa.total`. CNPJ inválido levanta `ValueError`.
