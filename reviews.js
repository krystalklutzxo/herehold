/* Herehold reader reviews.
   Add ONLY real reviews from real readers who agreed to have them shared
   (Gumroad reviews, or website reviews where "Herehold may share my review" was checked).
   Copy their words exactly. Use only the name or initials they gave.
   Format, one per line inside the brackets:
   {name:'J. M.', guide:'The Overthinking Survival Guide', rating:5, text:'Their exact words.', source:'Gumroad', date:'Dec 2026'},
*/
window.HEREHOLD_REVIEWS = [
];

(function(){
  var list = window.HEREHOLD_REVIEWS || [];
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function stars(n){n=Math.max(0,Math.min(5,Math.round(+n||0)));return '<span class="rv-stars" aria-label="'+n+' out of 5 stars">'+'★★★★★'.slice(0,n)+'<span class="rv-off">'+'★★★★★'.slice(0,5-n)+'</span></span>';}
  document.querySelectorAll('[data-reviews]').forEach(function(box){
    var guide = box.getAttribute('data-guide');
    var items = guide ? list.filter(function(r){return r.guide===guide;}) : list;
    if(!items.length){
      box.innerHTML = '<div class="rv-empty"><p class="rv-big">Be one of the first to review'+(guide?' this guide':' a Herehold guide')+'.</p>'+
        '<p>Herehold is new, and every review here comes from a real reader. Tried a guide or the free reset? Your honest words help the next person decide.</p>'+
        '<div class="btns"><a class="btn" href="/#review-form">Write a review</a><a class="btn ghost" href="https://gumroad.com/library">Review on Gumroad</a></div></div>';
      return;
    }
    box.innerHTML = '<div class="rv-grid">'+items.map(function(r){
      return '<figure class="rv-card">'+stars(r.rating)+'<blockquote>'+esc(r.text)+'</blockquote><figcaption><b>'+esc(r.name||'A Herehold reader')+'</b>'+
        (guide?'':' · '+esc(r.guide))+(r.source?' · '+esc(r.source):'')+(r.date?' · '+esc(r.date):'')+'</figcaption></figure>';
    }).join('')+'</div><div class="btns" style="margin-top:20px"><a class="btn ghost" href="/#review-form">Write a review</a></div>';
  });
})();
