/* Botões 👍 / 👎 em cada matéria. Os votos ficam guardados no banco do
   Artifact (claude.ai) para o Claude filtrar as próximas edições.
   Fora do claude.ai (ex.: github.io) os botões não aparecem. */
(function(){
  if(!window.claude||!window.claude.use) return;
  var en=(document.documentElement.lang||'').indexOf('en')===0;
  var T=en?{up:'Interesting',down:'Not for me',ok:'Saved, thanks!',err:'Could not save.'}
          :{up:'Interessante',down:'Não me interessa',ok:'Anotado!',err:'Não consegui salvar.'};
  var meta=document.querySelector('meta[name="qn-edicao"]');
  var edicao=meta?meta.content:'';
  function alvos(){
    var out=[];
    var art=document.querySelector('.materia[data-slug]');
    if(art){out.push({slug:art.dataset.slug,titulo:art.querySelector('h2').textContent,secao:art.querySelector('.kicker').textContent,onde:art.querySelector('.fonte')});return out;}
    document.querySelectorAll('.story').forEach(function(st){
      var a=st.querySelector('a[href^="artigos/"]'); if(!a) return;
      var slug=a.getAttribute('href').replace(/^artigos\//,'').replace(/\.html$/,'');
      var h=st.querySelector('h3'); var sec=st.closest('section');
      var titulo=h?h.textContent:(sec&&sec.querySelector('h2')?sec.querySelector('h2').textContent:slug);
      var k=sec&&sec.querySelector('.kicker');
      out.push({slug:slug,titulo:titulo,secao:k?k.textContent:'',onde:st});
    });
    return out;
  }
  window.claude.use('db').then(function(db){
    if(!db) return;
    alvos().forEach(function(t){
      var id=(edicao?edicao+'_':'')+t.slug;
      var ref=db.doc('votos/'+id);
      var box=document.createElement('div'); box.className='votos';
      var up=document.createElement('button'); up.type='button'; up.className='voto'; up.textContent='👍🏻 '+T.up;
      var dn=document.createElement('button'); dn.type='button'; dn.className='voto'; dn.textContent='👎🏻 '+T.down;
      var msg=document.createElement('span'); msg.className='voto-msg'; msg.setAttribute('role','status');
      box.append(up,dn,msg);
      if(t.onde.classList.contains('fonte')) t.onde.after(box); else t.onde.append(box);
      var atual=null;
      function pinta(){up.setAttribute('aria-pressed',atual==='up');dn.setAttribute('aria-pressed',atual==='down');}
      pinta();
      ref.get().then(function(s){if(s.exists){atual=(s.data()||{}).voto||null;pinta();}}).catch(function(){});
      function vota(v){
        var novo=atual===v?null:v;
        var p=novo?ref.set({voto:novo,slug:t.slug,titulo:t.titulo,secao:t.secao,edicao:edicao,idioma:en?'en':'pt',em:new Date().toISOString()}):ref.delete();
        p.then(function(){atual=novo;pinta();msg.textContent=novo?T.ok:'';},function(){msg.textContent=T.err;});
      }
      up.addEventListener('click',function(){vota('up');});
      dn.addEventListener('click',function(){vota('down');});
    });
  });
})();
