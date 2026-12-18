'use strict';
const byId = id => document.getElementById(id);
const fields = ['ciclo','tema','formato','papel','idioma'];
const norm = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const aliases = {
  'Infraestrutura local':'on-premises on-premise onpremises on premise self-hosted autohospedado GPU',
  'Harness e código':'coding software agêntico programação harness',
  'Prompt e contexto':'prompt engineering engenharia de prompt context engineering',
  'RAG':'retrieval augmented generation geração aumentada por recuperação',
  'Busca vetorial':'banco vetorial bancos de dados vetoriais vector database rag retrieval',
  'LLMOps':'observabilidade monitoramento tracing',
  'Avaliação':'evaluation evals avaliação benchmark',
  'Modelos e APIs':'LLM API','Arquitetura':'arquitetura agentes agentic'
};
const rows = Array.from(document.querySelectorAll('tbody tr'), tr => ({
  tr, search: norm(tr.textContent+' '+tr.querySelector('a').hostname+' '+(aliases[tr.dataset.tema] || ''))
}));
function filterList(){
  const terms=norm(byId('q').value).trim().split(/\s+/);
  const active=fields.map(k=>[k,byId(k).value]).filter(([,v])=>v);
  let n=0;
  rows.forEach(({tr,search})=>{
    tr.hidden = !(active.every(([k,v])=>tr.dataset[k]===v) && terms.every(w=>search.includes(w)));
    if (!tr.hidden) n++;
  });
  byId('count').textContent=n+' de '+rows.length+' fontes';
  byId('empty').hidden=n!==0;
}
fields.forEach(k=>byId(k).addEventListener('change',filterList));
byId('q').addEventListener('input',filterList);
byId('clear').addEventListener('click',()=>{
  [...fields,'q'].forEach(k=>byId(k).value='');
  filterList();byId('q').focus();
});
filterList();
