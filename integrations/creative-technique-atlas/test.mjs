import assert from 'node:assert/strict';
import fs from 'node:fs';
import {validateCatalog,search,compile} from './atlas.mjs';
const load=p=>JSON.parse(fs.readFileSync(new URL(p,import.meta.url),'utf8'));
const c=load('./catalog.json'), scenes=load('./examples/scenes.json');
assert.deepEqual(validateCatalog(c),[]);
assert.ok(search(c,'yakın plan','shot_size',10).some(t=>t.name_en==='Close-up'));
assert.equal(search(c,'Dolly Zoom','camera_movement',1)[0].name_en,'Dolly Zoom');
for(const scene of scenes){const r=compile(c,scene);assert.equal(r.warnings.length,0);assert.ok(r.visual_prompt_en);assert.ok(r.source_resources.length)}
assert.throws(()=>compile(c,{...scenes[0],audio_ids:['shot_size.close-up']}),/Wrong field/);
assert.throws(()=>compile(c,{...scenes[0],visual_ids:['unknown.id']}),/Unknown technique/);
assert.ok(compile(c,{...scenes[0],motion_ids:['camera_movement.static-shot','camera_movement.dolly-in']}).warnings.length);
console.log('Catalog and scene tests passed:',c.terms.length,'terms,',scenes.length,'scenes');
