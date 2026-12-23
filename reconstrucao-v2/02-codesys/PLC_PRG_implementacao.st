(* Implementação ST de referência; exclusivamente para bancada virtual. *)
startBorda := GVL_Tanque.START AND NOT startAnterior;
startAnterior := GVL_Tanque.START;
nivelValido := GVL_Tanque.SINAL_VALIDO AND
               (GVL_Tanque.NIVEL_TANQUE >= 0.0) AND
               (GVL_Tanque.NIVEL_TANQUE <= 100.0);
GVL_Tanque.FALHA_SENSOR := NOT nivelValido;
GVL_Tanque.SETPOINT_EFETIVO := LIMIT(15.0, GVL_Tanque.SETPOINT_NIVEL, 80.0);
GVL_Tanque.ALARME_NIVEL_BAIXO := nivelValido AND (GVL_Tanque.NIVEL_TANQUE <= 10.0);
GVL_Tanque.ALARME_NIVEL_ALTO := nivelValido AND (GVL_Tanque.NIVEL_TANQUE >= 85.0);
GVL_Tanque.HH_NIVEL_CRITICO := nivelValido AND (GVL_Tanque.NIVEL_TANQUE >= 95.0);

IF GVL_Tanque.EMERGENCIA OR GVL_Tanque.HH_NIVEL_CRITICO OR NOT nivelValido THEN
    GVL_Tanque.BLOQUEIO := TRUE;
END_IF;
IF GVL_Tanque.RESET AND NOT GVL_Tanque.START AND NOT GVL_Tanque.EMERGENCIA
    AND nivelValido AND (GVL_Tanque.NIVEL_TANQUE < 85.0) THEN
    GVL_Tanque.BLOQUEIO := FALSE;
    GVL_Tanque.OPERACAO := FALSE;
END_IF;

IF GVL_Tanque.STOP OR GVL_Tanque.BLOQUEIO OR GVL_Tanque.RESET THEN
    GVL_Tanque.OPERACAO := FALSE;
ELSIF startBorda THEN
    GVL_Tanque.OPERACAO := TRUE;
END_IF;

GVL_Tanque.VALVULA_ENTRADA := FALSE;
GVL_Tanque.VALVULA_SAIDA := FALSE;
IF GVL_Tanque.OPERACAO THEN
    IF GVL_Tanque.AUTO THEN
        GVL_Tanque.VALVULA_ENTRADA :=
            (GVL_Tanque.NIVEL_TANQUE <= GVL_Tanque.SETPOINT_EFETIVO - 2.0);
        GVL_Tanque.VALVULA_SAIDA :=
            (GVL_Tanque.NIVEL_TANQUE >= GVL_Tanque.SETPOINT_EFETIVO + 2.0);
    ELSE
        GVL_Tanque.VALVULA_ENTRADA := GVL_Tanque.CMD_ENTRADA_MANUAL
            AND NOT GVL_Tanque.CMD_SAIDA_MANUAL;
        GVL_Tanque.VALVULA_SAIDA := GVL_Tanque.CMD_SAIDA_MANUAL
            AND NOT GVL_Tanque.CMD_ENTRADA_MANUAL;
    END_IF;
    GVL_Tanque.VALVULA_ENTRADA := GVL_Tanque.VALVULA_ENTRADA
        AND (GVL_Tanque.NIVEL_TANQUE < 85.0);
    GVL_Tanque.VALVULA_SAIDA := GVL_Tanque.VALVULA_SAIDA
        AND (GVL_Tanque.NIVEL_TANQUE > 10.0);
END_IF;
GVL_Tanque.BOMBA := GVL_Tanque.VALVULA_ENTRADA;
