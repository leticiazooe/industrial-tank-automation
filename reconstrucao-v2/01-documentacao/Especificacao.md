# Especificação do demonstrador

## Objetivo recuperado

Construir um case de portfólio que conecte CAD, automação industrial, supervisão e análise de dados. A cena Level Control do Factory I/O é a base visual planejada; CODESYS representa o CLP virtual. Node-RED, banco de dados e dashboard são etapas posteriores.

## Arquitetura conceitual

Factory I/O (processo virtual) ⇄ CODESYS (controle virtual)
                                     │
                                     ├─ CODESYS Visualization (supervisão)
                                     └─ OPC UA → coletor/Node-RED → banco → dashboard

A implementação offline fornecida não precisa dessas ferramentas; ela reproduz apenas um comportamento matemático simplificado, sem comunicação externa.

## Componentes previstos

- Reservatório e instrumentos virtuais de nível/vazão.
- Válvula de entrada e válvula de saída, com bomba de enchimento **virtual**.
- Comandos Start, Stop, Reset, Automático/Manual, setpoint e comandos manuais.
- Estados de operação, alarmes de nível alto e alto-alto e emergência simulada.
- Gráficos de nível e vazão, histórico e estados.

## Comportamento reconstruído

- Estado inicial: parado, atuadores desativados, setpoint 60%.
- Start coloca o demonstrador em operação se não existir uma condição de bloqueio.
- Stop tem prioridade e desativa todos os atuadores. Emergência simulada ou alto-alto também desativam todos os atuadores e memorizam bloqueio.
- Reset somente limpa o bloqueio quando a emergência cessar, o nível estiver abaixo de 85% e Start estiver solto. Exige uma nova borda de Start, não reinicia automaticamente.
- Em automático: entrada/bomba enchem quando nível ≤ setpoint − 2%; saída drena quando nível ≥ setpoint + 2%; entre os limites todos fecham.
- Em manual: entrada e saída são escolhidas pelo operador, sem abrir as duas simultaneamente. Entrada é limitada a nível abaixo de 85%; saída é desativada a nível ≤ 10%.
- O setpoint aceito é de 15 a 80%. Perda de qualidade do dado ou nível fora de 0–100% bloqueiam os atuadores e memorizam falha.
- Os sensores analógicos do cenário devem ter sua unidade e escala verificadas antes de ligar sinais. O simulador opera diretamente em percentual.
- A máquina virtual limita seu estado entre 0 e 100%. Não modela hidráulica, pressão, falhas mecânicas ou segurança funcional.

## HMI (wireframe conceitual)

- Cabeçalho: Tanque 01 | status da operação | Automático/Manual.
- Centro: tanque vertical indicando percentual, tubulação e estado das válvulas/bomba.
- Controles: Start, Stop, Reset; seletor de modo; setpoint; controles manuais habilitados apenas no modo manual.
- Indicadores: nível (%), vazão (% capacidade/s no simulador), setpoint, alarme alto, alto-alto, emergência simulada, falha de sinal.
- Tendência: nível x tempo (segundos), linha do setpoint, histórico de alarmes.
- Histórico: timestamp, variável, valor, status e modo.

## Escopo e decisões novas

Os limites, histerese, taxas de enchimento/esvaziamento, bloqueios, comportamento manual, lógica em ST e modelo matemático foram definidos na reconstrução. Não representam os parâmetros da versão apagada ou de uma instalação real. O controle é ON/OFF por faixa morta, não PID.
