(function(){
 function get(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v):d}catch(e){return d}}
 function set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
 function copy(text,msg,ok){
  function done(){msg.textContent=ok}
  function fail(){msg.textContent="Kopyalanamadı. Metni elle seçin.";window.prompt("Metni kopyalayın:",text)}
  if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(text).then(done,fail)}
  else{var t=document.createElement("textarea");t.value=text;t.style.position="fixed";t.style.opacity="0";document.body.appendChild(t);t.select();try{document.execCommand("copy")?done():fail()}catch(e){fail()}document.body.removeChild(t)}
 }
 var week=parseInt(document.body.getAttribute("data-week")||"0",10);
 var done=get("sp-done",{});
 if(!week){
  var cards=document.querySelectorAll(".wk"),n=0;
  cards.forEach(function(c){var w=c.getAttribute("data-week");if(done[w]){c.classList.add("done");c.querySelector(".chk").textContent="✓";n++}});
  var bar=document.getElementById("prog-bar");if(bar)bar.style.width=(n/cards.length*100)+"%";
  var tx=document.getElementById("prog-txt");if(tx)tx.textContent=n+" / "+cards.length+" hafta tamamlandı";
  return;
 }
 // homework
 var KEY="sp-hw-"+week,store=get(KEY,{});
 if(week===1&&!Object.keys(store).length){var old=get("study-plan-homework-v1",{});if(old&&Object.keys(old).length){store=old;set(KEY,store)}}
 var tasks=document.querySelectorAll(".task");
 tasks.forEach(function(el,i){
  var id="t"+i,ta=document.createElement("textarea");
  ta.className="hw";ta.placeholder="Cevabınız";ta.value=store[id]||"";
  ta.addEventListener("input",function(){store[id]=ta.value;set(KEY,store)});
  el.insertAdjacentElement("afterend",ta);
 });
 var hb=document.getElementById("hw-copy"),hm=document.getElementById("hw-msg");
 if(hb)hb.addEventListener("click",function(){
  var lines=["Hafta "+week+" ödev cevaplarım:"];
  tasks.forEach(function(el,i){lines.push("");lines.push(el.textContent.trim());lines.push("Cevap: "+((store["t"+i]||"").trim()||"(boş)"))});
  copy(lines.join("\n"),hm,"Kopyalandı. Sohbete yapıştırabilirsiniz.");
 });
 // anki
 var items=[].slice.call(document.querySelectorAll("#anki li"));
 var tsv=items.map(function(li){return li.getAttribute("data-nl")+"\t"+li.getAttribute("data-tr")}).join("\n");
 var ac=document.getElementById("anki-copy"),am=document.getElementById("anki-msg");
 if(ac)ac.addEventListener("click",function(){copy(tsv,am,"Kopyalandı.")});
 var ad=document.getElementById("anki-dl");
 if(ad)ad.addEventListener("click",function(){
  var blob=new Blob([tsv],{type:"text/plain;charset=utf-8"}),a=document.createElement("a");
  a.href=URL.createObjectURL(blob);a.download="hollandaca-hafta-"+week+"-anki.txt";document.body.appendChild(a);a.click();document.body.removeChild(a);am.textContent="İndirildi.";
 });
 // speech
 var canSay="speechSynthesis"in window;
 items.forEach(function(li){
  var b=li.querySelector(".say");
  if(!canSay){b.style.display="none";return}
  b.addEventListener("click",function(){var u=new SpeechSynthesisUtterance(li.getAttribute("data-nl"));u.lang="nl-NL";u.rate=.85;speechSynthesis.cancel();speechSynthesis.speak(u)});
 });
 // done toggle
 var db=document.getElementById("done-btn");
 function paint(){db.textContent=done[week]?"✓ Tamamlandı (geri al)":"Bu haftayı tamamladım";db.className=done[week]?"btn ok":"btn alt"}
 paint();
 db.addEventListener("click",function(){if(done[week])delete done[week];else done[week]=1;set("sp-done",done);paint()});
})();