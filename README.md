# Industrial Tank Automation & Control System

**Projeto de portfólio em Engenharia de Controle e Automação** — simulação de um tanque industrial, instrumentação, controle de nível e vazão, programação de CLP e evolução planejada para supervisão e análise de dados.

> **Estado em 23/12/2026:** experimentação manual do Factory I/O e identificação de tags documentadas. Uma reconstrução independente em Python adiciona HMI, dashboard, API e SQLite com dados sintéticos. **CODESYS nativo, Ladder, Modbus TCP, OPC UA, PID e integração ao Factory I/O continuam sem validação.** Esta documentação diferencia *observado*, *reconstruído* e *planejado*.

## Reconstrução V2 — execução local

Acesse [reconstrucao-v2/README.md](reconstrucao-v2/README.md) para instruções completas. O código está versionado diretamente neste repositório, sem ZIP.

```sh
cd reconstrucao-v2
python 06-hmi/server.py
```

Abra http://127.0.0.1:8000. No Windows, pode executar [Iniciar-HMI.bat](reconstrucao-v2/Iniciar-HMI.bat). Python 3.10+; sem bibliotecas externas para a HMI.

| Componente | Arquivo/pasta | Validação |
| --- | --- | --- |
| Controlador virtual Python | [04-simulacao](reconstrucao-v2/04-simulacao/) | 12 testes unitários aprovados |
| Supervisão HMI, dashboard e API | [06-hmi](reconstrucao-v2/06-hmi/) | API HTTP e persistência testadas; navegador completo pendente |
| Histórico sintético | [05-dados](reconstrucao-v2/05-dados/) | 121 registros sintéticos; SQLite gerado na execução local |
| Node-RED | [07-node-red/flow-tanque.json](reconstrucao-v2/07-node-red/flow-tanque.json) | JSON, conexões e funções validados; deploy pendente |
| Structured Text (referência) | [02-codesys](reconstrucao-v2/02-codesys/) | Textos de referência, não compilados |
| Evidências e testes | [08-validacao](reconstrucao-v2/08-validacao/) | 21 testes Python/DOM e validações JavaScript aprovados |

A reconstrução preserva os caminhos e documentos dos experimentos de outubro. Ela usa o identificador TQ-01, nível percentual, comandos booleanos, bomba virtual e HTTP local; **não substitui a nomenclatura T-101, sinais analógicos 0–10 V ou a arquitetura Modbus TCP do roteiro original**. A proposta OPC UA dentro da reconstrução é alternativa futura, não comunicação já estabelecida. Não utilizar com equipamentos físicos.

## Fase original: Factory I/O e CODESYS

## Objetivo

Desenvolver progressivamente um pequeno sistema de automação industrial, mesmo sem equipamentos físicos, documentando problema, requisitos, instrumentação, lista de I/O, lógica de controle, testes, falhas simuladas e resultados. O foco é aprender e demonstrar engenharia de controle, não apenas criar uma visualização 3D.

## Processo e arquitetura

```mermaid
flowchart TD
    ENTRADA["Alimentação de líquido"] --> LCV["LCV-101 · Válvula de entrada"]
    LCV --> T["T-101 · Tanque"]
    T --- LT["LT-101 · Medição de nível"]
    T --> FCV["FCV-101 · Válvula de descarga"]
    FCV --> FT["FT-101 · Medição de vazão"]
    FT --> SAIDA["Descarga"]
```

```mermaid
flowchart LR
    A["Factory I/O · planta simulada"] <-->|"Modbus TCP · previsto"| B["CODESYS Control Win · SoftPLC"]
    B --> C["Ladder · Start/Stop, permissivos, controle"]
    B -. "etapa futura" .-> D["Supervisão / coleta de dados"]
    D -. "etapa futura" .-> E["Banco de dados"]
    E -. "etapa futura" .-> F["Grafana / Power BI"]
```

**Ferramenta já utilizada:** Factory I/O, cena *Level Control*. **Controlador escolhido, porém não conectado:** CODESYS Control Win SL. **Protocolo previsto:** Modbus TCP, sujeito à compatibilidade da edição instalada do Factory I/O.

## Lista inicial de I/O

Os nomes de projeto já foram aplicados às tags visíveis no Factory I/O durante a fase manual. **AI/AO/DI/DO são identificações funcionais — ainda não são endereços físicos ou mapeamentos Modbus.**

| Referência | Tag | Função | Tipo | Direção vista pelo CLP |
| --- | --- | --- | --- | --- |
| AI-01 | `LT-101` | Nível do tanque | Float, 0–10 V | Entrada analógica |
| AI-02 | `FT-101` | Vazão de descarga | Float, 0–10 V | Entrada analógica |
| AI-03 | `SP_LEVEL_101` | Ajuste de referência do operador | Float, faixa a validar | Entrada analógica |
| AO-01 | `LCV-101` | Válvula de enchimento | Float, 0–10 V | Saída analógica |
| AO-02 | `FCV-101` | Válvula de descarga | Float, 0–10 V | Saída analógica |
| DI-01 | `PB_START_101` | Solicitação de partida (NO) | Bool | Entrada digital |
| DI-02 | `PB_STOP_101` | Permissivo de parada normal (NC) | Bool | Entrada digital |
| DI-03 | `PB_RESET_101` | Solicitação de reset (NO) | Bool | Entrada digital |
| DO-01 | `HL_RUN_101` | Sinalização de operação | Bool | Saída digital |
| DO-02 | `HL_STOP_101` | Sinalização de parada | Bool | Saída digital |
| DO-03 | `HL_RESET_101` | Sinalização de reset | Bool | Saída digital |

Veja a [lista CSV](data/io-list.csv) e a [especificação de instrumentação](docs/02-instrumentacao.md).

## O que foi efetivamente observado

- Cena **Level Control** aberta, com tanque, válvula de enchimento, descarga, medidor de nível, medidor de vazão e painel de operação.
- Testes manuais de posição das válvulas com tags `FORCED`, observando enchimento/esvaziamento e mudanças na leitura de nível/vazão.
- Leitura de nível vista em **9,8** na escala 0–10 (aproximadamente **98% da faixa**); é uma leitura instantânea, não um resultado de calibração.
- Botões **Start** e **Reset** apresentam comportamento momentâneo NO; **Stop** apresenta comportamento NC, conforme teste visual.
- A presença de `FORCED` e indicadores de injeção de falha mostrou a necessidade de liberar esses estados antes de integrar o CLP.

Os resultados estão detalhados em [testes manuais](docs/04-testes-manuais.md). **Não existem ainda medições de desempenho ou código de CLP validado nessa fase.** Os ensaios automatizados da reconstrução Python são independentes das observações em Factory I/O.

## Evolução planejada da integração Factory I/O–CODESYS

| Etapa | Escopo | Estado |
| --- | --- | --- |
| V1 | Enchimento/esvaziamento por CLP virtual; Start/Stop com selo | **Em construção — apenas testes manuais feitos** |
| V2 | Limites, sensores discretos, alarmes e intertravamentos | Planejada |
| V3 | HMI/supervisão | Planejada |
| V4 | Controle PID de nível | Planejada |
| V5 | Coleta e histórico em banco de dados | Planejada |
| V6 | Dashboard industrial | Planejada |
| V7 | Análise de dados e anomalias | Planejada |

[Roadmap completo](docs/07-roadmap.md)

## Como reproduzir a etapa atual

1. Abrir **Factory I/O** e a cena padrão **Level Control**.
2. Salvar uma cópia própria antes de modificar a cena.
3. Exibir tags de sensores e atuadores e identificar os 11 pontos da tabela.
4. Executar ensaios manuais **sem CLP conectado**: comandar uma válvula por vez e observar as leituras, liberando os sensores de `FORCED`.
5. Antes da integração futura, liberar `FORCED` e injeções de falhas que estejam ativos.

A cena modificada (`.factoryio`) e o projeto nativo CODESYS **ainda não foram anexados a este repositório**. Consulte o [guia de reprodução e pendências](docs/08-reproducao.md).

## Documentação

- [Escopo e requisitos](docs/00-escopo-requisitos.md)
- [Arquitetura e decisões](docs/01-arquitetura.md)
- [Instrumentação e nomenclatura](docs/02-instrumentacao.md)
- [Lista de I/O e convenções](docs/03-io-tags.md)
- [Testes manuais e evidências](docs/04-testes-manuais.md)
- [Lógica de controle proposta](docs/05-controle-ladder.md)
- [SoftPLC e comunicação — preparação](docs/06-codesys-modbus.md)
- [Roadmap](docs/07-roadmap.md)
- [Como reproduzir e continuar](docs/08-reproducao.md)
- [Registro cronológico de desenvolvimento](docs/09-diario.md)
- [Glossário](docs/10-glossario.md)
- [Registro de mudanças](CHANGELOG.md)

## Referências oficiais

- [Factory I/O — Tank](https://docs.factoryio.com/manual/parts/stations/)
- [Factory I/O — Driver Modbus TCP/IP Client](https://docs.factoryio.com/manual/drivers/modbus-client/)
- [Factory I/O — Integração com CODESYS SP16+](https://docs.factoryio.com/tutorials/codesys/setting-up/codesys-mb-sp16/)

## Autoria e observações

**Letícia Silva** · Projeto de aprendizado e portfólio em Engenharia de Controle e Automação.

Documentação inicial consolidada em **22/12/2026** a partir de experimentos registrados em **02/10/2026**. Reconstruções V1 e V2 desenvolvidas em **23/12/2026**, sem recuperação dos bytes dos originais apagados. O repositório não contém uma implantação industrial real, lógica de segurança certificada nem resultados de produção. A licença de uso/reutilização do conteúdo **ainda não foi definida**.
