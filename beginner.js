// The build supplies Python line events and values. Playback never evaluates code.
function teach(example){
 const [title,why,terms,choices,practice]=example.lesson;
 const card=document.createElement('aside');
 card.className='beginner';
 card.innerHTML=`
 <small>START HERE · PYTHON</small>
 <h2></h2><p class="why"></p>
 <div class="terms"><b>Tap a term to unpack it</b></div>
 <div class="replay">
 <small>PYTHON REPLAY · SAVED STEPS</small>
 <pre></pre>
 <div class="buttons"><button type="button">Back</button><button type="button">Step</button><button type="button">Play</button></div>
 <div role="status" aria-live="polite" aria-atomic="true">
 <strong></strong><p></p><code></code>
 </div>

 </div>
 <details class="notes"><summary>Read every line at your own pace</summary></details>
 </aside>`;
 const find=s=>card.querySelector(s);
 find('h2').textContent=title;
 find('.why').textContent=why;
 for(const [term,meaning] of Object.entries(terms)){
  const entry=document.createElement('details');
  const summary=document.createElement('summary');
  summary.textContent=term;
  entry.append(summary,meaning);
  find('.terms').append(entry);
 }
 const form=document.getElementById('predict') || document.getElementById('guess');
 document.querySelector('h1').after(card);
 const context=document.createElement('p');
 context.className='choiceHelp';
 context.textContent=choices+' You can skip this prediction and leave the note blank.';
 form.before(context);
 const help=document.createElement('p');
 help.className='choiceHelp';
 help.textContent=practice;
 document.querySelector('#guide form').before(help);
 const rows=example.lines.map(([code,note])=>{
  const row=document.createElement('span');
  row.textContent=code;
  find('pre').append(row);
  const line=document.createElement('code');
  line.textContent=code;
  const explanation=document.createElement('p');
  explanation.textContent=note;
  find('.notes').append(line,explanation);
  return row;
 });
 const [back,step,play]=card.querySelectorAll('button');
 const last=example.frames.length-1;
 let current=0,timer;
 function stop(){
  clearInterval(timer);
  timer=null;
  play.textContent=current===last?'Replay':'Play';
 }
 function show(i){
  current=i;
  const [line,state]=example.frames[i];
  rows.forEach((row,j)=>row.classList.toggle('active',j===line));
  find('[role=status] strong').textContent='Step '+(i+1)+' of '+(last+1)+' · Line '+(line+1);
  const [code,note]=example.lines[line];
  const loopDone=code.trimStart().startsWith('for ') && example.frames[i+1]?.[0]!==line+1;
  find('[role=status] p').textContent=loopDone?'No more values. Leave the loop and continue after the indented line.':note;
  find('[role=status] code').textContent=state;
  back.disabled=i===0;
  step.disabled=i===last;
  if(i===last)stop();
 }
 back.onclick=()=>{show(current-1);stop()};
 step.onclick=()=>{stop();show(current+1)};
 play.onclick=()=>{
  if(timer){stop();return}
  if(current===last)show(0);
  play.textContent='Pause';
  timer=setInterval(()=>show(current+1),2200);
 };
 form.addEventListener('submit',stop);
 document.addEventListener('visibilitychange',stop);
 document.querySelector('#reset, #clear').addEventListener('click',()=>{show(0);stop()});
 show(0);
}
