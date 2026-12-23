# Primeira lógica de controle — proposta para implementação

**Status:** projeto conceitual. **Não foi programado nem testado em CODESYS.**

## Objetivo do primeiro programa

Ao pressionar Start, habilitar `M_RUN`. Ao soltar Start, `M_RUN` deve continuar ativo por auto-retenção (*selo*). Pressionar Stop (NC: 1 solto, 0 pressionado) deve **desabilitar RUN imediatamente no próximo ciclo de lógica**. Um novo Start é necessário para religar.

## Expressão lógica didática

```text
M_RUN_next = PB_STOP_101 AND (PB_START_101 OR M_RUN_current)
```

É importante manter **M_RUN** como memória interna; a lâmpada `HL_RUN_101` é apenas uma saída que indica esse estado. O estado `M_RUN` deve iniciar desligado após reinicialização — comportamento a verificar no runtime.

## Exemplo conceitual de Ladder

```text
    PB_STOP_101         PB_START_101
---| |----------------+----| |----------------( M_RUN )
                      |
                      |      M_RUN
                      +----| |----------------
```

Esta representação é didática; **não é um arquivo de programa CODESYS**.

Para reduzir risco de partida não intencional, na aplicação final deve ser revista a prioridade de Stop sobre Start e o comportamento em perda de comunicação. Poderá ser necessária lógica de habilitação adicional para evitar rearmar com Start mantido pressionado.

## Saídas (proposta)

```text
HL_RUN_101  := M_RUN
HL_STOP_101 := NOT M_RUN
```

`HL_RESET_101` fica reservado a comportamento de alarme/reset a especificar nas versões seguintes. Não ligar a luz de Reset diretamente ao comando sem definir sua semântica.

## Controle do tanque na V1 (a definir antes de codificar)

Proposta inicial, **não validada**:
- Quando RUN habilitado, permitir enchimento.
- Interromper a entrada em um limite operacional alto, por exemplo 90% (valor provisório).
- Ao pressionar Stop, comandar as válvulas a 0 V e permanecer parado.
- Definir explicitamente se há ciclo automático de descarga, controle manual de descarga ou operação em batelada. O comportamento final depende dessa escolha.

## Segurança e intertravamentos

`PB_STOP_101` é uma entrada de parada **operacional**. Não representa E-Stop nem substitui relé/CLP de segurança. Sensores HH/LL e intertravamentos serão desenhados na V2, sem afirmar cobertura de segurança funcional na simulação.

## Plano de testes de Ladder

1. Start: RUN liga.
2. Soltar Start: RUN continua.
3. Stop: RUN desliga.
4. Soltar Stop: RUN não religa sozinho.
5. Reinício do controlador: RUN inicia desligado.
6. Perda de comunicação: documentar comportamento real das saídas.
7. Start e Stop simultâneos: definir prioridade de parada e verificar.

**Conceitos:** scan do CLP, contato NO/NC, bobina, memória, selo, permissivo, intertravamento e priorização de parada.
