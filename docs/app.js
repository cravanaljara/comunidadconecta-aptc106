'use strict';
const KEY='comunidadconecta_demo_s8_v1';
const el=id=>document.getElementById(id);
let reports=[];
try{const saved=JSON.parse(localStorage.getItem(KEY)||'[]');reports=Array.isArray(saved)?saved:[]}catch(_){reports=[]}
function store(){localStorage.setItem(KEY,JSON.stringify(reports))}
function notify(message){el('toast').textContent=message}
function show(which){el('list-section').hidden=which!=='list';el('form-section').hidden=which!=='new';el('tab-list').classList.toggle('active',which==='list');el('tab-new').classList.toggle('active',which==='new')}
function reset(){el('report-form').reset();el('report-id').value='';el('form-title').textContent='Nuevo reporte'}
function createText(tag,text,cls){const node=document.createElement(tag);node.textContent=text;if(cls)node.className=cls;return node}
function render(){const root=el('reports');root.replaceChildren();el('count').textContent=String(reports.length);if(!reports.length){root.append(createText('p','Todavía no tienes reportes. Usa “Nuevo reporte” para comenzar.'));return}
for(const item of reports.slice().reverse()){const card=createText('article','','report');card.append(createText('h3',item.title));card.append(createText('span',item.category+' · '+item.status,'pill'));card.append(createText('p',item.address));card.append(createText('p',item.description));const buttons=createText('div','','buttons');const edit=createText('button','Editar');edit.type='button';edit.addEventListener('click',()=>editReport(item.id));const del=createText('button','Eliminar','danger');del.type='button';del.addEventListener('click',()=>deleteReport(item.id));buttons.append(edit,del);card.append(buttons);root.append(card)}}
function editReport(id){const r=reports.find(x=>x.id===id);if(!r)return;el('report-id').value=r.id;el('title').value=r.title;el('category').value=r.category;el('address').value=r.address;el('description').value=r.description;el('status').value=r.status;el('form-title').textContent='Editar reporte';show('new');el('title').focus()}
function deleteReport(id){if(!confirm('¿Eliminar este reporte de prueba?'))return;reports=reports.filter(x=>x.id!==id);store();render();notify('Reporte eliminado')}
el('report-form').addEventListener('submit',e=>{e.preventDefault();const v={title:el('title').value.trim(),category:el('category').value,address:el('address').value.trim(),description:el('description').value.trim(),status:el('status').value};if(!v.title||!v.category||!v.address||!v.description){notify('Completa todos los campos obligatorios');return}const id=el('report-id').value;if(id){const idx=reports.findIndex(x=>x.id===id);if(idx!==-1)reports[idx]={...reports[idx],...v}}else reports.push({id:crypto.randomUUID?crypto.randomUUID():String(Date.now()),...v});store();reset();render();show('list');notify(id?'Reporte actualizado':'Reporte creado correctamente')});
el('tab-list').onclick=()=>{show('list');notify('')};el('tab-new').onclick=()=>{reset();show('new');notify('')};el('cancel').onclick=()=>{reset();show('list')};render();
if('serviceWorker'in navigator){window.addEventListener('load',()=>navigator.serviceWorker.register('./sw.js').catch(()=>{}))}
