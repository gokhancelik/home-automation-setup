# -*- coding: utf-8 -*-
"""Builds the static study site into the parent directory. Run: python3 build.py"""
import html, os
from data import WEEKS, PHASES

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
N = len(WEEKS)

CSS = """
:root{--bg:#f5f3ee;--card:#fff;--ink:#1d2433;--mut:#667085;--brand:#1d4e89;--brand2:#2f6db5;--acc:#f28c28;--ok:#2e7d32;--line:#e5e1d8;--soft:#eef3fa;--r:18px}
@media (prefers-color-scheme:dark){:root{--bg:#10151f;--card:#1a2130;--ink:#e8ebf2;--mut:#9aa4b8;--brand:#8ab4f8;--brand2:#6aa0f0;--acc:#ffb05c;--ok:#6fcf74;--line:#2a3347;--soft:#212b40}}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:19px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;padding-bottom:84px}
.wrap{max-width:760px;margin:0 auto;padding:0 16px}
a{color:var(--brand2)}
.hero{background:linear-gradient(135deg,#1d4e89,#2f6db5 60%,#f28c28);color:#fff;padding:28px 0 26px;border-radius:0 0 28px 28px;margin-bottom:18px}
.hero h1{margin:0 0 4px;font-size:1.85rem;line-height:1.2}
.hero p{margin:4px 0 0;opacity:.92}
.hero .back{display:inline-block;color:#fff;text-decoration:none;opacity:.9;margin-bottom:10px;font-size:.95rem}
.badge{display:inline-block;background:rgba(255,255,255,.2);padding:2px 12px;border-radius:99px;font-size:.85rem;margin-bottom:8px}
.card{background:var(--card);border-radius:var(--r);padding:16px 18px;margin:14px 0;box-shadow:0 1px 3px rgba(0,0,0,.07);border:1px solid var(--line)}
h2{font-size:1.35rem;margin:0 0 8px;color:var(--brand)}
h3{font-size:1.12rem;margin:16px 0 6px}
details.card>summary{cursor:pointer;font-weight:700;font-size:1.25rem;color:var(--brand);list-style:none;display:flex;justify-content:space-between;align-items:center;padding:2px 0;min-height:32px}
details.card>summary::-webkit-details-marker{display:none}
details.card>summary::after{content:"+";font-size:1.5rem;line-height:1;color:var(--acc)}
details.card[open]>summary::after{content:"\\2212"}
details.card[open]>summary{margin-bottom:8px}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:8px 0;border-radius:12px;border:1px solid var(--line)}
table{border-collapse:collapse;width:100%;font-size:1rem}
th,td{padding:9px 11px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--soft);white-space:nowrap}
tr:last-child td{border-bottom:0}
.ex{background:var(--soft);border-left:4px solid var(--acc);border-radius:10px;padding:12px 14px;margin:8px 0;font-size:1.05rem;overflow-wrap:anywhere}
.note,small,.mut{color:var(--mut)}
.note{font-size:1rem}
.week-list{display:grid;gap:10px}
.wk{display:flex;align-items:center;gap:14px;text-decoration:none;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:16px;padding:12px 14px;box-shadow:0 1px 2px rgba(0,0,0,.05);min-height:64px}
.wk:active{transform:scale(.99)}
.wk .num{flex:0 0 40px;height:40px;border-radius:50%;background:var(--brand);color:#fff;display:grid;place-items:center;font-weight:700}
.wk .txt{flex:1;min-width:0}
.wk b{display:block;line-height:1.25}
.wk small{display:block;line-height:1.35;margin-top:2px;font-size:.95rem}
.wk .chk{font-size:1.4rem;color:var(--mut)}
.wk.done{border-color:var(--ok)}
.wk.done .num{background:var(--ok)}
.wk.done .chk{color:var(--ok)}
.phase{margin:22px 4px 8px;font-size:.9rem;text-transform:uppercase;letter-spacing:.08em;color:var(--mut);font-weight:700}
.prog{height:12px;border-radius:99px;background:rgba(255,255,255,.3);overflow:hidden;margin-top:14px}
.prog>i{display:block;height:100%;width:0;background:#fff;border-radius:99px;transition:width .4s}
.anki{list-style:none;margin:0;padding:0}
.anki li{display:flex;gap:10px;align-items:flex-start;padding:10px 0;border-bottom:1px solid var(--line)}
.anki li:last-child{border-bottom:0}
.anki .t{flex:1}
.anki b{display:block}
.anki span{color:var(--mut);font-size:1rem}
.say{flex:0 0 44px;height:44px;border-radius:50%;border:1px solid var(--line);background:var(--soft);font-size:1.05rem;cursor:pointer}
.btn{display:block;width:100%;border:0;border-radius:14px;background:var(--brand);color:#fff;font:600 1.1rem system-ui,sans-serif;padding:14px;margin:10px 0 0;cursor:pointer;text-align:center;text-decoration:none}
.btn.alt{background:var(--soft);color:var(--brand)}
.btn.ok{background:var(--ok)}
.btnrow{display:grid;gap:8px;grid-template-columns:1fr}
@media(min-width:560px){.btnrow{grid-template-columns:1fr 1fr}}
.msg{display:block;margin-top:8px;color:var(--ok);font-size:.92rem;min-height:1.2em}
.task{margin:12px 0 2px;line-height:1.5}
.task b{color:var(--brand);margin-right:4px}
.hw{width:100%;min-height:84px;font:18px/1.45 system-ui,sans-serif;padding:10px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);resize:vertical}
.hw:focus{outline:2px solid var(--brand2);border-color:transparent}
.dlg p{margin:8px 0}
.dlg .who{font-weight:700;color:var(--brand)}
.dlg small{display:block}
.letter{white-space:pre-wrap;background:var(--soft);border-radius:12px;padding:14px;font-size:1.05rem}
.nav{position:fixed;left:0;right:0;bottom:0;z-index:5;background:var(--card);border-top:1px solid var(--line);padding:8px 12px calc(8px + env(safe-area-inset-bottom));display:flex;gap:8px;justify-content:center}
.nav a{flex:1;max-width:240px;text-align:center;text-decoration:none;padding:12px 8px;border-radius:12px;background:var(--soft);color:var(--brand);font-weight:600;font-size:1.05rem}
.nav a.off{visibility:hidden}
ul,ol{padding-left:22px}
li{margin:4px 0}
"""

def page(title, body, week=0, extra_head=""):
    return f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1d4e89">
<title>{E(title)}</title>
<link rel="stylesheet" href="style.css">{extra_head}</head>
<body data-week="{week}">
{body}
<script src="app.js"></script>
</body></html>"""

def nav(w):
    prev_ = f'<a href="week-{w-1}.html">‹ Hafta {w-1}</a>' if w > 1 else '<a class="off">.</a>'
    next_ = f'<a href="week-{w+1}.html">Hafta {w+1} ›</a>' if w < N else '<a class="off">.</a>'
    return f'<nav class="nav">{prev_}<a href="index.html">Ana sayfa</a>{next_}</nav>'

def phase_of(w):
    for name, rng in PHASES:
        if w in rng:
            return name

def day_plan(d):
    rows = [
        ("Pazartesi", "1 saat", "Gramer bölümünü okuyun, örnek cümleleri yüksek sesle söyleyin."),
        ("Salı", "1 saat", "Kelimeleri ve Anki kalıplarını Anki'ye ekleyin. Her kalıpla kendi cümlenizi yazın."),
        ("Çarşamba", "1,5 saat", "Ödevin yazılı bölümlerini yapın. Takıldığınız yeri not edin."),
        ("Perşembe", "1 saat", "Dinleme: " + d["listen"] + "."),
        ("Cuma", "1 saat", "Okuma: kısa bir metin (haber, mektup, etiket) okuyun. Kelime tekrarı yapın."),
        ("Cumartesi", "1,5 saat", "Konuşma kaydı: " + d["speak"] + ". Sonra ödevi tamamlayıp tek mesajla sohbete gönderin."),
        ("Pazar", "0,5 saat", "Haftalık tekrar, kartlara bir daha bakın, bir sonraki haftaya göz atın."),
    ]
    return "".join(f'<tr><td><b>{a}</b><br><small>{b}</small></td><td>{E(c) if False else c}</td></tr>' for a, b, c in rows)

def week_page(w, d):
    vocab = "".join(f"<tr><td><b>{E(a)}</b></td><td>{E(b)}</td></tr>" for a, b in d["vocab"])
    anki = "".join(
        f'<li data-nl="{E(a, True)}" data-tr="{E(b, True)}"><button class="say" aria-label="Dinle" title="Dinle">🔊</button><div class="t"><b>{E(a)}</b><span>{E(b)}</span></div></li>'
        for a, b in d["anki"])
    extra = ""
    if d.get("dialog"):
        lines = "".join(f'<p><span class="who">{E(s)}:</span> {E(nl)}<small>{E(tr)}</small></p>' for s, nl, tr in d["dialog"])
        extra = f'<details class="card" open><summary>{E(d["extra_title"])}</summary><div class="dlg">{lines}</div></details>'
    if d.get("letter"):
        extra = f'<details class="card" open><summary>{E(d["extra_title"])}</summary><div class="letter">{E(d["letter"])}</div></details>'
    hw = ""
    for sec in d["homework"]:
        letter = sec["t"][0]
        hw += f'<h3>{E(sec["t"])}</h3>'
        if sec.get("n"):
            hw += f'<p class="note">{sec["n"]}</p>'
        for i, t in enumerate(sec["tasks"], 1):
            hw += f'<div class="task"><b>{letter}{i}.</b>{t}</div>'
    body = f"""
<header class="hero"><div class="wrap">
<a class="back" href="index.html">‹ Ana sayfa</a><br>
<span class="badge">Hafta {w} / {N} · {E(phase_of(w))}</span>
<h1>{E(d["title"])}</h1><p>{E(d["goal"])}</p>
</div></header>
<main class="wrap">
<details class="card" open><summary>Bu hafta ne öğreneceksiniz</summary>{d["grammar"]}</details>
<details class="card"><summary>Kelimeler</summary><div class="tw"><table>{vocab}</table></div></details>
<details class="card" open><summary>Anki kalıpları</summary>
<p class="note">Bu cümleleri Anki'ye ekleyin. 🔊 ile Hollandaca telaffuzu dinleyebilirsiniz (telefonunuzda Hollandaca ses yüklüyse).</p>
<ul class="anki" id="anki">{anki}</ul>
<div class="btnrow"><button class="btn" id="anki-copy">Kartları kopyala</button><button class="btn alt" id="anki-dl">.txt olarak indir</button></div>
<span class="msg" id="anki-msg"></span>
<p class="note">Anki masaüstünde: Dosya, İçe aktar, sekmeyle ayrılmış .txt. İlk sütun ön yüz, ikinci sütun arka yüz. Elle eklemek isterseniz \"Ekle\" ekranında her cümleyi tek tek girebilirsiniz.</p>
</details>
{extra}
<details class="card"><summary>Bu haftanın programı</summary>
<div class="tw"><table>{day_plan(d)}</table></div>
<p class="note">Her gün Anki için ayrıca 10-15 dakika.</p></details>
<details class="card" open><summary>Ödev</summary>
<p class="note">Cevaplarınız bu tarayıcıda otomatik saklanır. Bittiğinde aşağıdaki düğmeyle kopyalayıp sohbete yapıştırın, ben kontrol edeyim.</p>
{hw}
<button class="btn" id="hw-copy">Ödev cevaplarını kopyala</button>
<span class="msg" id="hw-msg"></span>
</details>
<button class="btn alt" id="done-btn">Bu haftayı tamamladım</button>
</main>
{nav(w)}"""
    return page(f"Hafta {w}: {d['title']}", body, week=w)

def index_page():
    cards = ""
    for name, rng in PHASES:
        cards += f'<div class="phase">{E(name)}</div><div class="week-list">'
        for w in rng:
            d = WEEKS[w]
            cards += f'<a class="wk" data-week="{w}" href="week-{w}.html"><span class="num">{w}</span><span class="txt"><b>{E(d["title"])}</b><small>{E(d["goal"])}</small></span><span class="chk">›</span></a>'
        cards += "</div>"
    daily = [("Pazartesi","1 saat","Gramer konusu ve alıştırma"),("Salı","1 saat","Gramer ve cümle kurma"),("Çarşamba","1,5 saat","Konu tekrarı ve yazma"),("Perşembe","1 saat","Dinleme ve gölgeleme"),("Cuma","1 saat","Kelime tekrarı ve okuma"),("Cumartesi","1,5 saat","Konuşma kaydı ve ödev"),("Pazar","0,5 saat","Haftalık tekrar")]
    drows = "".join(f"<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>" for a, b, c in daily)
    body = f"""
<header class="hero"><div class="wrap">
<span class="badge">A2 · Inburgering hazırlığı</span>
<h1>Hollandaca çalışma planı</h1>
<p>{N} hafta, haftada yaklaşık 8 saat, kendi kendine.</p>
<div class="prog"><i id="prog-bar"></i></div>
<p id="prog-txt" style="font-size:.9rem">0 / {N} hafta tamamlandı</p>
</div></header>
<main class="wrap">
<details class="card" open><summary>Haftalık yapı</summary>
<div class="tw"><table><tr><th>Gün</th><th>Süre</th><th>Çalışma</th></tr>{drows}</table></div>
<p class="note">Her gün Anki ile 10-15 dakika kelime ve kalıp tekrarı ekleyin.</p></details>
<h2 style="margin-top:22px">Haftalık plan</h2>
{cards}
<details class="card" style="margin-top:22px"><summary>Anki nedir?</summary>
<p>Aralıklı tekrar yöntemiyle çalışan ücretsiz bir kart uygulaması. Kartı unutmaya yakın bir zamanda tekrar gösterir. Her hafta sayfasındaki \"Anki kalıpları\" kısmını kopyalayıp kart olarak ekleyebilirsiniz.</p></details>
<details class="card"><summary>Kaynaklar</summary><ul>
<li>NOS Nieuws in Gewone Taal ve NOS Jeugdjournaal: sade Hollandaca dinleme</li>
<li>Staatsexamens NT2 resmi örnek materyal</li>
<li>Gölgeleme: kısa bir kaydı duyduğunuz gibi tekrarlayın</li>
<li>Sınav koşullarını IND ve DUO sitelerinden doğrulayın</li></ul></details>
</main>"""
    return page("Hollandaca çalışma planı", body)

JS = r"""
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
"""

def main():
    # clean old generated files
    for f in os.listdir(OUT):
        if f.startswith("week-") and f.endswith(".html"):
            os.remove(os.path.join(OUT, f))
    files = {"index.html": index_page(), "style.css": CSS.strip(), "app.js": JS.strip()}
    for w, d in WEEKS.items():
        files[f"week-{w}.html"] = week_page(w, d)
    for name, content in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(content)
    total = sum(len(c.encode("utf-8")) for c in files.values())
    print(len(files), "files,", total, "bytes")
    return list(files)

if __name__ == "__main__":
    main()
