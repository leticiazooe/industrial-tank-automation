# Instrumentação, processo e identificação

## Inventário físico / funcional

| TAG adotada | Componente da cena | Função | Dados técnicos da simulação |
| --- | --- | --- | --- |
| T-101 | Tank | Reservatório principal | Altura documentada: 3 m; diâmetro: 2 m |
| LT-101 | Level meter | Leitura contínua de nível | Sinal analógico de 0–10 V |
| FT-101 | Flow meter | Leitura de vazão na descarga | 0–10 V; 10 V = 0,3543 m³/s |
| LCV-101 | Fill valve | Regulação da entrada | Posicionamento analógico 0–10 V |
| FCV-101 | Discharge valve | Regulação da descarga | Posicionamento analógico 0–10 V |

Os identificadores acima são **convenções deste projeto**, não uma exigência de nomenclatura universal. `LCV` e `FCV` antecipam possíveis malhas de controle de nível/vazão; sua definição final poderá ser refinada no P&ID.

## Esquema de processo simplificado

```text
   SUPRIMENTO
       |
   [LCV-101]
       |
    ┌────────────┐
    │    T-101   │<------ LT-101 (medição de nível)
    │            │
    └──────┬─────┘
           |
       [FCV-101]
           |
       [FT-101]
           |
       DESCARGA
```

**Nota:** este desenho é um fluxo funcional, não um P&ID conforme simbologia ISA formal. Uma prancha P&ID normatizada poderá ser feita posteriormente.

## Escalonamento do LT-101

Tomando 0–10 V para a faixa de 0–3 m, a conversão linear *proposta* é:

```text
nivel_percentual = (sinal_V / 10) * 100
nivel_m          = (sinal_V / 10) * 3
```

Exemplo ilustrado por leitura em tela: **9,8 → aproximadamente 98% → 2,94 m**. É um cálculo sobre a faixa configurada, não uma medição calibrada em campo.

## Escalonamento do FT-101

Dados documentados da peça:

```text
vazao_m3_s = (sinal_V / 10) * 0.3543
```

A relação acima deve ser validada no driver e na implementação do CLP, especialmente quando houver conversão entre registradores Modbus inteiros e valores `REAL`.

## Analógico x digital

- **AI:** sensor contínuo que chega ao CLP (LT, FT, referência analógica de operador).
- **AO:** valor contínuo enviado pelo CLP ao atuador (LCV, FCV).
- **DI:** comando binário recebido (Start, Stop, Reset).
- **DO:** valor binário enviado às luzes (Run, Stop, Reset).

0–10 V é a escala virtual documentada para o Tank. **Não afirmar que este projeto possui transmissores 4–20 mA físicos.** Em instrumentação real, 4–20 mA é uma alternativa comum e estudada como comparação conceitual, não como hardware deste laboratório.

## Evoluções de instrumentação (não instaladas)

- Chaves discretas de nível alto/baixo (LSH, LSHH, LSL, LSLL) a planejar após verificar componentes e posicionamento disponíveis.
- Alarme e intertravamento com valores HH/LL.
- Diagnósticos de incoerência entre posição de válvula, nível e vazão.

**Fonte:** [Factory I/O — Tank (manual oficial)](https://docs.factoryio.com/manual/parts/stations/).
