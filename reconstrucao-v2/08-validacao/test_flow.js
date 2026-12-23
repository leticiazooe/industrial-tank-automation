const fs=require('fs'),assert=require('assert'),path=require('path'),vm=require('vm');
const flow=JSON.parse(fs.readFileSync(path.join(__dirname,'../07-node-red/flow-tanque.json'),'utf8'));
const nodes=new Map(flow.map(n=>[n.id,n]));assert.equal(nodes.size,flow.length);
for(let n of flow){for(let id of (n.wires||[]).flat())assert(nodes.has(id));for(let id of n.scope||[])assert(nodes.has(id));if(n.z)assert(nodes.has(n.z));if(n.type==='function')new vm.Script('(function(msg,flow,node){'+n.func+'})')}
let cache={};let fakeFlow={get:k=>cache[k],set:(k,v)=>cache[k]=v};
let node={status:()=>{}};
function exec(id,msg){return new Function('msg','flow','node',nodes.get(id).func)(msg,fakeFlow,node)}
let now=new Date().toISOString();
let result=exec('collect',{statusCode:200,payload:{timestamp_utc:now,nivel_pct:42,tanque_id:'TQ-01',operacao:true}});
assert.equal(result[0].payload.estado,'OPERACAO');assert.equal(exec('serve',{}).statusCode,200);
result=exec('collect',{statusCode:200,payload:{timestamp_utc:now,nivel_pct:96,tanque_id:'TQ-01',alto_alto:true,bloqueio:true}});
assert.equal(result[1].payload.agora.length,2);assert.equal(exec('serve',{}).payload.estado,'BLOQUEADO');
exec('collect',{statusCode:500});assert.equal(exec('serve',{}).statusCode,503);
exec('collect',{statusCode:200,payload:{timestamp_utc:'2000-01-01T00:00:00Z',nivel_pct:50}});assert.equal(exec('serve',{}).statusCode,503);
assert.equal(exec('histfn',{statusCode:200,payload:[]}).statusCode,200);
assert.equal(exec('histfn',{statusCode:500}).statusCode,503);
console.log('PASS: estrutura, conexões, funções, mudança de alarmes, validade temporal e respostas HTTP.');
