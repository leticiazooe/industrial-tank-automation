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

## Critério para entradas futuras

Cada registro deve indicar:
- **data real da execução**, não apenas da atualização documental;
- ambiente/versão quando conhecida;
- alteração feita;
- evidência (arquivo, captura, vídeo, commit);
- resultado observado e pendências.

Não existe, até aqui, histórico de dados instrumentais coletados automaticamente.
