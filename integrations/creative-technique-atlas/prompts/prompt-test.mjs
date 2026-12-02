import fs from 'node:fs';
import assert from 'node:assert/strict';
import {compile} from '../atlas.mjs';
import {render,renderRecord} from './prompt-core.mjs';
const load=p=>JSON.parse(fs.readFileSync(new URL(p,import.meta.url),'utf8'));
const c=load('../catalog.json'),terms=load('term-prompts.json').prompts,presets=load('presets.json').presets,workflows=load('workflows.json').workflows,vars=load('examples/variables.json');
const ids=new Set(c.terms.map(t=>t.id));
assert.equal(terms.length,ids.size);assert.equal(new Set(terms.map(t=>t.id)).size,ids.size);
assert.ok(terms.every(t=>ids.has(t.id)&&t.template_en));
for(const p of presets){
 const {visual_ids,motion_ids,audio_ids,editing_ids}=p;
 const result=compile(c,{scene_id:p.id,subject:vars.subject,action:vars.action,duration_seconds:6,aspect_ratio:'9:16',visual_ids,motion_ids,audio_ids,editing_ids});
 assert.deepEqual(result.warnings,[]);
 const rendered=renderRecord(p,vars);assert.ok(rendered.image&&rendered.motion&&rendered.audio&&rendered.edit&&rendered.negative);
}
for(const w of workflows){assert.deepEqual([...new Set([...w.template_en.matchAll(/\{\{([a-z_]+)\}\}/g)].map(m=>m[1]))],w.required_variables);assert.ok(renderRecord(w,Object.fromEntries(w.required_variables.map(k=>[k,'example']))).prompt_en)}
assert.throws(()=>render('{{subject}}',{}),/Missing variables/);
assert.equal(render('{{duration_seconds}}',{duration_seconds:0}),'0');
assert.equal(render('{{subject}}',{subject:'$& literal'}),'$& literal');
console.log('Prompt coverage:',terms.length,'terms;',presets.length,'presets;',workflows.length,'workflows');
