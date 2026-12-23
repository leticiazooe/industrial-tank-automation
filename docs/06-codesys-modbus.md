# SoftPLC e Modbus TCP — especificação para a próxima etapa

**Status real:** CODESYS Control Win SL foi **escolhido**, mas sua instalação, ativação e conexão **não foram confirmadas** no histórico do projeto. **Não há programa Ladder, exportação CODESYS ou mapa de registradores validado.**

## Papéis

- **Factory I/O:** representa a planta e seus pontos de I/O.
- **CODESYS Development System:** ambiente de criação do programa IEC 61131-3.
- **CODESYS Control Win:** runtime do SoftPLC que executará o programa.
- **Modbus TCP:** protocolo previsto para troca de pontos entre a planta e o controlador.

No exemplo oficial para CODESYS SP16+, o Factory I/O utiliza o **driver Modbus TCP/IP Client** e o CODESYS atua com um dispositivo **Modbus TCP Slave/Server**. A nomenclatura Slave é usada na interface do tutorial, embora terminologia moderna também utilize *Server*.

## Pré-requisitos a confirmar

1. Edição do Factory I/O compatível com o driver Modbus TCP/IP Client (**Modbus & OPC** ou **Ultimate**, segundo a documentação).
2. CODESYS Development System instalado.
3. Runtime Control Win disponível/iniciado; condições de demonstração/licenciamento verificadas.
4. Firewall e binding de rede compatíveis.
5. Arquivo da cena salvo como cópia em `My Scenes`.
6. Todas as tags que serão controladas pelo CLP liberadas de `FORCED` e sem falhas injetadas.

## Plano de conexão (não executado)

1. Criar projeto CODESYS com Control Win e POU principal em **LD/Ladder**.
2. Definir variáveis globais com nomes consistentes com a lista de I/O.
3. Adicionar dispositivo de Ethernet e servidor Modbus TCP ao projeto, conforme a versão instalada.
4. Configurar tamanho das áreas de coils, discrete inputs, input/holding registers.
5. Mapear as variáveis e compilar.
6. Executar runtime, login/download e iniciar aplicação.
7. No Factory I/O selecionar **Modbus TCP/IP Client**, configurar IP/porta e quantidades de pontos.
8. Mapear entradas/saídas com **offsets reais conferidos dos dois lados**.
9. Conectar, verificar estado e testar um ponto digital de cada vez.
10. Testar o Start/Stop com selo, e só depois analógicos de válvula/nível.

## Rede e protocolo

- `127.0.0.1` é endereço de loopback, utilizável **se o Factory I/O e o servidor Modbus rodarem no mesmo computador**.
- Porta TCP **502** é o padrão usual do driver; disponibilidade e privilégios precisam ser verificados.
- O tutorial oficial CODESYS SP16+ indica **Slave ID 0 ou 255** para a configuração correspondente; confirmar compatibilidade com versão real antes de definir.
- **Não predefinir offsets** de coils ou registros sem validar o mapeamento instalado.

### Cuidado com dados analógicos

No driver Modbus Client do Factory I/O, `Scale` pode multiplicar a medição Float antes de enviá-la como valor inteiro por registrador e dividir o comando do atuador no retorno. **Não presumir Float IEEE-754 nativo de 32 bits nos registros sem conferência.** A unidade de engenharia deve ser reconstruída explicitamente no CLP.

Exemplo **ilustrativo, não configurado**:

```text
3,14 V × Scale 100 = 314 (registrador)
valor recebido 314 ÷ 100 = 3,14 V
```

## Primeiro teste de integração proposto

- Confirmar que `PB_START_101` muda na variável do CLP.
- Verificar `PB_STOP_101 = TRUE` solto e `FALSE` pressionado.
- Acender `HL_RUN_101` com estado de memória `M_RUN`.
- Comandar uma válvula analógica inicialmente em 0, depois valor pequeno sob supervisão da cena.
- Registrar print do dispositivo online, tabela de mapeamento e comando observado.

## Referências

- [Tutorial oficial — CODESYS Modbus TCP SP16+](https://docs.factoryio.com/tutorials/codesys/setting-up/codesys-mb-sp16/)
- [Driver Factory I/O Modbus Client](https://docs.factoryio.com/manual/drivers/modbus-client/)
