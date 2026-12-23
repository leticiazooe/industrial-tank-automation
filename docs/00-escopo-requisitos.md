# Escopo, problema e requisitos

## Problema industrial modelado

Um tanque recebe e descarrega líquido por válvulas controláveis. O operador precisa visualizar o processo, comandá-lo e, futuramente, manter o nível em limites desejados, detectar situações anormais e registrar evidências operacionais.

**Natureza do projeto:** simulação educacional e demonstração de engenharia para portfólio. Não representa uma instalação real nem um projeto de segurança certificado.

## Objetivos de aprendizado

1. Reconhecer equipamentos, sensores, atuadores e sinais.
2. Diferenciar sinais discretos (BOOL) e contínuos (analógicos).
3. Programar um CLP virtual com Ladder (IEC 61131-3).
4. Separar comando de operação, lógica de controle e proteção.
5. Implementar alarmes, permissivos e testes de falha.
6. Evoluir para supervisão, PID, históricos e análise de dados.

## Requisitos funcionais

| ID | Requisito | Etapa | Estado |
| --- | --- | --- | --- |
| RF-01 | Visualizar tanque, válvulas, nível e vazão no Factory I/O | V1 | Observado |
| RF-02 | Comandar manualmente as válvulas e observar resposta | Preparação V1 | Testado |
| RF-03 | Ler Start/Stop/Reset e seu comportamento NO/NC | Preparação V1 | Testado visualmente |
| RF-04 | Conectar Factory I/O ao CLP virtual | V1 | Pendente |
| RF-05 | Implementar selo de RUN e parada por Stop | V1 | Pendente |
| RF-06 | Encher até limite operacional e interromper a alimentação | V1 | Pendente; limite a validar |
| RF-07 | Implementar alarmes HH/LL e intertravamentos | V2 | Planejado |
| RF-08 | Criar HMI/supervisão | V3 | Planejado |
| RF-09 | Controlar nível com PID | V4 | Planejado |
| RF-10 | Registrar dados do processo e visualizar tendências | V5–V6 | Planejado |
| RF-11 | Detectar comportamento anômalo | V7 | Planejado |

## Requisitos de engenharia e documentação

- Manter identificação de equipamentos e I/O consistente entre cena, CLP e documentos.
- Registrar valores brutos, escalonamento e unidades de engenharia sem confundi-los.
- Diferenciar situações observadas, simuladas, propostas e validadas.
- Não tratar o botão Stop operacional como parada de emergência certificada.
- Preservar um estado seguro/definido em Stop e na partida do runtime, a validar em ensaios.
- Documentar testes normais e negativos com evidência, resultado esperado e resultado observado.
- Não publicar métricas de precisão ou desempenho sem coleta real.

## Limites desta versão

Não há CLP conectado, Ladder executável, mapeamento Modbus validado, sensores HH/LL independentes, HMI, PID, histórico, banco, Grafana ou Power BI. Não há comprovação de bomba física independente ou de capacidade de instalar componentes personalizados na cena.

## Critério de conclusão proposto para V1

- Projeto CODESYS gerado e exportado;
- comunicação confirmada com estado online e sinais mapeados;
- botões Start/Stop atuando no programa Ladder;
- comando de válvula obedecendo a RUN/STOP;
- nível de enchimento interrompido em limite definido;
- testes repetíveis registrados e vídeo curto demonstrando o fluxo;
- cena `.factoryio` e arquivo de projeto CODESYS versionados.
