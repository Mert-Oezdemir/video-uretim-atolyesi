import fs from 'node:fs';
import {renderRecord} from './prompt-core.mjs';
const data={term:['term-prompts.json','prompts'],preset:['presets.json','presets'],workflow:['workflows.json','workflows']};
const aliases={terms:'term',presets:'preset',workflows:'workflow'};
const [cmd,type,id,path]=process.argv.slice(2);
try{
 const kind=aliases[type]||type;
 if(!data[kind])throw Error('Use term, preset or workflow');
 const [file,key]=data[kind];
 const records=JSON.parse(fs.readFileSync(new URL(file,import.meta.url),'utf8'))[key];
 const print=x=>console.log(JSON.stringify(x,null,2));
 if(cmd==='list')print(records.map(r=>({id:r.id,title:r.name_tr||r.title_tr||r.id,output:r.output})));
 else{
  const record=records.find(r=>r.id===id);
  if(!record)throw Error('Unknown prompt ID: '+id);
  if(cmd==='get')print(record);
  else if(cmd==='render'){if(!path)throw Error('Provide variables JSON path');print(renderRecord(record,JSON.parse(fs.readFileSync(path,'utf8'))));}
  else throw Error('Commands: list | get | render');
 }
}catch(e){console.error(e.message);process.exitCode=1}
