# Supervisão HMI e API local

Execute da raiz: python 06-hmi/server.py

Servidor HTTP em 127.0.0.1:8000. O simulador reutiliza o controlador de 04-simulacao, aplicando o comando instantaneamente e atualizando nível/vazão aproximadamente a cada segundo. Nenhum dispositivo real é acessado.

## Arquitetura

```
Browser HMI + dashboard
     | GET telemetria / POST comandos virtuais
     v
Python HTTP local -> controlador -> processo virtual
     |                       |
     +-------- SQLite <------+
     ^
Node-RED (somente GET, intervalo 2 s)
```

SQLite: tabelas amostras(id, timestamp_utc, payload JSON), eventos(id, timestamp_utc, tipo, mensagem). Cada ciclo e comando gera uma amostra. Horário do banco = UTC; a apresentação usa fuso local do navegador. O dashboard exibe os indicadores da janela de amostras selecionada; não são KPIs de produção. A vazão é líquida em percentual de capacidade por segundo, não L/min. As taxas reconstruídas são +1,2 em enchimento e −0,8 em drenagem.

## API

| Método | Caminho | Resultado |
| --- | --- | --- |
| GET | /api/status | Última amostra atual |
| GET | /api/historico?limit=180 | Últimas amostras, ordem cronológica (1–10000) |
| GET | /api/eventos?limit=100 | Eventos recentes, mais novos primeiro (máx. 500) |
| GET | /api/export.csv?limit=180 | CSV UTF-8 |
| POST | /api/comando | Comando JSON para o simulador |

Exemplo: {"acao":"setpoint","valor":65}. Ações: start, stop, reset (sem valor); modo (AUTO/MANUAL); setpoint (15–80), manual (entrada/saida/fechar), emergencia (booleano), sinal_valido (booleano), nivel_teste (0–100). Requisições inválidas recebem HTTP 400.

Não existe autenticação. O servidor está vinculado ao loopback e rejeita origens POST diferentes do próprio endereço local. Não use esta aplicação fora de uma bancada virtual. A persistência não limita automaticamente o tamanho do banco: para sessões longas, projete política de retenção e backup; encerre o servidor antes de copiar o SQLite para backup. Ao reiniciar, inicia uma nova sessão em estado parado, nível 30%, sem reativar atuadores. Os históricos anteriores continuam no banco.
