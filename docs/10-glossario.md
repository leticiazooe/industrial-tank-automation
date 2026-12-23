# Glossário de automação aplicado ao projeto

| Termo | Significado no projeto |
| --- | --- |
| **CLP / PLC** | Controlador programável; aqui, futuro runtime virtual CODESYS Control Win. |
| **SoftPLC** | Execução da lógica do CLP em software, sem CPU dedicada física. |
| **I/O** | Entradas e saídas vistas da perspectiva do controlador. |
| **DI** | Entrada digital, como `PB_START_101`. |
| **DO** | Saída digital, como `HL_RUN_101`. |
| **AI** | Entrada analógica, como `LT-101`. |
| **AO** | Saída analógica, como `LCV-101`. |
| **NO** | Normalmente aberto: Start e Reset fornecem 1 ao pressionar. |
| **NC** | Normalmente fechado: Stop fornece 1 solto e 0 pressionado na cena testada. |
| **0–10 V** | Faixa de sinal analógico simulado dos instrumentos do Tank. |
| **4–20 mA** | Padrão analógico comum em campo; **não implementado** neste projeto virtual. |
| **PV** | Variável medida (*Process Variable*), por exemplo nível de tanque. |
| **SP** | Valor desejado (*Setpoint*), por exemplo nível de referência do operador. |
| **MV** | Variável manipulada, como percentual de abertura da válvula. |
| **Scaling / escalonamento** | Conversão do valor de sinal para unidade de engenharia (m, %, m³/s). |
| **Selo / latching** | Auto-retenção do estado RUN após soltar Start. |
| **Scan** | Ciclo de execução do programa do CLP: lê entradas, executa lógica, atualiza saídas, respeitando o runtime. |
| **Histerese** | Diferença entre limiares de atuação e retorno para evitar oscilações. |
| **Intertravamento** | Regra que impede uma ação enquanto condição impeditiva estiver presente. |
| **Permissivo** | Condição necessária para permitir um comando, como Stop NC não acionado. |
| **Alarme** | Sinalização de condição anormal a definir na V2. |
| **PID** | Controlador proporcional–integral–derivativo, reservado à V4. |
| **P&ID** | Diagrama de tubulações e instrumentação, a formalizar futuramente. |
| **Modbus TCP** | Comunicação industrial prevista entre Factory I/O e CODESYS. |
| **OPC UA** | Possível tecnologia futura de integração e supervisão; **não configurada**. |
| **FORCED** | Valor de tag forçado manualmente no Factory I/O, podendo prevalecer sobre operação normal. |
| **Fail-safe** | Filosofia de privilegiar estado menos perigoso sob falha; não equivale automaticamente a segurança certificada. |

## Convenções de tags

- `T-101` — Tanque 101.
- `LT-101` — Instrumento transmissor de nível.
- `FT-101` — Instrumento transmissor de vazão.
- `LCV-101` — Válvula de controle associada ao nível, na alimentação.
- `FCV-101` — Válvula de controle associada à vazão, na descarga.
- `PB_...` — Push button / botão.
- `HL_...` — Sinalização luminosa (convenção local).
- `M_RUN` — Memória interna prevista para habilitação de operação.

Os nomes são convenções de projeto; uma revisão de padronização por normas ISA poderá refinar as malhas na elaboração de P&ID formal.
