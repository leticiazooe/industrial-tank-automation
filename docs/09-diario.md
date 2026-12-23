# Diário de desenvolvimento e evidências

> Datas de **experimento** e de **documentação** são registradas separadamente. Não retroagir datas de publicação dos commits e não atribuir a implementação de código a uma data sem evidência.

## 02/10/2026 — experimentação manual (registrada na conversa)

- Projeto de portfólio definido: simulação de tanque industrial com desenvolvimento progressivo.
- Escolhida a cena **Level Control**, com conjunto de tanque e painel já presentes.
- Identificados os pontos de processo: Fill Valve, Discharge Valve, Level Meter e Flow Meter.
- Ensaio de forcing nas válvulas: enchimento, descarga e leitura de nível/vazão.
- Explicada a distinção entre **AI / AO / DI / DO**, SP / PV / MV.
- Definidos identificadores `T-101`, `LT-101`, `FT-101`, `LCV-101`, `FCV-101`.
- Identificadas tags do painel e aplicadas convenções `PB_...`/`HL_...`.
- Testados os botões: **Start e Reset normalmente abertos; Stop normalmente fechado**.
- Sinalizado que valores `FORCED` e falhas injetadas devem ser removidos para testar controle automático.
- Esboçada a lógica de selo Start/Stop, **ainda não implementada**.
- Escolhido CODESYS Control Win + Modbus TCP como caminho de integração, **não demonstrado instalado/conectado**.

## 22/12/2026 — criação da documentação de portfólio

- Repositório `leticiazooe/industrial-tank-automation` identificado como vazio, público e com branch padrão `main`.
- README e documentação técnica inicial organizados a partir do que a conversa permite confirmar.
- Inventário de I/O exportado em CSV; testes manuais separados de implementações futuras.
- Planejamento V1–V7 registrado, sem declarar uma release funcional.
- Referências oficiais do Factory I/O revisitadas para faixas e integração proposta.

## 23/12/2026 — recuperação e reconstrução independente

- Os arquivos originais apagados não foram localizados. Reconstrução V1: lógica ST de referência, mapa de sinais, simulador Python e 121 registros de exemplo.
- Reconstrução V2: HMI, dashboard, API HTTP local, SQLite, eventos, exportação CSV e fluxo Node-RED de leitura.
- Os 26 arquivos foram preparados para versionamento direto em [reconstrucao-v2/](../reconstrucao-v2/README.md), preservando a fase original.
- Foram reexecutados 21 testes Python e verificações JavaScript com sucesso. [Resultados do desenvolvimento V2](../reconstrucao-v2/08-validacao/Resultado-v2.txt) e [checklist](../reconstrucao-v2/08-validacao/Checklist.md).
- Não houve compilação ST no CODESYS, deploy de Node-RED, conexão OPC UA/Modbus nem validação em navegador completo. A telemetria da reconstrução é sintética.

## Critério para entradas futuras

Cada registro deve indicar:
- **data real da execução**, não apenas da atualização documental;
- ambiente/versão quando conhecida;
- alteração feita;
- evidência (arquivo, captura, vídeo, commit);
- resultado observado e pendências.

Não existe, até aqui, histórico de dados instrumentais coletados automaticamente da cena Factory I/O. O histórico SQLite da reconstrução contém exclusivamente dados do modelo Python.
