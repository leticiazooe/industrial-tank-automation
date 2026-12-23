'use strict';
const $=id=>document.getElementById(id);
const num=(x,d=1)=>Number(x).toLocaleString('pt-BR',{minimumFractionDigits:d,maximumFractionDigits:d});
const when=s=>new Date(s).toLocaleTimeString('pt-BR');
const alarms={alarme_baixo:'Nível baixo ≤ 10%',alarme_alto:'Nível alto ≥ 85%',alto_alto:'Crítico HH ≥ 95%',falha_sensor:'Falha de sinal',emergencia:'Emergência',bloqueio:'Bloqueio'};
let current=null, readings=[],events=[],page='hmi',online=false,busy=false;
function notice(msg){$('notice').textContent=msg;$('notice').hidden=!msg}
async function get(path){const r=await fetch(path,{cache:'no-store'});if(!r.ok)throw Error('Resposta inválida');return await r.json()}
function enable(){document.querySelectorAll('[data-action],[data-mode],[data-manual],#sp-form button,#level-form button,#emergency,#sensor').forEach(b=>b.disabled=!online||busy);document.querySelectorAll('[data-manual]').forEach(b=>b.disabled=!online||busy||current?.modo!=='MANUAL'||(!current?.operacao&&b.dataset.manual!=='fechar'))}
function render(s){
 if(!current)$('setpoint').value=s.setpoint_solicitado;
 current=s;
 $('metric-level').textContent=num(s.nivel_pct)+'%';$('metric-setpoint').textContent=num(s.setpoint_efetivo,0)+'%';$('metric-flow').textContent=(s.vazao_liquida_pct_capacidade_s>0?'+':'')+num(s.vazao_liquida_pct_capacidade_s);
 const active=Object.keys(alarms).filter(k=>s[k]);$('metric-alarms').textContent=active.length;$('alarm-summary').textContent=active.length?'Requer atenção':'Nenhuma condição ativa';$('level-foot').textContent=s.sinal_valido?'Sinal virtual válido':'Sinal inválido';
 $('tank-level').textContent=num(s.nivel_pct)+'%';$('liquid').style.height=s.nivel_pct+'%';$('setpoint-line').style.bottom=s.setpoint_efetivo+'%';
 const setAct=(id,on)=>$(id).closest('.pipe').classList.toggle('active',on);setAct('v-in',s.entrada);setAct('v-out',s.saida);
 $('inlet-label').textContent='ENTRADA · '+(s.entrada?'Aberta':'Fechada');$('outlet-label').textContent='SAÍDA · '+(s.saida?'Aberta':'Fechada');
 $('pump').classList.toggle('active',s.bomba);$('pump-state').textContent=s.bomba?'Ligada':'Desligada';
 $('plant-state').textContent=s.bloqueio?'Bloqueado':s.operacao?'Em operação':'Parado';$('plant-state').className='state '+(s.bloqueio?'fault':s.operacao?'on':'');
 $('mode-label').textContent=s.modo;$('auto').classList.toggle('selected',s.modo==='AUTO');$('manual').classList.toggle('selected',s.modo==='MANUAL');
 $('auto').setAttribute('aria-pressed',s.modo==='AUTO');$('manual').setAttribute('aria-pressed',s.modo==='MANUAL');
 $('emergency').textContent=s.emergencia?'Liberar emergência':'Ativar emergência';$('sensor').textContent=s.sinal_valido?'Simular falha do sinal':'Restaurar sinal';
 $('clock').textContent=when(s.timestamp_utc);
 $('alarm-list').replaceChildren(...Object.entries(alarms).map(([key,label])=>{let el=document.createElement('div');el.className='alarm-item'+(s[key]?' active':'');let text=document.createElement('span');text.textContent=label;let badge=document.createElement('b');badge.textContent=s[key]?'ATIVO':'NORMAL';el.append(text,badge);return el}));
 enable();
}
function cells(row,values){for(let v of values){let td=document.createElement('td');td.textContent=v;row.append(td)}return row}
function renderHistory(){
 $('count').textContent=readings.length;
 const vals=readings.map(r=>r.nivel_pct);
 $('avg').textContent=vals.length?num(vals.reduce((a,b)=>a+b,0)/vals.length)+'%':'—';
 $('minmax').textContent=vals.length?num(Math.min(...vals))+' / '+num(Math.max(...vals))+'%':'—';
 $('history').replaceChildren(...readings.slice(-10).reverse().map(r=>cells(document.createElement('tr'),[when(r.timestamp_utc),num(r.nivel_pct),num(r.setpoint_efetivo),num(r.vazao_liquida_pct_capacidade_s),r.modo,r.bloqueio?'Bloqueado':r.operacao?'Operação':'Parado'])));
 draw();
}
function draw(){
 const canvas=$('chart');if(!canvas.clientWidth)return;
 const w=canvas.clientWidth,h=280,dpr=window.devicePixelRatio||1;canvas.width=w*dpr;canvas.height=h*dpr;
 const ctx=canvas.getContext('2d');ctx.scale(dpr,dpr);let left=42,right=w-14,top=12,bottom=h-32;
 ctx.font='11px system-ui';ctx.fillStyle='#657780';ctx.textAlign='right';
 for(let k=0;k<=100;k+=25){const y=bottom-(bottom-top)*k/100;ctx.strokeStyle='#dce6e9';ctx.beginPath();ctx.moveTo(left,y);ctx.lineTo(right,y);ctx.stroke();ctx.fillText(k+'%',left-7,y+4)}
 if(!readings.length)return;
 const f=r=>bottom-(bottom-top)*r/100;
 const x=i=>left+(right-left)*i/Math.max(1,readings.length-1);
 for(let [field,color,dashed] of [['setpoint_efetivo','#9b7a49',true],['nivel_pct','#197b73',false]]){ctx.strokeStyle=color;ctx.lineWidth=dashed?1.5:2.5;ctx.setLineDash(dashed?[6,5]:[]);ctx.beginPath();readings.forEach((r,i)=>{i?ctx.lineTo(x(i),f(r[field])):ctx.moveTo(x(i),f(r[field]))});ctx.stroke();ctx.setLineDash([])}
 ctx.fillStyle='#657780';ctx.textAlign='left';ctx.fillText(when(readings[0].timestamp_utc),left,bottom+22);ctx.textAlign='right';ctx.fillText(when(readings.at(-1).timestamp_utc),right,bottom+22);
}
function renderEvents(){const filter=$('eventfilter').value;const rows=events.filter(r=>filter==='all'||r.tipo===filter);$('event-rows').replaceChildren(...rows.map(r=>cells(document.createElement('tr'),[new Date(r.timestamp_utc).toLocaleString('pt-BR'),r.tipo,r.mensagem])));if(!rows.length)$('event-rows').append(cells(document.createElement('tr'),['—','—','Nenhum evento neste filtro']))}
async function refreshPage(){if(page==='dashboard'){readings=await get('/api/historico?limit='+$('range').value);renderHistory()}else if(page==='events'){events=await get('/api/eventos?limit=100');renderEvents()}}
async function poll(){if(busy)return;try{const status=await get('/api/status');if(busy)return;online=true;$('connection').textContent='Conectado';$('connection').classList.remove('offline');render(status);await refreshPage()}catch(e){online=false;$('connection').textContent='Desconectado';$('connection').classList.add('offline');enable()}}
async function command(acao,valor){if(!online||busy)return;busy=true;enable();try{let res=await fetch('/api/comando',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({acao,valor})});let s=await res.json();if(!res.ok)throw Error(s.erro||'Comando rejeitado');notice('');render(s);await refreshPage()}catch(e){notice(e.message)}finally{busy=false;enable()}}
document.querySelectorAll('.nav').forEach(btn=>btn.addEventListener('click',()=>{page=btn.dataset.page;document.querySelectorAll('.page').forEach(p=>p.hidden=p.id!==page);document.querySelectorAll('.nav').forEach(n=>n.classList.toggle('active',n===btn));$('pagetitle').textContent={hmi:'Supervisão do processo',dashboard:'Monitoramento histórico',events:'Eventos e alarmes'}[page];refreshPage().catch(()=>notice('Não foi possível carregar os dados.'))}));
document.querySelectorAll('[data-action]').forEach(b=>b.onclick=()=>command(b.dataset.action));
document.querySelectorAll('[data-mode]').forEach(b=>b.onclick=()=>command('modo',b.dataset.mode));
document.querySelectorAll('[data-manual]').forEach(b=>b.onclick=()=>command('manual',b.dataset.manual));
$('sp-form').onsubmit=e=>{e.preventDefault();command('setpoint',Number($('setpoint').value))};
$('level-form').onsubmit=e=>{e.preventDefault();command('nivel_teste',Number($('testlevel').value))};
$('emergency').onclick=()=>command('emergencia',!current.emergencia);$('sensor').onclick=()=>command('sinal_valido',!current.sinal_valido);
$('range').onchange=()=>{$('export').href='/api/export.csv?limit='+$('range').value;refreshPage().catch(()=>notice('Histórico indisponível'))};
$('eventfilter').onchange=renderEvents;window.addEventListener('resize',draw);
enable();poll();setInterval(poll,1000);
