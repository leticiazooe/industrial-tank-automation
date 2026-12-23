# Registro de mudanças

As datas de experimentos anteriores são relatadas no [diário de desenvolvimento](docs/09-diario.md); as datas abaixo descrevem **publicação de documentação no GitHub**, não testes de automação.

## Não lançado

### 2026-12-23 — reconstrução V2 (simulação independente)

- Adicionados os 26 arquivos da reconstrução em `reconstrucao-v2/`, sem arquivo ZIP.
- Incluídos controle virtual Python, referência ST, mapa de sinais, HMI, dashboard, SQLite, API HTTP e telemetria sintética.
- Incluído fluxo Node-RED de leitura e documentação de importação.
- Reexecutados 21 testes Python (incluindo verificação de referências DOM) e validações JavaScript do fluxo e da interface; aprovados no ambiente de criação.
- Preservadas a documentação dos testes manuais do Factory I/O e a arquitetura Modbus proposta. A reconstrução não valida conexão OPC UA/Modbus, CODESYS, PID ou execução real do Node-RED e do navegador.
- Adicionadas regras de exclusão de caches Python e bancos SQLite gerados localmente.


### 2026-12-22 — documentação inicial

- Adicionado README com escopo e estado real do projeto.
- Documentados processo físico, arquitetura, equipamentos, nomenclatura e lista de 11 I/Os.
- Registrados os testes manuais de 02/10/2026 e suas limitações.
- Documentada a lógica **conceitual** de Start/Stop com selo.
- Preparado roteiro de integração **proposta** com CODESYS e Modbus TCP.
- Adicionados roadmap, diário, glossário e arquivos CSV de I/O e observações.

**Na etapa inicial não existia release de software, programa Ladder funcional ou comissionamento Modbus comprovado.**
