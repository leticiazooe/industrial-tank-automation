# Registro de testes manuais — Factory I/O

**Data dos experimentos na conversa:** 02/10/2026.  
**Ambiente:** Factory I/O, cena `Level Control`, execução manual sem CLP externo.  
**Evidência:** capturas de tela fornecidas no histórico da conversa, ainda não anexadas como arquivos a este repositório.

> O relato abaixo não substitui uma folha de teste com timestamps, valores coletados e vídeo. Diferencia observação direta em capturas, relato da operação e explicação física.

## T01 — Identificação do processo

**Procedimento:** abrir Level Control e ativar visualização das tags.  
**Observado:** tanque transparente com tubulações, válvulas de entrada/saída, medição de nível/vazão e quadro de operação.  
**Resultado:** identificação de LCV-101, FCV-101, LT-101, FT-101.

## T02 — Enchimento manual

**Procedimento:** manter a descarga fechada e forçar a válvula de enchimento para posição aberta.  
**Observado:** nível aumentou; leitura de LT-101 chegou a **9,8** numa escala exibida de 0 a 10; outro registro mostra o medidor em 10,0.  
**Resultado:** resposta de nível à entrada observada visualmente.  
**Limitação:** não foram registrados tempos de enchimento nem vazões amostradas.

## T03 — Descarga manual

**Procedimento:** fechar a entrada e comandar a abertura da válvula de descarga.  
**Observado (relato):** o nível e a leitura de vazão diminuíram conforme o líquido foi descarregado.  
**Interpretação física:** a redução da altura de líquido pode reduzir a pressão hidrostática disponível na descarga; essa hipótese não foi validada por ensaio quantitativo.  
**Resultado:** tendência qualitativa observada.

## T04 — Identificação dos comandos digitais

**Procedimento:** pressionar e soltar os botões Start, Reset e Stop no painel 3D, observando as tags.  
**Observado:** Start e Reset passam de 0 para 1 ao pressionar e retornam a 0 ao soltar; Stop passa de 1 para 0 ao pressionar e retorna a 1 ao soltar.  
**Resultado:** comportamento NO/NC identificado.

## T05 — Forcing e sinais de falha

**Procedimento:** inspecionar painéis de tags após os testes.  
**Observado:** tags `FORCED`, sensores que foram forçados em alguns instantes, e símbolos de injeção de falha em capturas da sessão.  
**Resultado:** criado item de checklist obrigatório de comissionamento: liberar forcing e remover injeções antes de confiar nas leituras/controle.

## Pendências de ensaio

- Repetir o teste com as quatro tags principais sem `FORCED` indevido.
- Criar tabela temporal de nível e vazão com intervalo definido.
- Registrar tempo de resposta para abertura parcial de válvula.
- Verificar faixa real do potenciômetro `SP_LEVEL_101`.
- Comprovar que comando pelo CODESYS chega à planta.
- Testar Stop durante enchimento e reinício do runtime.

## Critério de evidência

Nenhuma curva de tendência, KPI, vídeo de planta, relatório de CLP ou programa executável foi produzido/validado neste estágio. Eles só serão registrados como resultados após ensaios futuros.
