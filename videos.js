/* Na versão do Claude o YouTube não toca dentro da página (bloqueio de segurança).
   Lá, troca cada vídeo por um cartão que abre o YouTube numa aba nova.
   No site do GitHub nada muda: os vídeos tocam dentro da página. */
(function(){
  if(!window.claude||!window.claude.use) return;
  var en=(document.documentElement.lang||'').indexOf('en')===0;
  document.querySelectorAll('.polaroid .frame iframe').forEach(function(f){
    var m=(f.getAttribute('src')||'').match(/embed\/([\w-]{6,})/); if(!m) return;
    var a=document.createElement('a');
    a.className='yt-card'; a.href='https://www.youtube.com/watch?v='+m[1]; a.target='_blank'; a.rel='noopener';
    var play=document.createElement('span'); play.className='yt-play'; play.textContent='▶';
    var t=document.createElement('span'); t.className='yt-txt'; t.textContent=en?'Watch on YouTube':'Assistir no YouTube';
    a.setAttribute('aria-label',(en?'Watch on YouTube: ':'Assistir no YouTube: ')+(f.title||''));
    a.append(play,t);
    f.replaceWith(a);
  });
})();
