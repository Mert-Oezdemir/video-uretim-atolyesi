export function normalize(s){return String(s).toLowerCase().replace(/ı/g,"i").normalize("NFKD").replace(/\p{M}/gu,"").replace(/[^\p{L}\p{N}]+/gu," ").trim()}

export function validateCatalog(c){
 const errors=[], ids=new Set(), categories=new Map(c.categories.map(x=>[x.id,x]));
 if(c.schema_version!=="1.0.0")errors.push("unsupported schema version");
 if(categories.size!==c.categories.length)errors.push("duplicate category");
 for(const g of c.categories){for(const s of g.source_ids)if(!c.sources[s])errors.push("unknown category source "+s)}
 for(const t of c.terms){if(ids.has(t.id))errors.push("duplicate "+t.id);ids.add(t.id);if(!/^[a-z_]+\.[a-z0-9]+(?:-[a-z0-9]+)*$/.test(t.id))errors.push("bad id "+t.id);if(!categories.has(t.category)||!t.id.startsWith(t.category+"."))errors.push("unknown category "+t.id);for(const key of ["name_en","name_tr","description_en","prompt_en","source_scope","reference_asset_status"])if(!t[key])errors.push("missing "+key+" "+t.id);if(!t.reference_source_ids?.length||!t.reference_links?.length)errors.push("missing references "+t.id);for(const s of t.reference_source_ids||[])if(!c.sources[s])errors.push("unknown term source "+s);for(const l of t.reference_links||[])if(!l.url.startsWith("https://"))errors.push("non-HTTPS link "+t.id)}
 return errors;
}

export function search(c,query="",category="",limit=20){
 const q=normalize(query),tokens=q.split(" ").filter(Boolean);
 return c.terms.filter(t=>!category||t.category===category).map(t=>{const names=normalize(t.name_en+" "+t.name_tr),hay=normalize([t.id,t.name_en,t.name_tr,t.description_en,...t.tags].join(" "));const score=!q?1:(names===q?100:0)+(names.includes(q)?30:0)+tokens.reduce((s,x)=>s+(names.includes(x)?5:hay.includes(x)?1:0),0);return{t,score}}).filter(x=>x.score>0).sort((a,b)=>b.score-a.score||a.t.id.localeCompare(b.t.id)).slice(0,Math.max(0,limit)).map(x=>x.t)
}

export function compile(c,scene){
 const byId=new Map(c.terms.map(t=>[t.id,t])),warnings=[];
 const allowed={visual_ids:["art_movement","world_tradition","illustration_style","medium","line_texture","character_design","shading_render","composition","shot_size","camera_angle","lens_focus","lighting","color","vfx"],motion_ids:["animation_method","animation_principle","camera_movement","lens_focus","vfx"],audio_ids:["sound_story","music","audio_record_mix"],editing_ids:["editing","production_delivery"]};
 if(!scene.scene_id||!scene.subject||!scene.action||!Number.isFinite(scene.duration_seconds)||scene.duration_seconds<=0||!["9:16","16:9","1:1","4:3","2.39:1"].includes(scene.aspect_ratio))throw Error("Invalid scene metadata");
 const entries={};
 for(const [field,cats] of Object.entries(allowed)){if(!Array.isArray(scene[field]))throw Error("Missing "+field);if(new Set(scene[field]).size!==scene[field].length)throw Error("Duplicate ID in "+field);entries[field]=scene[field].map(id=>{const t=byId.get(id);if(!t)throw Error("Unknown technique "+id);if(!cats.includes(t.category))throw Error("Wrong field for "+id);return t})}
 for(const field of ["visual_ids","motion_ids"]){const shots=entries[field].filter(t=>t.category==="shot_size");if(shots.length>1)warnings.push("Multiple shot sizes; describe sequence if intentional")}
 if(scene.motion_ids.includes("camera_movement.static-shot")&&entries.motion_ids.some(t=>t.category==="camera_movement"&&t.id!=="camera_movement.static-shot"))warnings.push("Static and moving camera in one shot; segment or clarify");
 const cue=f=>entries[f].map(t=>t.prompt_en).join("; ");
 const common=[scene.subject,scene.action,"Aspect ratio "+scene.aspect_ratio,"Emotion intent: "+(scene.emotion_intent||"unspecified"),scene.continuity||"",...(scene.constraints||[])].filter(Boolean).join(". ");
 const ids=[...new Set(Object.values(entries).flat().flatMap(t=>t.reference_source_ids))];
 return {scene_id:scene.scene_id,duration_seconds:scene.duration_seconds,aspect_ratio:scene.aspect_ratio,visual_prompt_en:common+". "+cue("visual_ids"),motion_prompt_en:scene.action+". "+cue("motion_ids"),audio_plan_en:cue("audio_ids"),editing_plan_en:cue("editing_ids"),technique_ids:Object.fromEntries(Object.entries(entries).map(([k,v])=>[k,v.map(t=>t.id)])),source_resources:ids.map(id=>({id,...c.sources[id]})),warnings,capability_note:"Model-agnostic text cues; actual tool capability, parameters, licensing and output must be independently verified."};
}
