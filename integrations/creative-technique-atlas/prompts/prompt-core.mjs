export function render(template,variables){
 if(typeof template!=="string"||!variables||typeof variables!=="object"||Array.isArray(variables))throw Error("Expected template and variable object");
 const missing=new Set();
 const result=template.replace(/\{\{([a-z_]+)\}\}/g,(all,k)=>{if(!Object.prototype.hasOwnProperty.call(variables,k)||variables[k]===null||!["string","number","boolean"].includes(typeof variables[k])){missing.add(k);return all}return String(variables[k])});
 if(missing.size)throw Error("Missing variables: "+[...missing].join(", "));
 return result;
}

export function renderRecord(record,variables){
 if(record.templates)return {id:record.id,...Object.fromEntries(Object.entries(record.templates).map(([k,v])=>[k,render(v,variables)]))};
 return {id:record.id,output:record.output,prompt_en:render(record.template_en,variables)};
}
