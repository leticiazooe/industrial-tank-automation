# Integração Node-RED — leitura de telemetria

O fluxo importa apenas nós fundamentais (Inject, HTTP Request, Function, Debug, Catch, HTTP In e HTTP Response). A simulação Python e o banco SQLite são a fonte de verdade. Não há escrita no CLP, comandos enviados pelo Node-RED nem conexão com dispositivos.

## Executar

1. Inicie a HMI Python conforme o README raiz, na porta 8000.
2. Com Node-RED instalado em seu computador, abra o editor local (normalmente http://localhost:1880). Mantenha o editor e os endpoints restritos ao próprio computador no laboratório.
3. Menu → Import → selecione `flow-tanque.json` → importe em uma nova aba → Deploy. Aponte os nós HTTP Request para 127.0.0.1:8000. Se estiver em contêiner, será necessário configurar a rede e ajustar o endereço, pois o loopback será o do contêiner.
4. Observe o status de “Validar e resumir” e o Debug de mudança de alarmes. Habilite o Debug de telemetria se quiser inspecionar cada leitura.
5. Abra http://localhost:1880/tanque/monitoramento (snapshot, HTTP 503 se a coleta falhar ou ficar velha) e http://localhost:1880/tanque/historico (últimas 180 leituras via API).
6. Para testar, inicie/paralise a planta virtual pela HMI; compare os snapshots e simule um alarme. Pare o servidor Python e confira se o endpoint de monitoramento passa a retornar 503.

Se a instalação usa outro caminho base ou porta do Node-RED, ajuste as URLs. O editor pode exigir autenticação conforme a configuração. Não exponha os serviços à rede pública. O fluxo não depende de pacote Dashboard ou de nó OPC UA; o dashboard web está incluído em 06-hmi.

## Próxima etapa: OPC UA e Factory I/O

A comunicação HTTP do laboratório é um substituto funcional, não uma conexão OPC UA. Após recriar a cena e configurar CODESYS no ambiente virtual, substitua a origem de aquisição por um cliente OPC UA compatível com seu runtime/laboratório e adapte o payload ao contrato documentado. Verifique NodeIds, escala, qualidade e timestamp antes de aceitar os dados. Nenhum endpoint ou credencial industrial foi inventado.

## Referências oficiais
- Importação de fluxos: https://nodered.org/docs/user-guide/editor/workspace/import-export.html
- Resposta JSON: https://cookbook.nodered.org/http/parse-json-response
- Endpoints HTTP: https://cookbook.nodered.org/http/create-an-http-endpoint

Validação nesta entrega: estrutura JSON, referências entre nós e execução das funções JavaScript em testes isolados. O runtime Node-RED não está instalado neste ambiente; a importação e execução completas ficam pendentes.
