# Roadmap — evolução por versões

Este roadmap é uma **proposta de execução da integração Factory I/O–CODESYS**, não uma lista de entregas concluídas. Em 23/12/2026 foi desenvolvida a [reconstrução V2](../reconstrucao-v2/README.md), bancada independente em Python com HMI, alarmes, SQLite e dashboard. Ela demonstra conceitos das etapas planejadas, mas não comprova integração, Ladder, PID ou dados da cena.

| Marco | Conteúdo planejado | Evidência necessária | Status |
| --- | --- | --- | --- |
| Preparação | Aprender cena, tags, sinais e comandos manuais | Prints, experimentos e lista de I/O | Observado/documentado |
| V1 | CLP virtual, Ladder, selo Start/Stop, controle básico de nível e descarga | Projeto CODESYS, cena, testes, vídeo | Em desenvolvimento |
| V2 | Sensores discretos, permissivos, falhas e alarmes | Matriz de causa e efeito; testes de intertravamento | Planejado |
| V3 | HMI com tendências e comandos monitorados | Telas e roteiro de teste | Planejado |
| V4 | Malha PID com SP, PV, MV e tuning | Curvas de resposta e comparação | Planejado |
| V5 | Comunicação de dados e persistência temporal | Modelo SQL e registros reais | Planejado |
| V6 | Dashboard em Grafana ou Power BI | Painéis e indicadores documentados | Planejado |
| V7 | Análise de anomalias e relatórios | Método, dataset e casos demonstráveis | Planejado |

## Ordem de trabalho de curto prazo

1. Validar edição do Factory I/O e disponibilidade do driver Modbus TCP/IP Client.
2. Confirmar instalação do CODESYS e runtime Control Win.
3. Salvar/exportar a cena `.factoryio` utilizada.
4. Criar projeto CODESYS em Ladder, declarar as 11 tags e mapear sinais sem assumir endereços.
5. Testar primeiro **Start / Stop / memória de RUN**.
6. Testar comando de lâmpadas, depois saída analógica em uma válvula.
7. Definir comportamento do ciclo de enchimento e esvaziamento da V1 (automático, manual ou batelada).
8. Registrar evidências e publicar arquivos nativos.

## Evolução de documentação

- P&ID com símbolos consistentes;
- lista de instrumentos;
- matriz de alarmes / causa e efeito;
- pseudocódigo e rungs Ladder;
- tabela de I/O com offsets reais;
- plano de testes e relatório;
- diagramas, capturas de tela e vídeos;
- resultados medidos — somente após ensaio.

## Critério de passagem entre versões

Cada versão só muda para **Concluída** após existir artefato executável ou verificável, resultado de teste registrado e documentação alinhada ao que foi efetivamente construído.
