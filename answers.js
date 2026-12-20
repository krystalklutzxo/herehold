/* Ask Herehold: answered questions shown on herehold.com.
   Add ONLY questions where the person chose "OK to share anonymously".
   Remove anything that could identify them or anyone else (names, places, workplaces).
   Use the nickname they gave, or leave it blank for "Anonymous".
   Format, one per line inside the brackets:
   {nick:'Tired Tuesday', topic:'Overthinking', q:'Their question, lightly trimmed.', a:'Your answer.', date:'Jan 2027'},
*/
window.HEREHOLD_ANSWERS = [
];

(function(){
  var list = window.HEREHOLD_ANSWERS || [];
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  var box = document.querySelector('[data-answers]'); if(!box) return;
  if(!list.length){
    box.innerHTML = '<p class="ask-empty">The first answers are on their way. Ask yours, and it could be one of them.</p>';
    return;
  }
  box.innerHTML = list.map(function(x){
    return '<details class="ask-item"><summary><span class="tip-tag">'+esc(x.topic||'Question')+'</span><span>'+esc(x.q)+'</span></summary>'+
      '<div class="ask-a"><p class="ask-by">Asked by '+esc(x.nick||'Anonymous')+(x.date?' · '+esc(x.date):'')+'</p><p>'+esc(x.a).replace(/\n/g,'<br>')+'</p></div></details>';
  }).join('');
})();
