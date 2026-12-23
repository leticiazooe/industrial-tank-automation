# Arquitetura e limites de implementação

## Escopos distintos

Esta página descreve a arquitetura original Factory I/O–CODESYS (T-101, sinais 0–10 V, Modbus TCP previsto). A [reconstrução V2](../reconstrucao-v2/06-hmi/README.md) é uma bancada Python em HTTP local com TQ-01, comandos booleanos, bomba virtual e dados sintéticos. Não altera o roteiro original ou adiciona uma comunicação industrial validada.

## Física do processo (vista funcional)

```mermaid
flowchart TB
    F["Fonte de líquido simulada"] --> V1["LCV-101 · entrada"]
    V1 --> T["T-101 · tanque"]
    T --- LT["LT-101 · nível"]
    T --> V2["FCV-101 · descarga"]
    V2 --> FT["FT-101 · vazão"]
    FT --> D["Descarga simulada"]
```

O Tank da biblioteca Factory I/O inclui as válvulas de enchimento e descarga e sinais de nível e vazão. Não foi projetada uma bomba independente nesta etapa.

## Arquitetura de controle

```mermaid
flowchart LR
  subgraph Planta["Factory I/O"]
    S["LT, FT, Start, Stop, Reset, Setpoint"]
    A["LCV, FCV, luzes"]
  end
  subgraph CLP["CODESYS Control Win · selecionado, não conectado"]
    LOG["Programa Ladder: M_RUN, permissivos, controle"]
  end
  S -. "mapa Modbus a configurar" .-> LOG
  LOG -. "mapa Modbus a configurar" .-> A
  LOG -. "etapas futuras" .-> SUP["Supervisão / dados / dashboards"]
```

**Situação:** apenas a parte da simulação manual está ativa. As setas pontilhadas descrevem integrações propostas, **não conexões já testadas**.

## Decisões de engenharia

| Decisão | Motivo | Estado |
| --- | --- | --- |
| Cena inicial Level Control | Concentra processo hidráulico e instrumentos no ambiente 3D | Adotada na prática |
| Válvulas em modo analógico | Permite testar abertura parcial e preparar controle contínuo | Adotada na prática |
| I/O com tags industriais | Facilita rastreabilidade entre documentos, CLP e supervisão | Aplicada às tags visíveis |
| Primeiro testar manualmente | Separar dinâmica física de possíveis erros de programação | Executado |
| CODESYS Control Win SL | CLP em software para aprender Ladder sem hardware | Selecionado, não verificado instalado |
| Modbus TCP | Protocolo de ligação entre Factory I/O e CODESYS | Previsto, não configurado |
| Começar por Start/Stop com memória | Introduz scan, lógica booleana e auto-retenção | Proposto |
| Não começar por PID | Preserva aprendizado gradual do processo | Adotado no roteiro |

## Variáveis de processo

- **PV de nível:** medição `LT-101`; escala bruta da cena 0–10 V.
- **MV de enchimento:** comando `LCV-101`; 0–10 V.
- **PV de vazão:** medição `FT-101`; 0–10 V.
- **MV de descarga:** comando `FCV-101`; 0–10 V.
- **SP:** ajuste `SP_LEVEL_101`, a ser testado/calibrado antes do uso no CLP.

Com válvula de descarga fixa, a vazão não é necessariamente constante: conforme o nível varia, o comportamento hidráulico também muda. O efeito foi observado qualitativamente, mas sem curva temporal medida.

## Fontes técnicas

- [Factory I/O — Station: Tank](https://docs.factoryio.com/manual/parts/stations/)
- [Factory I/O — Modbus TCP/IP Client](https://docs.factoryio.com/manual/drivers/modbus-client/)
