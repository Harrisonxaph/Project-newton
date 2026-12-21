// Embedded by build.py so each lesson still runs as a standalone file.
const academy = (() => {
 const id = /*LESSON*/;
 const key = 'newton.academy.' + id;
 const get = name => document.getElementById(name);
 const status = get('academyStatus');
 const controls = [[], ['speed','tick'], ['size','condition'], ['drag','solver','tick'],
                   ['change','seed','side','step'], ['train','limit'], ['steps','method','tick']][id];
 let practice=false;
 let snapshot = null;
 let checkpoint = null, passed = false, restoring = false;
 function unavailable(){
  status.textContent='Progress unavailable in this browser';
 }
 function display(){
  status.textContent=passed?(practice?'✓ Complete · Mastered':'✓ Complete'):practice?'Practice passed':checkpoint?'In progress':'';
 }
 function save(event){
  if(restoring || !checkpoint)return;
  for(const name of controls)checkpoint[name]=get(name).value;
  try{
   // A tab being closed must not revive another tab's reset or older settings.
   if(event?.type==='pagehide' && localStorage.getItem(key)!==snapshot)return;
   const next=JSON.stringify(checkpoint);
   if(event?.type==='pagehide' && next===snapshot)return;
   localStorage.setItem(key,next);
   snapshot=next;
   localStorage.setItem('newton.academy.last',id);
   display();
  }catch{unavailable()}
 }
 function complete(correct){
  if(!correct)return;
  passed=true;
  try{
   localStorage.setItem(key+'.done','1');
   display();
  }catch{unavailable()}
 }
 function start(){
  const resetGuide=installGuide(exercise,()=>{
   practice=true;
   display();
   try{localStorage.setItem(key+'.practice','1')}catch{unavailable()}
  });
  const form=get(id===1?'predict':'guess');
  let saved;
  try{
   practice=localStorage.getItem(key+'.practice')==='1';
   passed=localStorage.getItem(key+'.done')==='1';
   display();
   snapshot=localStorage.getItem(key);
   saved=JSON.parse(snapshot);
  }catch{unavailable()}
  form.addEventListener('submit',()=>{
   if(!form.hidden && !get('guess').hidden)return;
   checkpoint=id===1?{}:{pick:get('pick').value,why:get('why').value};
   save();
  });
  document.addEventListener('change',save);
  window.addEventListener('pagehide',save);
  get(id===1?'clear':'reset').addEventListener('click',()=>{
   checkpoint=null;passed=false;practice=false;resetGuide();
   try{
    localStorage.removeItem(key+'.practice');
    localStorage.removeItem(key);
    localStorage.removeItem(key+'.done');
    display();
   }catch{unavailable()}
  });
  if(id===1 && record.choice){
   checkpoint={};
   complete(record.slopes==='Both decrease' && record.tool==='NumPy');
  }
  if(location.hash==='#resume' && saved && typeof saved==='object'){
   restoring=true;
   if(id!==1 && typeof saved.why==='string' && saved.why.trim()){
    get('pick').value=saved.pick;
    get('why').value=saved.why;
    if(get('pick').value)form.requestSubmit();
   }
   if(checkpoint)for(const name of controls){
    const input=get(name);
    if(typeof saved[name]!=='string')continue;
    if(input.options && !Array.from(input.options).some(o=>o.value===saved[name]))continue;
    input.value=saved[name];
    input.dispatchEvent(new Event(input.options?'change':'input'));
   }
   restoring=false;
  }
  save();
 }
 return {start,complete};
})();
