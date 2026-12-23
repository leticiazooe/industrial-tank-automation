"""Gera o arquivo de importação do Node-RED apenas com nós do núcleo."""
from pathlib import Path
import json
Z="tankvirtual01"
def node(id,type,name,x,y,wires,**kw):
    return dict(id=id,type=type,z=Z,name=name,x=x,y=y,wires=wires,**kw)

collect = """const p = msg.payload;
if (msg.statusCode !== 200 || !p || typeof p.nivel_pct !== "number" || !p.timestamp_utc) {
    node.status({fill:"red",shape:"ring",text:"telemetria indisponível"});
    flow.set("tank_monitor", null);
    return null;
}
const stamp = Date.parse(p.timestamp_utc);
if (!Number.isFinite(stamp) || Date.now()-stamp>15000) {
    flow.set("tank_monitor",null);
    node.status({fill:"red",shape:"ring",text:"telemetria antiga"});
    return null;
}
const alarmes = ["alarme_baixo","alarme_alto","alto_alto","falha_sensor","bloqueio","emergencia"].filter(key=>p[key]===true);
const resumo = {recebido_utc:new Date().toISOString(), origem:"simulacao-local",
    tanque_id:p.tanque_id, medicao:p, alarmes_ativos:alarmes,
    estado:p.bloqueio?"BLOQUEADO":p.operacao?"OPERACAO":"PARADO"};
const prev=flow.get("tank_monitor");
flow.set("tank_monitor",resumo);
node.status({fill:alarmes.length?"yellow":"green",shape:"dot",text:p.nivel_pct.toFixed(1)+"% | "+resumo.estado});
const evento=(!prev || JSON.stringify(prev.alarmes_ativos)!==JSON.stringify(alarmes)) ?
    {payload:{timestamp_utc:resumo.recebido_utc, antes:prev?prev.alarmes_ativos:[], agora:alarmes}} : null;
return [{payload:resumo},evento];"""
serve = """const snapshot = flow.get("tank_monitor");
const stale = !snapshot || Date.now()-Date.parse(snapshot.recebido_utc)>6000;
msg.statusCode = stale ? 503 : 200;
msg.headers = {"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store"};
msg.payload = stale ? {erro:"Telemetria indisponível ou desatualizada"} : snapshot;
return msg;"""
catch = """flow.set("tank_monitor",null);
node.status({fill:"red",shape:"ring",text:"API indisponível"});
msg.payload={erro:"Falha ao consultar API local",timestamp_utc:new Date().toISOString()};
return msg;"""
flow=[
    dict(id=Z,type="tab",label="Tanque Industrial | Telemetria",disabled=False,info="Bancada virtual. Integração HTTP de leitura; não controla equipamentos."),
    node("poll","inject","Ler a cada 2 s",130,100,[["read"]],props=[{"p":"payload"}],repeat="2",crontab="",once=True,onceDelay=0.5,topic="",payload="",payloadType="date"),
    node("read","http request","API HMI /status",350,100,[["collect"]],method="GET",ret="obj",paytoqs="ignore",url="http://127.0.0.1:8000/api/status",tls="",persist=False,proxy="",insecureHTTPParser=False,authType="",senderr=False,headers=[]),
    node("collect","function","Validar e resumir",580,100,[["telemetry"],["alarmdebug"]],func=collect,outputs=2,noerr=0,initialize="",finalize="",libs=[]),
    node("telemetry","debug","Telemetria atual",820,75,[],active=False,tosidebar=True,console=False,tostatus=False,complete="payload",targetType="msg",statusVal="",statusType="auto"),
    node("alarmdebug","debug","Mudança de alarmes",820,125,[],active=True,tosidebar=True,console=False,tostatus=False,complete="payload",targetType="msg",statusVal="",statusType="auto"),
    node("errorcatch","catch","Erro de comunicação",140,200,[["errorfn"]],scope=["read"],uncaught=False),
    node("errorfn","function","Invalidar cache",360,200,[["errdebug"]],func=catch,outputs=1,noerr=0,initialize="",finalize="",libs=[]),
    node("errdebug","debug","Falhas da fonte",590,200,[],active=True,tosidebar=True,console=False,tostatus=False,complete="payload",targetType="msg",statusVal="",statusType="auto"),
    node("httpin","http in","GET /tanque/monitoramento",150,320,[["serve"]],url="/tanque/monitoramento",method="get",upload=False,swaggerDoc=""),
    node("serve","function","Snapshot ou 503",420,320,[["response"]],func=serve,outputs=1,noerr=0,initialize="",finalize="",libs=[]),
    node("response","http response","Resposta JSON",670,320,[],statusCode="",headers={}),
    node("histin","http in","GET /tanque/historico",150,400,[["histreq"]],url="/tanque/historico",method="get",upload=False,swaggerDoc=""),
    node("histreq","http request","Últimas 180 leituras",420,400,[["histfn"]],method="GET",ret="obj",paytoqs="ignore",url="http://127.0.0.1:8000/api/historico?limit=180",tls="",persist=False,proxy="",insecureHTTPParser=False,authType="",senderr=False,headers=[]),
    node("histfn","function","Histórico ou 503",650,400,[["response"]],func='if (msg.statusCode!==200 || !Array.isArray(msg.payload)) {msg.statusCode=503;msg.payload={erro:"Histórico indisponível"};} msg.headers={"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store"}; return msg;',outputs=1,noerr=0,initialize="",finalize="",libs=[]),
    node("histcatch","catch","Falha no histórico",150,480,[["histfail"]],scope=["histreq"],uncaught=False),
    node("histfail","function","Resposta de falha",420,480,[["response"]],func='msg.statusCode=503; msg.headers={"Content-Type":"application/json; charset=utf-8"}; msg.payload={erro:"Histórico indisponível"}; return msg;',outputs=1,noerr=0,initialize="",finalize="",libs=[])
]
Path(__file__).with_name("flow-tanque.json").write_text(json.dumps(flow,ensure_ascii=False,indent=2)+"\n")
