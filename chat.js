/* Chat flutuante: selecione um trecho e pergunte ao Claude sobre ele.
   Usa a capacidade "sample" do Artifact (claude.ai). Fora do claude.ai não aparece. */
(function(){
  if(!window.claude||!window.claude.use) return;
  var en=(document.documentElement.lang||'').indexOf('en')===0;
  var T=en?{btn:'Ask Claude',chip:'💬 Ask about this',title:'Ask Claude',ph:'Ask about the story or the selected text…',send:'Send',close:'Close',sel:'Selected text',think:'Thinking…',err:'Could not answer now. Try again in a moment.',hint:'Select a sentence in the story to ask about it, or just type a question.',clear:'Remove'}
          :{btn:'Pergunte ao Claude',chip:'💬 Perguntar sobre isto',title:'Pergunte ao Claude',ph:'Pergunte sobre a matéria ou o trecho marcado…',send:'Enviar',close:'Fechar',sel:'Trecho marcado',think:'Pensando…',err:'Não consegui responder agora. Tente de novo daqui a pouco.',hint:'Selecione uma frase da matéria para perguntar sobre ela, ou só escreva sua pergunta.',clear:'Tirar'};

  window.claude.use('sample').then(function(sample){
    if(!sample) return;
    var hist=[], trecho='', ocupado=false;

    function el(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
    var fab=el('button','chat-fab','💬'); fab.type='button'; fab.setAttribute('aria-label',T.btn); fab.title=T.btn;
    var chip=el('button','chat-chip',T.chip); chip.type='button'; chip.hidden=true;
    var panel=el('aside','chat-panel'); panel.hidden=true; panel.setAttribute('aria-label',T.title);
    var head=el('div','chat-head'); head.append(el('b',null,T.title));
    var fechar=el('button','chat-x','×'); fechar.type='button'; fechar.setAttribute('aria-label',T.close); head.append(fechar);
    var log=el('div','chat-log'); log.setAttribute('aria-live','polite'); log.append(el('p','chat-hint',T.hint));
    var quote=el('div','chat-quote'); quote.hidden=true;
    var qtxt=el('span'); var qx=el('button','chat-qx',T.clear); qx.type='button';
    quote.append(el('small',null,T.sel),qtxt,qx);
    var form=el('form','chat-form'); var inp=el('textarea'); inp.rows=2; inp.placeholder=T.ph;
    var go=el('button','chat-send',T.send); go.type='submit';
    var mic=el('button','chat-mic','🎤'); mic.type='button'; mic.hidden=true; mic.setAttribute('aria-label',en?'Dictate':'Ditar'); mic.title=en?'Dictate':'Ditar';
    form.append(inp,mic,go);
    // Microfone: só aparece onde o Claude oferece ditado (Chrome e app desktop). No iPhone, use o microfone do teclado.
    window.claude.use('dictation').then(function(d){
      if(!d) return;
      mic.hidden=false;
      var base='';
      d.onPartial(function(e){inp.value=base+e.text;});
      d.onFinal(function(e){base=base+e.text+' ';inp.value=base;});
      d.onState(function(e){
        var on=e.state==='listening'||e.state==='starting';
        mic.classList.toggle('on',on); mic.setAttribute('aria-pressed',on);
        if(e.state==='idle'&&e.reason==='not_granted') mic.hidden=true;
      });
      mic.addEventListener('click',function(){
        if(d.active()){d.stop().catch(function(){});return;}
        base=inp.value?inp.value.replace(/\s*$/,' '):'';
        d.start({language:en?'en':'pt-BR'}).catch(function(err){if(err&&err.code==='not_granted') mic.hidden=true;});
      });
    });
    panel.append(head,log,quote,form);
    document.body.append(fab,chip,panel);

    function contexto(){
      var art=document.querySelector('.materia');
      var src=art||document.querySelector('.page:not([hidden])')||document.querySelector('main')||document.body;
      var c=src.cloneNode(true);c.querySelectorAll('.votos,button,script,iframe').forEach(function(x){x.remove();});
      return (c.textContent||'').replace(/[ \t]+/g,' ').replace(/\s*\n\s*/g,'\n').trim().slice(0,9000);
    }
    function setTrecho(t){trecho=t;qtxt.textContent='“'+t+'”';quote.hidden=!t;}
    // Celular: tamanho fixo em px (não muda quando o teclado abre); o painel só sobe acima do teclado.
    var movel=window.matchMedia('(max-width:720px)');
    function fixaTamanho(){
      if(movel.matches){panel.style.height=Math.round(Math.min(460,window.innerHeight*0.5))+'px';}
      else panel.style.height='';
    }
    function acimaDoTeclado(){
      var vv=window.visualViewport; if(!vv||!movel.matches){panel.style.bottom='';return;}
      var teclado=Math.max(0,window.innerHeight-(vv.offsetTop+vv.height));
      panel.style.bottom=(12+teclado)+'px';
    }
    if(window.visualViewport){window.visualViewport.addEventListener('resize',acimaDoTeclado);window.visualViewport.addEventListener('scroll',acimaDoTeclado);}
    function abrir(){fixaTamanho();acimaDoTeclado();panel.hidden=false;fab.hidden=true;if(!movel.matches)setTimeout(function(){inp.focus();},0);}
    function fecharP(){panel.hidden=true;fab.hidden=false;}

    fab.addEventListener('click',abrir);
    fechar.addEventListener('click',fecharP);
    qx.addEventListener('click',function(){setTrecho('');});

    function selecao(){
      var s=window.getSelection(); if(!s||s.isCollapsed) return '';
      var n=s.anchorNode; if(n&&panel.contains(n)) return '';
      return s.toString().trim().slice(0,1200);
    }
    function mostraChip(){
      var t=selecao(); if(!t){chip.hidden=true;return;}
      var r=window.getSelection().getRangeAt(0).getBoundingClientRect();
      chip.hidden=false;
      var top=r.bottom+8; if(top>window.innerHeight-50) top=r.top-44;
      chip.style.top=Math.max(8,top)+'px';
      chip.style.left=Math.min(window.innerWidth-chip.offsetWidth-8,Math.max(8,r.left))+'px';
    }
    document.addEventListener('mouseup',function(){setTimeout(mostraChip,0);});
    document.addEventListener('touchend',function(){setTimeout(mostraChip,250);});
    document.addEventListener('selectionchange',function(){if(!selecao()) chip.hidden=true;});
    window.addEventListener('scroll',function(){chip.hidden=true;},{passive:true});
    chip.addEventListener('mousedown',function(e){e.preventDefault();});
    chip.addEventListener('click',function(){setTrecho(selecao());chip.hidden=true;abrir();});

    function bolha(quem,txt){var b=el('div','chat-msg '+quem,txt);log.append(b);log.scrollTop=log.scrollHeight;return b;}

    form.addEventListener('submit',function(e){
      e.preventDefault();
      var q=inp.value.trim(); if(!q||ocupado) return;
      var h=log.querySelector('.chat-hint'); if(h) h.remove();
      var mostrado=trecho?('“'+trecho+'”\n\n'+q):q;
      bolha('eu',mostrado);
      var pergunta=(trecho?(en?'Selected text: "':'Trecho marcado: "')+trecho+'"\n\n':'')+q;
      inp.value=''; setTrecho('');
      var sys=en
        ?'You are Claude, helping the reader of "The Queen\'s News", her personal daily newspaper. Answer in simple English, short and clear (she is not a native speaker). Use the page text below as context. If you add facts that are not in the text, say they come from your general knowledge and may be out of date. Plain text, no Markdown.\n\nPAGE TEXT:\n'
        :'Você é o Claude, ajudando a leitora do "The Queen\'s News", o jornal diário pessoal dela. Responda em português do Brasil, simples, curto e claro. Use o texto da página abaixo como contexto. Se acrescentar fatos que não estão no texto, diga que vêm do seu conhecimento geral e podem estar desatualizados. Texto simples, sem Markdown.\n\nTEXTO DA PÁGINA:\n';
      var msgs=[{role:'user',content:sys+contexto()+'\n\n---\n'+(hist.length?'':pergunta)}];
      if(hist.length){msgs[0].content+=(en?'(conversation follows)':'(a conversa continua)');msgs.push({role:'assistant',content:en?'Ok.':'Certo.'});msgs=msgs.concat(hist);msgs.push({role:'user',content:pergunta});}
      var resp=bolha('claude',T.think); ocupado=true; go.disabled=true;
      sample(msgs,{cache:false,onText:function(u){resp.textContent=u.text;log.scrollTop=log.scrollHeight;}})
        .then(function(r){resp.textContent=r.text;hist.push({role:'user',content:pergunta},{role:'assistant',content:r.text});if(hist.length>12)hist=hist.slice(-12);})
        .catch(function(err){resp.textContent=(err&&err.code==='not_granted')?(en?'Claude is not allowed on this page.':'O Claude não tem permissão nesta página.'):T.err;resp.classList.add('erro');})
        .then(function(){ocupado=false;go.disabled=false;});
    });
    inp.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();form.requestSubmit();}});
  });
})();
