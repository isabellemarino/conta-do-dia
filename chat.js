/* Chat flutuante: selecione um trecho e pergunte sobre ele.
   No claude.ai usa o Claude (capacidade "sample" do Artifact).
   Fora dele (GitHub Pages) usa o Gemini, com pesquisa no Google. A chave do Gemini
   NÃO fica no código: a leitora cola uma vez e ela fica só no navegador dela (localStorage). */
(function(){
  var noClaude=!!(window.claude&&window.claude.use);
  var CHAVE='qn-gemini-key', MODELO='gemini-3.8-flash';
  function lerChave(){try{return localStorage.getItem(CHAVE)||'';}catch(e){return '';}}
  function salvarChave(k){try{if(k)localStorage.setItem(CHAVE,k);else localStorage.removeItem(CHAVE);}catch(e){}}
  function gemini(msgs,onText){
    var k=lerChave(); if(!k) return Promise.reject({code:'sem_chave'});
    var sys=msgs[0].content, conv=msgs.slice(1); if(conv[0]&&conv[0].role==='assistant') conv=conv.slice(1);
    if(!conv.length){conv=[{role:'user',content:sys.split('\n\n---\n').pop()}];sys=sys.split('\n\n---\n')[0];}
    var modelos=[MODELO,'gemini-flash-latest'];
    function tenta(i,comBusca){
      var corpo={systemInstruction:{parts:[{text:sys}]},
        contents:conv.map(function(m){return {role:m.role==='assistant'?'model':'user',parts:[{text:m.content}]};})};
      if(comBusca) corpo.tools=[{googleSearch:{}}];
      return fetch('https://generativelanguage.googleapis.com/v1beta/models/'+modelos[i]+':generateContent',{
        method:'POST',headers:{'Content-Type':'application/json','x-goog-api-key':k},body:JSON.stringify(corpo)
      }).catch(function(e){throw {code:'erro',msg:'rede: '+(e&&e.message||e)};})
      .then(function(r){return r.text().then(function(t){
        var j={};try{j=JSON.parse(t);}catch(e){}
        if(!r.ok){
          var msg=(j.error&&j.error.message)||t.slice(0,200);
          if(r.status===404&&i+1<modelos.length) return tenta(i+1,comBusca);
          if(r.status===400&&comBusca&&/tool|search|grounding/i.test(msg)) return tenta(i,false);
          throw {code:(r.status===401||(r.status===400&&/API key/i.test(msg)))?'chave_ruim':'erro',msg:r.status+': '+msg};
        }
        var p=(((j.candidates||[])[0]||{}).content||{}).parts||[];
        return {text:p.map(function(x){return x.text||'';}).join('').trim()||'…'};
      });});
    }
    return tenta(0,true);
  }
  var backend=noClaude?window.claude.use('sample'):Promise.resolve(gemini);
  var en=(document.documentElement.lang||'').indexOf('en')===0;
  var T=en?{btn:'Ask Claude',chip:'💬 Ask about this',title:'Ask Claude',ph:'Ask about the story or the selected text…',send:'Send',close:'Close',sel:'Selected text',think:'Thinking…',err:'Could not answer now. Try again in a moment.',hint:'Select a sentence in the story to ask about it, or just type a question.',clear:'Remove'}
          :{btn:'Pergunte ao Claude',chip:'💬 Perguntar sobre isto',title:'Pergunte ao Claude',ph:'Pergunte sobre a matéria ou o trecho marcado…',send:'Enviar',close:'Fechar',sel:'Trecho marcado',think:'Pensando…',err:'Não consegui responder agora. Tente de novo daqui a pouco.',hint:'Selecione uma frase da matéria para perguntar sobre ela, ou só escreva sua pergunta.',clear:'Tirar'};

  if(!noClaude){T.btn=T.title=en?'Ask Gemini':'Pergunte ao Gemini';}
  backend.then(function(sample){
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
    form.append(inp,go);
    var keyBox=el('form','chat-key'); keyBox.hidden=true;
    var keyInp=el('input'); keyInp.type='password'; keyInp.autocomplete='off'; keyInp.placeholder=en?'Paste your Gemini key':'Cole sua chave do Gemini';
    var keyGo=el('button','chat-send',en?'Save':'Salvar'); keyGo.type='submit';
    keyBox.append(el('small',null,en?'The key stays only in this browser.':'A chave fica só neste navegador.'),keyInp,keyGo);
    keyBox.addEventListener('submit',function(e){e.preventDefault();var k=keyInp.value.trim();if(!k)return;salvarChave(k);keyInp.value='';keyBox.hidden=true;form.hidden=false;});
    function pedeChave(){keyBox.hidden=false;form.hidden=true;}
    if(!noClaude&&!lerChave()) pedeChave();
    panel.append(head,log,quote,keyBox,form);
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
        ?'You are an assistant helping the reader of "The Queen\'s News", her personal daily newspaper. Answer in simple English, short and clear (she is not a native speaker). Use the page text below as context. If you add facts that are not in the text, say they come from your general knowledge and may be out of date. Plain text, no Markdown.\n\nPAGE TEXT:\n'
        :'Você é um assistente ajudando a leitora do "The Queen\'s News", o jornal diário pessoal dela. Responda em português do Brasil, simples, curto e claro. Use o texto da página abaixo como contexto. Se acrescentar fatos que não estão no texto, diga que vêm do seu conhecimento geral e podem estar desatualizados. Texto simples, sem Markdown.\n\nTEXTO DA PÁGINA:\n';
      var msgs=[{role:'user',content:sys+contexto()+'\n\n---\n'+(hist.length?'':pergunta)}];
      if(hist.length){msgs[0].content+=(en?'(conversation follows)':'(a conversa continua)');msgs.push({role:'assistant',content:en?'Ok.':'Certo.'});msgs=msgs.concat(hist);msgs.push({role:'user',content:pergunta});}
      var resp=bolha('claude',T.think); ocupado=true; go.disabled=true;
      sample(msgs,{cache:false,onText:function(u){resp.textContent=u.text;log.scrollTop=log.scrollHeight;}})
        .then(function(r){resp.textContent=r.text;hist.push({role:'user',content:pergunta},{role:'assistant',content:r.text});if(hist.length>12)hist=hist.slice(-12);})
        .catch(function(err){
          if(err&&(err.code==='sem_chave'||err.code==='chave_ruim')){if(err.code==='chave_ruim')salvarChave('');pedeChave();resp.textContent=en?'The Gemini key did not work. Paste it again below.':'A chave do Gemini não funcionou'+(err.msg?' ('+err.msg+')':'')+'. Cole de novo abaixo.';resp.classList.add('erro');return;}
          resp.textContent=(err&&err.msg)?(T.err+'\n('+err.msg+')'):(err&&err.code==='not_granted')?(en?'Claude is not allowed on this page.':'O Claude não tem permissão nesta página.'):T.err;resp.classList.add('erro');})
        .then(function(){ocupado=false;go.disabled=false;});
    });
    inp.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();form.requestSubmit();}});
  });
})();
