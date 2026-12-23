# Sistema de Controle e Monitoramento de Tanque Industrial

**Reconstrução — 23/12/2026 | Letícia Silva**

Projeto acadêmico e demonstrativo de Engenharia de Controle e Automação, iniciado conceitualmente em 01/10/2026. Integra simulação de processo, CLP virtual, supervisão e análise de dados.

## Proveniência

Não foi possível recuperar os bytes dos arquivos apagados. Este pacote é uma nova implementação baseada no histórico recuperado: Factory I/O (cena Level Control), CODESYS, mapa de sinais, controle automático/manual, alarmes, OPC UA, HMI e expansão para Node-RED e banco de dados. Valores de referência, algoritmos, testes e código deste pacote são novos, não cópias das versões perdidas.

**Somente para simulação educacional. Não use esta lógica para comandar instalações, bombas, reservatórios ou dispositivos reais.** Não é uma aplicação de segurança certificada.

## Conteúdo

- `01-documentacao/`: especificação, arquitetura, requisitos, HMI e plano de validação.
- `02-codesys/`: declaração global e programa de referência em Structured Text (ST).
- `03-integracao/`: mapa de sinais CSV e guia de integração. Os endereços reais dependem da sua cena/runtime.
- `04-simulacao/`: simulador offline em Python 3 (biblioteca padrão) e testes.
- `05-dados/`: amostra de telemetria sintética gerada pelo simulador.

## Comece pela simulação offline

Extraia o ZIP, abra um terminal na pasta raiz e execute:

```sh
python 04-simulacao/simulador.py --seconds 120 --output telemetria.csv
python -m unittest discover -s 04-simulacao -v
```

Esta implementação usa unidades de nível em porcentagem e vazão simulada em % de capacidade/s. Os limites de exemplo são baixo 10%, alto 85%, alto-alto 95% e setpoint 60%, com histerese de 2 pontos percentuais. O controle simulado não está conectado ao CODESYS ou a equipamentos externos.

Para o ambiente visual, recrie a cena no Factory I/O a partir de Level Control e salve sua cópia como Projeto_01_Controle_Nivel_Tanque. Use a referência em ST para reconstruir o projeto no CODESYS; os arquivos .st são textos de referência, **não** arquivos .project nativos, e não foram compilados no ambiente CODESYS.

## Próximos passos

1. Recriar e salvar a cena no Factory I/O.
2. Configurar e compilar o CLP virtual no CODESYS; conferir tags e escalas individualmente.
3. Mapear e testar os sinais da cena e os componentes de HMI.
4. Integrar comunicação OPC UA em laboratório e coletar histórico.
5. Adicionar fluxo Node-RED, banco de dados e dashboard de indicadores; documentar prints reais e resultados do ambiente simulado.
