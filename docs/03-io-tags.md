# Lista de I/O, tags e convenções

A lista mestra editável está em [../data/io-list.csv](../data/io-list.csv).

## Sinais de entrada

| Ref. | Tag | Tipo | Origem | Evidência |
| --- | --- | --- | --- | --- |
| AI-01 | LT-101 | Float | Medidor de nível | Tag e leitura visual confirmadas |
| AI-02 | FT-101 | Float | Medidor de vazão | Tag e leitura visual confirmadas |
| AI-03 | SP_LEVEL_101 | Float, escala a confirmar | Ajuste de referência do painel | Tag visível, uso não testado |
| DI-01 | PB_START_101 | Bool NO | Botão Start | Testado solto/pressionado |
| DI-02 | PB_STOP_101 | Bool NC | Botão Stop | Testado solto/pressionado |
| DI-03 | PB_RESET_101 | Bool NO | Botão Reset | Testado solto/pressionado |

## Sinais de saída

| Ref. | Tag | Tipo | Destino | Evidência |
| --- | --- | --- | --- | --- |
| AO-01 | LCV-101 | Float, 0–10 V | Válvula de entrada | Comando manual `FORCED` |
| AO-02 | FCV-101 | Float, 0–10 V | Válvula de descarga | Comando manual `FORCED` |
| DO-01 | HL_RUN_101 | Bool | Luz Run | Tag visível, comando CLP ausente |
| DO-02 | HL_STOP_101 | Bool | Luz Stop | Tag visível, comando CLP ausente |
| DO-03 | HL_RESET_101 | Bool | Luz Reset | Tag visível, comando CLP ausente |

## Semântica de entradas digitais

| Tag | Solto | Pressionado |
| --- | --- | --- |
| PB_START_101 | FALSE (0) | TRUE (1) |
| PB_RESET_101 | FALSE (0) | TRUE (1) |
| PB_STOP_101 | TRUE (1) | FALSE (0) |

**NO** = normalmente aberto; **NC** = normalmente fechado. O Stop é operacional: não equivale a uma função de parada de emergência certificada.

## Endereçamento: ainda em aberto

Os códigos `AI-01` e `DI-01` servem para **inventário**, não são endereços `%IX`, `%QX`, nem offsets Modbus. Os endereços, tipos de registradores, ordem de dados e escala de transporte serão documentados somente após configuração e teste de comunicação.

No driver Modbus TCP/IP Client do Factory I/O, grandezas analógicas podem passar por *scale factor* ao trafegar em registradores. Isso exige validação de conversão no SoftPLC; não assumir que o número bruto 10.0 chega como Float IEEE 754 automaticamente.

## Observações para revisão

1. Confirmar no Factory I/O a escala e o comportamento de `SP_LEVEL_101`.
2. Confirmar mapeamento de todas as luzes via CLP.
3. Exportar configuração do driver e arquivo nativo da cena.
4. Adicionar a coluna de endereços reais depois do comissionamento do Modbus.

**Fonte:** [Factory I/O — Modbus TCP/IP Client](https://docs.factoryio.com/manual/drivers/modbus-client/).
