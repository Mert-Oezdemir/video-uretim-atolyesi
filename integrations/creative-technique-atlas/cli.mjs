#!/usr/bin/env node
import fs from 'node:fs';
import {validateCatalog,search,compile} from './atlas.mjs';
const catalog=JSON.parse(fs.readFileSync(new URL('./catalog.json',import.meta.url),'utf8'));
const [cmd,...args]=process.argv.slice(2);
const print=x=>console.log(JSON.stringify(x,null,2));
try {
 switch(cmd){
 case 'validate': {const errors=validateCatalog(catalog);print({valid:errors.length===0,errors,terms:catalog.terms.length,categories:catalog.categories.length});if(errors.length)process.exitCode=1;break;}
 case 'categories': print(catalog.categories);break;
 case 'search': {const [query='',category='',limit='20']=args;const n=Number(limit);if(!Number.isInteger(n)||n<1)throw Error('limit must be positive integer');print(search(catalog,query,category,n));break;}
 case 'get': {const t=catalog.terms.find(t=>t.id===args[0]);if(!t)throw Error('unknown ID');print({...t,sources:t.reference_source_ids.map(id=>catalog.sources[id])});break;}
 case 'compile': {if(!args[0])throw Error('scene JSON path required');const x=JSON.parse(fs.readFileSync(args[0],'utf8'));print(Array.isArray(x)?x.map(s=>compile(catalog,s)):compile(catalog,x));break;}
 case 'jsonl': for(const t of catalog.terms)console.log(JSON.stringify(t));break;
 default: console.log('Commands: validate | categories | search "query" [category] [limit] | get ID | compile path.json | jsonl');if(cmd)process.exitCode=1;
 }
} catch(e){console.error(e.message);process.exitCode=1}
