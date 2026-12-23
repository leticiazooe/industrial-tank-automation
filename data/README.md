# Dados disponíveis

- [io-list.csv](io-list.csv): inventário funcional inicial de 11 sinais. Não inclui endereçamento real do CLP ou Modbus.
- [observacoes-teste-manual.csv](observacoes-teste-manual.csv): registro mínimo de observações da conversa de 02/10/2026, incluindo resultados qualitativos.

**Não há banco de dados, histórico de processo ou série temporal automatizada da cena Factory I/O.** Não derivar KPIs, curva de PID ou capacidade de processo a partir deste CSV sem novas medições.

A reconstrução independente de 23/12/2026 inclui [telemetria sintética](../reconstrucao-v2/05-dados/telemetria_sintetica.csv) e persistência SQLite quando o servidor Python é executado. Esses dados fictícios não são observações do Factory I/O.
