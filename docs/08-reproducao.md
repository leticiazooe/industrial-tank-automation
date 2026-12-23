# Reprodução da fase atual e transferência de continuidade

## Reconstrução independente

Para executar a HMI e o dashboard em Python criados em 23/12/2026, veja [instruções da V2](../reconstrucao-v2/README.md). Esta página continua descrevendo a reprodução da cena Factory I/O e a integração CODESYS original, não a bancada Python.

## O que está pronto

- Cena padrão **Level Control** inspecionada em Factory I/O.
- Comportamento de válvulas e instrumentos testado manualmente.
- Tags existentes renomeadas/identificadas segundo o inventário.
- Sinais Start, Reset e Stop examinados no painel.
- Diagrama de processo e documentação inicial no repositório.

## O que não foi enviado / confirmado

| Item | Situação |
| --- | --- |
| Cena nativa `.factoryio` | Não fornecida como arquivo no chat; **não versionada** |
| Arquivo CODESYS `.project` / `.projectarchive` | Não fornecido; projeto ainda não demonstrado |
| Ladder funcional | Não implementado |
| Mapeamento real de coils/registradores | Não configurado |
| Prints da cena | Compartilhados na conversa; binários ainda não incluídos no repositório |
| Vídeos de operação | Não fornecidos |
| Exportação da configuração do driver | Não fornecida |

## Reproduzindo manualmente

1. Abrir Factory I/O e selecionar **Level Control**.
2. Criar uma cópia em `My Scenes` antes de editar.
3. Ativar tags de sensores/atuadores.
4. Verificar a presença dos equipamentos `Fill valve`, `Discharge valve`, `Level meter` e `Flow meter`.
5. Conferir o painel existente: `Start`, `Stop`, `Reset`, suas luzes e `Setpoint`.
6. Se desejado, aplicar as convenções da [lista de I/O](03-io-tags.md) às tags da cópia.
7. Em Run, utilizar forcing **somente** para ensaios manuais de atuadores.
8. Liberar `FORCED` nos medidores para observar o processo.
9. Testar os botões físicos, não os círculos de forcing das tags.
10. Liberar `FORCED` e remover falhas injetadas antes de conectar controlador.

## Retomada de trabalho

**Próximo passo exato:** confirmar disponibilidade do driver **Modbus TCP/IP Client** na edição de Factory I/O instalada e abrir o CODESYS Development System. Em seguida registrar a tela inicial do CODESYS e selecionar o runtime Control Win.

Não há necessidade de Node-RED, banco de dados nem Power BI nesta fase.

## Repositório e versionamento

- Branch inicial: `main`.
- Atualizar documentos somente após a etapa correspondente.
- Branches `feature/` podem ser utilizadas para mudanças de implementação; a necessidade de `develop` será avaliada se houver fluxo paralelo.
- Não adicionar arquivos temporários ou credenciais locais.
- Não declarar desempenho, resultados, testes automatizados ou releases antes de verificar.

## Quando os arquivos nativos estiverem disponíveis

Inserir:
- `factory-io/scenes/` — cena exportada;
- `plc/codesys/` — projeto/arquivo exportado;
- `media/screenshots/` — capturas dos testes com nomes e datas;
- `media/videos/` — demonstrações curtas (caso tamanho/licença permitam).

Antes de distribuir arquivos de cena, projetos ou vídeos, verificar os direitos aplicáveis a conteúdos e componentes de terceiros.
