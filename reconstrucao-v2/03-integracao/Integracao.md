# Roteiro de integração — laboratório virtual

## Factory I/O e CODESYS

A cena planejada anteriormente era Level Control, a ser duplicada como Projeto_01_Controle_Nivel_Tanque. O arquivo nativo da cena não foi recuperado.

1. Abra a cena Level Control e salve uma cópia em suas cenas.
2. No CODESYS, crie um projeto de CLP virtual e uma lista de variáveis globais chamada GVL_Tanque. Transcreva as declarações e a implementação ST; compile e resolva incompatibilidades de runtime.
3. Configure a comunicação OPC UA do ambiente virtual conforme sua versão e licença. Selecione os símbolos e verifique tipo, direção e escala de cada sinal no mapa CSV.
4. Teste o nível e vazão antes de habilitar a lógica de saída. A faixa analógica de 0–10 V aparecia no planejamento original; use a faixa efetivamente apresentada pela cena, não assuma uma escala.
5. Compare manualmente os comandos de válvulas com o estado real da simulação. A cena pode fornecer comandos analógicos em vez de booleanos; faça o mapeamento adequado antes de habilitar.
6. Comprove desconexão, parada, alarme e reset no laboratório virtual. Não use o demonstrador em equipamentos físicos.

Nenhum endpoint, endereço OPC UA, nome de nó, driver, licença ou endereço de I/O foi recuperado. O guia não pressupõe que a integração esteja instalada ou operacional.

## Expansão de dados

Planejado: leitura de telemetria por OPC UA, Node-RED, persistência e dashboard.

Sugestão de modelo de dados: identificador do tanque, timestamp UTC, nível percentual, vazão e unidade, setpoint, modo, atuação de entrada/saída, operação, qualidade e alarmes. Validar schemas e unidades. Evitar escrever comandos no CLP a partir da plataforma de análise enquanto a integração for apenas uma PoC.

O CSV em 05-dados é sintético, adequado para explorar um painel inicial. O coletor, banco e dashboard conectados não estão implementados neste pacote.
