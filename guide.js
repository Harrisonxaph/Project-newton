// Worked example and a separate, fixed-answer transfer exercise. No code execution.
function installGuide(exercise, onPass) {
 const panel=document.createElement('aside');
 panel.id='guide';
 panel.innerHTML=`
 <small>PYTHON PRACTICE</small>
 <h2>${exercise.prompt}</h2>
 <details><summary>Optional walkthrough · ${exercise.title}</summary>
 <div class="walk" aria-live="polite"></div>
 <div class="pager"><button type="button">Back</button><button type="button">Next step</button></div></details>
 <h3>Try the code</h3>
 <form>
 <pre></pre>
 <details><summary>Optional number check</summary><label>${exercise.task} (${exercise.unit})
 <input id="quantity" type="text" inputmode="text" maxlength="24" autocomplete="off"></label></details>
 <label>Complete the Python line<select id="expression" required><option value="">Choose an expression…</option></select></label>
 <p>Only the code counts. Checked locally without running Python.</p>
 <button>Check Python</button>
 <button type="button" class="hint">Hint</button>
 <p hidden class="clue"></p>
 <output class="outcome"></output>
 </form>`;
 const final=document.getElementById('quiz') || document.getElementById('transfer');
 panel.tabIndex=-1;
 const jump=document.createElement('button');
 jump.type='button';
 jump.id='jumpPractice';
 jump.textContent='Jump to Python practice ↓';
 jump.onclick=()=>{panel.focus();panel.scrollIntoView()};
 const lab=document.querySelector('#lab, main#results');
 const anchor=lab.querySelector('#intro, #heading, #timing, #feedback');
 if(anchor)anchor.after(jump);
 else lab.prepend(jump);
 final.closest('section').before(panel);
 const find=s=>panel.querySelector(s);
 const [back,next]=panel.querySelectorAll('.pager button');
 const field=find('input'), choice=find('select'), result=find('output');
 find('pre').textContent=exercise.code;
 exercise.options.forEach((value,i)=>choice.add(new Option(value,i)));
 let index=0;
 function step(i){
  index=i;
  const [title,formula,note]=exercise.steps[i];
  find('.walk').innerHTML=`<strong>${i+1} / 3 · ${title}</strong><p>${formula}</p>${note}`;
  back.disabled=i===0;next.disabled=i===2;
 }
 back.onclick=()=>step(index-1);
 next.onclick=()=>step(index+1);
 find('.hint').onclick=()=>{
  find('.clue').hidden=false;
  find('.clue').textContent=exercise.hint;
 };
 find('form').oninput=()=>result.textContent='';
 find('form').onsubmit=e=>{
  e.preventDefault();
  const raw=field.value.trim().replace('−','-').replace(',','.');
  const numeric=/^[+-]?(?:\d+\.?\d*|\.\d+)$/.test(raw) && Math.abs(Number(raw)-exercise.answer)<1e-8;
  const code=choice.value!=='' && Number(choice.value)===exercise.right;
  result.textContent=(raw?(numeric?'Calculation correct. ':'Recheck the calculation. '):'')+(code?'Python correct. ':'Recheck the Python expression. ');
  if(code){
   onPass();
   result.textContent+='Practice passed. Both final questions also count toward mastery.';
  }
 };
 function reset(){
  step(0);find('form').reset();result.textContent='';find('.clue').hidden=true;
 }
 reset();
 return reset;
}

// Advance existing discrete states only on request, preserving manual inspection.
function timeline(host, max, seconds, render, first=0){
 const controls=document.createElement('div');
 controls.className='timeline';
 controls.innerHTML='<button type="button">Play</button><button type="button">Pause</button><button type="button">Step</button><span></span>';
 host.after(controls);
 const [play,pause,step]=controls.querySelectorAll('button');
 let frame,index=first;
 function stop(){cancelAnimationFrame(frame)}
 function show(n){
  index=n;render(n);
  controls.querySelector('span').textContent=' '+n+' / '+max;
 }
 play.onclick=()=>{
  stop();
  if(index===max)show(first);
  const start=index, time=performance.now();
  const stride=matchMedia('(prefers-reduced-motion: reduce)').matches?Math.ceil(max/10):1;
  function advance(now){
   const elapsed=Math.max(0,now-time)/1000;
   const distance=elapsed*max/seconds;
   const n=distance>=max-start?max:start+stride*Math.floor(distance/stride);
   if(n!==index)show(n);
   if(index<max)frame=requestAnimationFrame(advance);
  }
  frame=requestAnimationFrame(advance);
 };
 pause.onclick=stop;
 step.onclick=()=>{stop();show(index===max?first:index+1)};
 document.addEventListener('change',stop);
 document.getElementById('reset').addEventListener('click',()=>{stop();index=first;controls.querySelector('span').textContent=first+' / '+max});
 controls.querySelector('span').textContent=first+' / '+max;
 return {sync(n){stop();index=n;controls.querySelector('span').textContent=' '+n+' / '+max}};
}
