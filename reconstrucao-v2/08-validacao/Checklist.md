# Checklist de validação

## Executado nesta entrega
- 12 testes de controle virtual: enchimento, descarga, faixa morta, alarmes, bloqueios, comandos e série sintética.
- 8 testes da API local real em HTTP: arquivos estáticos, comandos, falhas, persistência, exportação, validação e controle de origem.
- JSON e referências entre nós Node-RED; execução isolada das funções de processamento e suas respostas.
- Sintaxe JavaScript do navegador.
- Verificação da compactação do pacote.

## A confirmar no computador da Letícia
- HMI aberta no navegador (desktop e mobile); alternância de páginas, controles, curva e exportação.
- Dados e eventos após reinício da API.
- Importar flow-tanque.json, Deploy, observar Debug e acessar HTTP /tanque/monitoramento e /tanque/historico. Parar a API para confirmar 503.
- CODESYS: compilar o ST em PLC virtual.
- Factory I/O: criar a cena e mapear sinais; confirmar escalas e qualidade.
- OPC UA: configurar ambiente e testar coleta virtual antes de substituir a API simulada.

O ambiente de criação não tinha o binário funcional do Chromium nem runtime Node-RED. Não alegamos teste visual completo, importação/deploy Node-RED ou conexão OPC UA. Todo o material é de demonstração educacional.
