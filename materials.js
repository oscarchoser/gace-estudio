import {planImport} from './exchange.js';
import {snapshot,write} from './db.js';
export const publicStores=['cards','questions','concepts','topics','laws','mnemonics','visuals'];
export function safePackage(p,current){
 if(!p||typeof p!=='object'||Object.keys(p).some(k=>!['format','schemaVersion','type','packageId','title',...publicStores].includes(k)))throw Error('Paquete público no permitido');
 const copy=structuredClone(p);
 for(const s of publicStores)if(Array.isArray(copy[s]))copy[s]=copy[s].filter(r=>!current[s]?.some(x=>x.id===r.id&&(x.localEdited||x.status==='archived')));
 return copy;
}
export async function syncMaterials(db){
 const response=await fetch('./materials/catalog.json',{cache:'no-store'});
 if(!response.ok)throw Error('Catálogo no disponible');
 const p=await response.json();
 const current=await snapshot(db),safe=safePackage(p,current),plan=planImport(safe,current);
 if(plan.report.conflicts.length)throw Error('Conflicto de contenidos: '+plan.report.conflicts.join(', '));
 await write(db,plan.changes);
 return plan.report;
}
export function filterVisuals(rows,block='',query=''){
 const q=query.toLocaleLowerCase('es').trim();
 return rows.filter(r=>(!block||r.block===block)&&[r.title,r.law,r.article,r.topic,r.session].join(' ').toLocaleLowerCase('es').includes(q)).sort((a,b)=>[a.block,a.law,a.topic,a.title].join(' ').localeCompare([b.block,b.law,b.topic,b.title].join(' '),'es'));
}
export function visualURL(r){return typeof r.png==='string'&&/^data:image\/png;base64,[A-Za-z0-9+/]+={0,2}$/.test(r.png)?r.png:''}
