# Sistema de Controle e Monitoramento de Tanque Industrial — v2

**Letícia Silva · Reconstrução ampliada em 23/12/2026**

Projeto de portfólio de Engenharia de Controle e Automação, concebido em 01/10/2026. Ambiente educacional fictício, sem conexão com equipamento real.

Esta versão mantém os arquivos da reconstrução anterior e acrescenta supervisão HMI, dashboard, registro histórico em SQLite, API local, fluxo Node-RED e validação.

## Comece aqui

Requer Python 3.10+ (somente biblioteca padrão) e um navegador. Extraia o ZIP antes de executar. No Windows, abra `Iniciar-HMI.bat` ou use o PowerShell na pasta extraída:

```powershell
python 06-hmi/server.py
```

Abra **http://127.0.0.1:8000** no navegador. Mantenha o terminal em execução. Para parar o servidor, use Ctrl+C. O arquivo `06-hmi/dados/tanque.sqlite` é criado automaticamente na primeira execução; o histórico permanece após fechar a aplicação.

## O que está funcionando

- **Supervisão HMI:** níveis, fluxo, sinótico animado, bomba, válvulas, start/stop/reset, automático/manual e setpoint.
- **Simulação de falhas:** emergência virtual, falha de sinal e nível forçado para testes. Bloqueio de nível crítico; reset condicionado e partida manual.
- **Monitoramento:** tendência de nível e setpoint, média/mínimo/máximo no intervalo selecionado, últimas leituras e exportação CSV.
- **Registro de eventos:** alarmes, normalizações, comandos e sessões de simulação. A planta começa parada a cada reinício; os eventos e amostras ficam no SQLite.
- **API HTTP local:** leitura de dados e ações sobre o modelo Python, não sobre máquinas ou CLP físico.
- **Node-RED:** fluxo JSON de leitura da API, validação de atualidade, alertas no Debug e endpoints de snapshot/histórico. Requer Node-RED instalado para execução. O runtime não foi executado nesta entrega.
- **CODESYS/Factory I/O:** mantidos os textos ST e mapa de sinais da reconstrução v1. Ainda não há arquivo nativo de projeto/cena nem comunicação OPC UA ativa.

## Pastas

| Pasta | Conteúdo |
| --- | --- |
| 01-documentacao | Especificação original reconstruída, instruções e resultados |
| 02-codesys | Variáveis e lógica IEC 61131-3 ST de referência |
| 03-integracao | Mapa de sinais e roteiro OPC UA |
| 04-simulacao | Simulador offline e testes unitários |
| 05-dados | Amostra de telemetria sintética |
| 06-hmi | Servidor, interface responsiva e API |
| 07-node-red | Fluxo importável e guia |
| 08-validacao | Testes de API, persistência, integridade e funções do fluxo |

## Teste rápido

1. Clique em Iniciar. No modo automático o tanque sobe de 30% em direção ao setpoint padrão (60%).
2. Informe 40% como setpoint e clique em Aplicar. Observe a drenagem eventual.
3. Acesse Monitoramento para ver a tendência e exportar CSV.
4. Em Supervisão, abra Injeção de falhas simuladas e force o nível 96%. Observe o bloqueio e o alarme. Retorne o nível de teste a 60%, pressione Reset e, se desejar, Iniciar.
5. Acesse Eventos e alarmes. Feche e reabra o servidor; o histórico anterior deve estar disponível.

## Conectar Node-RED

Leia `07-node-red/README.md`. Importe `07-node-red/flow-tanque.json` no editor Node-RED com a API Python ativa na porta 8000. A arquitetura e URLs são descritas no guia.

## Validação e limites

Comandos de teste (a partir da raiz):
```sh
python -m unittest discover -s 04-simulacao -v
python -m unittest discover -s 08-validacao -v
node 08-validacao/test_flow.js
node --check 06-hmi/web/app.js
```

Para o teste JavaScript, Node.js deve estar instalado. Os testes Python não exigem bibliotecas extras. A validação visual em navegador completo e a execução real do Node-RED não foram possíveis no ambiente de criação; confira a HMI no seu computador. Leia `08-validacao/Checklist.md`.

**Aviso:** esta é uma implementação demonstrativa, não um software industrial certificado. Não conecte a equipamentos reais, não exponha as portas à rede pública e não use a lógica como sistema de segurança. Os valores de referência e taxas são fictícios. O dashboard usa amostras do modelo matemático, não medições externas.
