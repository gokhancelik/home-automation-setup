# -*- coding: utf-8 -*-
# Content for the 16-week Dutch A2 study site. Edit here, then run build.py.

PHASES = [
    ("Temel gramer", range(1, 5)),
    ("Günlük hayat", range(5, 9)),
    ("Yazma", range(9, 11)),
    ("Konuşma", range(11, 13)),
    ("Sınav hazırlığı", range(13, 17)),
]

def ex(*lines):
    return '<div class="ex">' + "<br>".join(lines) + "</div>"

def table(head, rows):
    h = "".join("<th>%s</th>" % c for c in head)
    r = "".join("<tr>" + "".join("<td>%s</td>" % c for c in row) + "</tr>" for row in rows)
    return '<div class="tw"><table><tr>%s</tr>%s</table></div>' % (h, r)

WEEKS = {}

# ---------------------------------------------------------------- 1
WEEKS[1] = dict(
    title="Cümle yapısı: V2 ve yan cümle",
    goal="Fiilin cümlede nereye gittiğini oturtmak",
    grammar="""
<h3>1. Ana cümlede fiil ikinci sıradadır (V2)</h3>
<p>Cümleyi hangi öğe açarsa açsın, çekimli fiil ikinci sıraya gelir.</p>
""" + ex("Ik woon in Utrecht.", "Morgen ga ik naar de dokter.", "Naar de dokter ga ik morgen.") + """
<p>Cümleyi başka bir öğe açarsa özne ile fiil yer değiştirir: <i>ik ga</i> yerine <i>ga ik</i>.</p>
<h3>2. Yan cümlede çekimli fiil sona gider</h3>
<p><i>dat, omdat, als, toen, of, hoewel, wanneer</i> sonrasında fiil sondadır.</p>
""" + ex("Ik blijf thuis, omdat ik ziek ben.", "Ik weet niet of hij morgen komt.") + """
<p><b>Dikkat:</b> <i>want</i> ve <i>maar</i> yan cümle kurmaz. Fiil ikinci sırada kalır: <i>Ik blijf thuis, want ik ben ziek.</i></p>
<h3>3. Modal fiil ve yardımcı fiil yan cümlede sonda</h3>
""" + ex("Ik denk dat ik morgen moet werken.", "Ik weet dat ik de afspraak heb gemaakt.") + """
<h3>4. Ayrılabilir fiiller</h3>
""" + ex("Ik bel je morgen op. (ana cümle)", "Ik weet niet of ik je morgen opbel. (yan cümle)") + """
<h3>5. Zaman, Yol, Yer sırası (TMP)</h3>
""" + ex("Ik ga morgen met de fiets naar school.") + """
<h3>6. Geçmiş zamana kısa bakış</h3>
<p>Konuşma dilinde geçmiş: <b>hebben/zijn + geçmiş ortaç</b>. Düzenli fiilde ge- + kök + t/d. Hareket veya durum değişikliği bildiren fiiller <i>zijn</i> ile gider. Detayı 2. ve 3. haftada çalışacağız.</p>
""" + ex("werken → gewerkt, wonen → gewoond, maken → gemaakt", "Ik heb gewerkt. Ik ben gegaan."),
    vocab=[("morgen","yarın"),("gisteren","dün"),("vandaag","bugün"),("altijd","her zaman"),("vaak","sık sık"),("soms","bazen"),("nooit","asla"),("meestal","çoğunlukla"),("eerst","önce"),("daarna","sonra"),("omdat","çünkü (yan cümle)"),("want","çünkü (ana cümle)")],
    anki=[("Morgen ga ik naar mijn werk.","Yarın işe gidiyorum."),("Ik blijf thuis, omdat ik ziek ben.","Hasta olduğum için evde kalıyorum."),("Ik weet niet of hij morgen komt.","Yarın gelip gelmeyeceğini bilmiyorum."),("Ik denk dat het morgen regent.","Sanırım yarın yağmur yağacak."),("Elke dag fiets ik naar mijn werk.","Her gün işime bisikletle gidiyorum."),("Ik ga morgen met de trein naar Utrecht.","Yarın trenle Utrecht'e gidiyorum."),("Eerst eet ik, daarna werk ik.","Önce yiyorum, sonra çalışıyorum."),("Ik ben blij dat je er bent.","Burada olmana sevindim.")],
    listen="NOS Nieuws in Gewone Taal'dan 1 kısa haber, aynı kaydı 3 kez",
    speak="1 dakika: \"Gisteren ...\" ile dünü anlatın",
    homework=[
        dict(t="A. Doğru sırayı bulun (V2 ve TMP)", n="Kelimeleri doğru sıraya koyarak tam cümle yazın.", tasks=[
            "naar school / ga ik / morgen", "Nederland / ben / sinds 2021 / in / ik / woon", "met de trein / naar Amsterdam / ga ik / zaterdag", "elke dag / naar het werk / ik / fiets", "vandaag / de huisarts / heb / ik / gebeld"]),
        dict(t="B. Yan cümle kurun", n="İki cümleyi verilen bağlaçla birleştirin. Fiili sona koyun.", tasks=[
            "Ik ben moe. Ik ga slapen. (<i>omdat</i>)", "Ik weet het niet. Hij komt morgen. (<i>of</i>)", "Ik denk. Ik moet morgen werken. (<i>dat</i>)", "Ik ben blij. Ik heb een fiets gekocht. (<i>dat</i>, geçmiş zaman)", "Ik blijf thuis. Ik ben ziek. (<i>omdat</i>)"]),
        dict(t="C. Geçmiş zamanla cümle yazın", n="Doğru yardımcı fiili (hebben veya zijn) seçin.", tasks=[
            "werken (gisteren)", "gaan (vorige week, naar de markt)", "kopen (een fiets)", "komen (naar huis, gisteren)", "maken (een afspraak, bij de huisarts)"]),
        dict(t="D. Ayrılabilir fiil", n="", tasks=[
            "<i>opbellen</i> fiilini ana cümlede kullanın (bugün biri arayın).", "<i>opbellen</i> fiilini yan cümlede kullanın (<i>Ik weet niet of ...</i> ile başlayın)."]),
        dict(t="E. Kısa yazma (80-100 kelime)", n="", tasks=[
            "\"Vorige week\" ile başlayan, geçmiş zamanla yazılmış kısa bir metin yazın. Bir doktor randevusu veya bir alışveriş anlatın. En az 2 yan cümle ve 1 ayrılabilir fiil kullanın."]),
        dict(t="F. Sesli kayıt", n="Kaydı sohbete göndermenize gerek yok, kendi kontrolünüz için.", tasks=[
            "Telefonla 1 dakikalık bir kayıt yapın. Konu: \"Gisteren ...\" (dün ne yaptınız). Geçmiş zamanı en az 3 kez kullanın."]),
    ],
)

# ---------------------------------------------------------------- 2
WEEKS[2] = dict(
    title="Geçmiş zaman I: düzenli fiiller",
    goal="Düzenli fiillerde geçmiş ortacı doğru kurmak",
    grammar="""
<h3>Düzenli geçmiş ortaç: ge- + kök + t/d</h3>
<ol><li>Mastarın <i>-en</i> ekini atın, kök kalır: <i>wonen → woon</i>.</li>
<li><b>'t kofschip:</b> mastarın kökü <b>t, k, f, s, ch, p</b> ile bitiyorsa sona <b>-t</b>, aksi halde <b>-d</b> gelir.</li>
<li>Başa <i>ge-</i> ekleyin.</li></ol>
""" + table(["Mastar","Kök","Sonu","Ortaç"],[
    ["werken","werk","k → t","<b>gewerkt</b>"],["maken","maak","k → t","<b>gemaakt</b>"],["fietsen","fiets","s → t","<b>gefietst</b>"],
    ["wonen","woon","→ d","<b>gewoond</b>"],["bellen","bel","→ d","<b>gebeld</b>"],["spelen","speel","→ d","<b>gespeeld</b>"],
    ["wachten","wacht","kök zaten t","<b>gewacht</b>"],["reizen","reiz","z → d","<b>gereisd</b>"]]) + """
<p><b>İpucu:</b> Kural yazılan köke değil <u>mastara</u> göre işler. <i>reizen</i> ve <i>verhuizen</i> kökte s görünse bile z olduğu için <i>-d</i> alır: gereisd, verhuisd.</p>
<h3>Ge- almayan fiiller</h3>
<p><i>be-, ge-, her-, ont-, ver-</i> ile başlayan fiiller ge- almaz.</p>
""" + ex("betalen → betaald", "bestellen → besteld", "verhuizen → verhuisd", "ontmoeten → ontmoet") + """
<h3>hebben mi zijn mi?</h3>
<p>Çoğu fiil <i>hebben</i> alır. Yer değiştirme bildiren <i>verhuizen</i> gibi fiiller <i>zijn</i> alır: <i>Wij zijn verhuisd.</i> Ortaç cümlenin <b>sonuna</b> gider.</p>
""" + ex("Ik heb gisteren gewerkt.", "Wij hebben lang gewacht."),
    vocab=[("werken","çalışmak"),("wachten (op)","beklemek"),("fietsen","bisiklet sürmek"),("bellen","aramak"),("wonen","yaşamak, oturmak"),("spelen","oynamak"),("leren","öğrenmek"),("huren","kiralamak"),("betalen","ödemek"),("bestellen","sipariş etmek"),("verhuizen","taşınmak"),("al / net / laatst","zaten / az önce / geçenlerde")],
    anki=[("Ik heb gisteren gewerkt.","Dün çalıştım."),("Wij hebben lang gewacht.","Uzun süre bekledik."),("Ik heb de huisarts gebeld.","Pratisyen hekimi aradım."),("Ik heb mijn huur betaald.","Kiramı ödedim."),("Wij zijn vorig jaar verhuisd.","Geçen yıl taşındık."),("Hij heeft de hele dag gespeeld.","Bütün gün oynadı."),("Ik heb een pizza besteld.","Bir pizza sipariş ettim."),("Heb je lang gewacht?","Uzun süre bekledin mi?")],
    listen="NOS Nieuws in Gewone Taal: haberde geçen fiilleri not edin (geçmiş ortaç olanları işaretleyin)",
    speak="1 dakika: \"Gisteren heb ik ...\" ile en az 4 geçmiş fiil kullanın",
    homework=[
        dict(t="A. Geçmiş ortacı yazın", n="Her mastarın geçmiş ortacını yazın.", tasks=["werken","wachten","fietsen","bellen","wonen","spelen","leren","huren","bestellen","betalen"]),
        dict(t="B. Geçmişe çevirin", n="Cümleyi geçmiş zamanda (hebben veya zijn) yeniden yazın.", tasks=["Ik werk vandaag.","Wij wachten op de bus.","Hij belt de dokter.","Ze wonen drie jaar in Rotterdam.","Ik betaal de huur.","Wij verhuizen naar Utrecht."]),
        dict(t="C. Türkçeden Hollandacaya", n="", tasks=["Dün çok çalıştım.","Geçen hafta doktoru aradım.","Kiramı ödedim.","Geçen yıl taşındık."]),
        dict(t="D. Kısa yazma (60-80 kelime)", n="", tasks=["\"Gisteren heb ik ...\" ile başlayın. En az 5 farklı fiili geçmiş zamanda kullanın."]),
        dict(t="E. Sesli kayıt", n="Kendi kontrolünüz için.", tasks=["1 dakika: Dün ne yaptınız? Kaydı dinleyip geçmiş ortaç hatalarını sayın."]),
    ],
)

# ---------------------------------------------------------------- 3
WEEKS[3] = dict(
    title="Geçmiş zaman II: düzensiz fiiller, hebben ve zijn",
    goal="En sık düzensiz ortaçları ve zijn fiillerini bilmek",
    grammar="""
<h3>Düzensiz ortaçlar</h3>
<p>Bunların kuralı yok, mastarla birlikte ezberleyin. Anki kartına tek tek ekleyin.</p>
""" + table(["Mastar","Ortaç","Mastar","Ortaç"],[
    ["eten","gegeten","kopen","gekocht"],["drinken","gedronken","brengen","gebracht"],["zien","gezien","denken","gedacht"],
    ["nemen","genomen","doen","gedaan"],["geven","gegeven","krijgen","gekregen"],["schrijven","geschreven","vinden","gevonden"],
    ["lezen","gelezen","beginnen","begonnen"],["spreken","gesproken","vergeten","vergeten"],["helpen","geholpen","begrijpen","begrepen"]]) + """
<h3>zijn ile kurulan fiiller</h3>
<p>Hareket veya durum değişikliği: yer değiştirme, olma, kalma, varma.</p>
""" + table(["Mastar","Ortaç"],[["gaan","ben gegaan"],["komen","ben gekomen"],["blijven","ben gebleven"],["worden","ben geworden"],["zijn","ben geweest"],["vertrekken","ben vertrokken"],["aankomen","ben aangekomen"],["opstaan","ben opgestaan"]]) + """
<h3>Ayrılabilir fiillerde ge- ortada</h3>
""" + ex("opbellen → opgebeld", "aankomen → aangekomen", "opstaan → opgestaan", "meenemen → meegenomen") + """
<p>Cümlede: <i>Ik heb mijn vriend opgebeld.</i> <i>Ze is gisteren aangekomen.</i></p>""",
    vocab=[("de brief","mektup"),("het boek","kitap"),("de sleutel","anahtar"),("het brood","ekmek"),("de stad","şehir"),("de markt","pazar"),("vroeg","erken"),("laat","geç"),("de hele dag","bütün gün"),("vorige week","geçen hafta"),("vorig jaar","geçen yıl"),("opeens","birden")],
    anki=[("Ik ben naar de markt gegaan.","Pazara gittim."),("Ze is gisteren aangekomen.","O dün geldi (vardı)."),("Ik ben vroeg opgestaan.","Erken kalktım."),("Wij zijn thuis gebleven.","Evde kaldık."),("Ik heb mijn vriend opgebeld.","Arkadaşımı aradım."),("Ik heb een brief geschreven.","Bir mektup yazdım."),("Hij heeft het niet begrepen.","Anlamadı."),("Ik ben ziek geweest.","Hasta oldum.")],
    listen="Haberde zijn ile kurulan geçmiş cümleleri yakalayın",
    speak="1,5 dakika: \"Vorig weekend ...\" ile hafta sonunuzu anlatın",
    homework=[
        dict(t="A. Düzensiz ortaçları yazın", n="", tasks=["eten","drinken","zien","nemen","geven","schrijven","lezen","vinden","beginnen","vergeten"]),
        dict(t="B. hebben mi zijn mi?", n="Boşluğa <i>heb, hebt, heeft, hebben</i> veya <i>ben, bent, is, zijn</i> uygun olanı yazın.", tasks=["Ik ___ naar huis gegaan.","Zij ___ een brief geschreven.","Wij ___ in Utrecht gebleven.","Hij ___ vroeg opgestaan.","Ik ___ mijn collega opgebeld.","Ze ___ gisteren aangekomen."]),
        dict(t="C. Tam cümle kurun", n="Geçmiş zamanda (perfectum) yazın.", tasks=["gisteren / ik / brood / eten","vorige week / wij / naar de stad / gaan","zij / de film / zien (gisteren)","ik / mijn sleutels / vergeten","hij / een boek / lezen (de hele dag)"]),
        dict(t="D. Yan cümle ve geçmiş", n="Parantezdeki fiili doğru kurun.", tasks=["Ik weet dat hij gisteren ... (komen)","Ik ben blij dat je ... (komen)","Ik denk dat zij de brief al ... (schrijven)"]),
        dict(t="E. Haftanın özeti (80 kelime)", n="", tasks=["\"Vorige week ...\" ile başlayın. En az 3 düzensiz ortaç ve 2 zijn fiili kullanın."]),
    ],
)

# ---------------------------------------------------------------- 4
WEEKS[4] = dict(
    title="Modal ve ayrılabilir fiiller, karma test",
    goal="Modal fiillerle doğru cümle kurmak ve 1-4. haftayı toparlamak",
    grammar="""
<h3>Modal fiiller</h3>
""" + table(["","kunnen","moeten","willen","mogen"],[["ik","kan","moet","wil","mag"],["jij / u","kunt","moet","wilt","mag"],["hij / zij","kan","moet","wil","mag"],["wij / zij (çoğul)","kunnen","moeten","willen","mogen"]]) + """
<p><b>Kural:</b> modal ikinci sırada, asıl fiil mastar halinde en sonda. Soruda ters çevrilir: <i>Kunt u dat herhalen? Kun je me helpen?</i> (je ile ters çevrilince <i>kun je</i>, <i>wil je</i>).</p>
""" + ex("Ik moet morgen vroeg werken.", "Mag ik een vraag stellen?") + """
<h3>Modal ile geçmiş</h3>
""" + ex("Ik heb lang moeten wachten.", "Ik heb niet kunnen komen.") + """
<h3>Ayrılabilir fiiller (tekrar)</h3>
""" + ex("opstaan: Ik sta om zeven uur op.", "invullen: Ik vul het formulier in.", "ophalen: Ik haal het pakket morgen op.", "afspreken: Ik spreek morgen met hem af.", "yan cümle: ... dat ik het formulier invul.", "geçmiş: Ik heb het formulier ingevuld.") + """
<p>Bu hafta sonunda 1-4. hafta için karma bir test var. Hangi konuda takıldığınızı bana yazın, sonraki haftaları buna göre ayarlayalım.</p>""",
    vocab=[("kunnen","-ebilmek"),("moeten","-mek zorunda"),("willen","istemek"),("mogen","izinli olmak"),("niet hoeven","gerek yok"),("opstaan","kalkmak"),("invullen","doldurmak"),("ophalen","teslim almak"),("afspreken","sözleşmek, buluşmaya karar vermek"),("meenemen","yanında götürmek"),("terugbellen","geri aramak"),("een vraag stellen","soru sormak")],
    anki=[("Ik moet morgen vroeg opstaan.","Yarın erken kalkmam gerekiyor."),("Kunt u dat herhalen?","Bunu tekrar eder misiniz?"),("Ik wil graag een afspraak maken.","Bir randevu almak istiyorum."),("Mag ik een vraag stellen?","Bir soru sorabilir miyim?"),("Ik heb lang moeten wachten.","Uzun süre beklemek zorunda kaldım."),("Ik haal mijn pakket morgen op.","Paketimi yarın alacağım."),("Ik vul het formulier in.","Formu dolduruyorum."),("Ik spreek morgen met hem af.","Yarın onunla buluşmak üzere sözleşiyorum.")],
    listen="Haftanın tekrarı: önceki haftalarda dinlediğiniz bir kaydı yeniden dinleyin, bu kez kaç şey daha anlıyorsunuz?",
    speak="2 dakika: \"Mijn week\" (geçmiş, plan, bir zorunluluk)",
    homework=[
        dict(t="A. Modal fiillerle cümle kurun", n="Kelimelerden doğru cümleyi yazın.", tasks=["ik / moeten / morgen / werken","kunnen / u / dat herhalen (soru)","willen / wij / vanavond / koken","mogen / ik / een vraag stellen (soru)","Ik weet dat ik morgen (moeten) (werken). → yan cümle yazın"]),
        dict(t="B. Ayrılabilir fiiller", n="", tasks=["opstaan: ben / om zeven uur (ana cümle)","invullen: ik / het formulier (ana cümle)","afspreken: <i>Ik weet dat wij morgen ...</i> (yan cümle)","meenemen: geçmiş zaman, paraplu","ophalen: geçmiş zaman, pakket"]),
        dict(t="C. Karma test: hatayı düzeltin", n="Her cümlede bir hata var. Doğrusunu yazın.", tasks=["Morgen ik ga naar school.","Ik weet niet of hij komt morgen.","Ik heb gisteren gewerkd.","Ik heb naar huis gegaan.","Omdat ik ziek ben, ik blijf thuis.","Ik bel op je morgen.","Wij hebben lang wachten."]),
        dict(t="D. Kayıt", n="Kendi kontrolünüz için.", tasks=["2 dakika \"Mijn week\". Kaydı dinleyip 3 hatanızı not edin."]),
        dict(t="E. Öz değerlendirme (Türkçe yazabilirsiniz)", n="", tasks=["1-4. haftalarda hangi konu en zordu? Hangisi oturdu?"]),
    ],
)

# ---------------------------------------------------------------- 5
WEEKS[5] = dict(
    title="Sağlık: doktor ve eczane",
    goal="Randevu almak, şikayetleri anlatmak, doktoru anlamak",
    grammar="""
<h3>Şikayet anlatmak</h3>
""" + ex("Ik heb hoofdpijn. (hoofdpijn için artikel yok)", "Ik heb pijn in mijn rug.", "Ik heb koorts en ik hoest veel.") + """
<h3>sinds ve per</h3>
<p><i>sinds</i> + şimdiki zaman: ne zamandır süren durum. <i>per</i>: her ... başına.</p>
""" + ex("Ik heb sinds drie dagen koorts.", "Neem deze pillen twee keer per dag.") + """
<h3>Vücut kelimeleri</h3>
""" + table(["","","",""],[["het hoofd (baş)","de keel (boğaz)","de buik (karın)","de rug (sırt)"],["het been (bacak)","de hand (el)","de arm (kol)","de voet (ayak)"]]) + """
<h3>Telefonla randevu</h3>
<p>Kalıp: <i>Ik wil graag een afspraak maken. Wanneer kan ik langskomen? Kunt u ...?</i></p>""",
    vocab=[("de huisarts","pratisyen hekim"),("de apotheek","eczane"),("de afspraak","randevu"),("de pijn","ağrı"),("de koorts","ateş"),("hoesten","öksürmek"),("het recept","reçete"),("de medicijnen","ilaçlar"),("de verwijzing","sevk"),("het ziekenhuis","hastane"),("de zorgverzekering","sağlık sigortası"),("het eigen risico","sigorta muafiyeti (eigen risico)"),("de klachten","şikayetler")],
    anki=[("Ik wil graag een afspraak maken bij de huisarts.","Pratisyen hekimden randevu almak istiyorum."),("Ik heb sinds drie dagen hoofdpijn.","Üç gündür başım ağrıyor."),("Ik heb koorts en ik hoest veel.","Ateşim var ve çok öksürüyorum."),("Wanneer kan ik langskomen?","Ne zaman uğrayabilirim?"),("Ik moet deze medicijnen twee keer per dag innemen.","Bu ilaçları günde iki kez almam gerekiyor."),("Kunt u mij een verwijzing geven?","Bana bir sevk verebilir misiniz?"),("Ik ben allergisch voor stof.","Toza alerjim var."),("Mijn afspraak is verzet naar donderdag.","Randevum perşembeye ertelendi.")],
    extra_title="Diyalog: telefonla randevu",
    dialog=[("Assistent","Huisartsenpraktijk De Linde, goedemorgen.","Aile hekimliği, günaydın."),("Patiënt","Goedemorgen, ik wil graag een afspraak maken. Ik heb sinds drie dagen koorts en ik hoest veel.","Günaydın, randevu almak istiyorum. Üç gündür ateşim var ve çok öksürüyorum."),("Assistent","Kunt u donderdag om half tien komen?","Perşembe 9.30'da gelebilir misiniz?"),("Patiënt","Ja, dat is goed.","Evet, uygun."),("Assistent","Neemt u alstublieft uw verzekeringspas mee.","Lütfen sigorta kartınızı getirin."),("Patiënt","Dat doe ik. Bedankt!","Getiririm. Teşekkürler!"),("Assistent","Tot donderdag.","Perşembe görüşürüz.")],
    listen="Gezondheid temalı kısa bir Hollandaca video veya podcast (örneğin huisarts bilgilendirmesi)",
    speak="1,5 dakika: Telefonda randevu alma rolünü tek başınıza oynayın (iki rol de sizsiniz)",
    homework=[
        dict(t="A. Türkçeden Hollandacaya", n="", tasks=["Bir randevu almak istiyorum.","Üç gündür başım ağrıyor.","Ateşim var.","Ne zaman uğrayabilirim?","Bu ilacı günde iki kez almam gerekiyor."]),
        dict(t="B. Diyalog soruları", n="Diyaloğu okuyun, Hollandaca kısa cevap yazın.", tasks=["Waarom belt de patiënt?","Wanneer is de afspraak?","Wat moet de patiënt meenemen?"]),
        dict(t="C. Geçmiş zaman", n="", tasks=["Anlatın (Hollandaca): Geçen hafta doktora gittim. Uzun süre beklemem gerekti. İlaç aldım."]),
        dict(t="D. Yazma (40-50 kelime)", n="", tasks=["Doktor muayenehanesine e-posta yazın: randevunuzu perşembeden cumaya ertelemek istiyorsunuz."]),
        dict(t="E. Kayıt", n="Kendi kontrolünüz için.", tasks=["1,5 dakika: telefonda randevu alma diyaloğu, her iki rol."]),
    ],
)

# ---------------------------------------------------------------- 6
WEEKS[6] = dict(
    title="İş hayatı",
    goal="İşyerinde basit konuşmalar: hastalık, izin, toplantı, çalışma saatleri",
    grammar="""
<h3>u mu je mi?</h3>
<p><b>u</b>: resmi (işveren, yabancı, memur). <b>je</b>: samimi (iş arkadaşı, arkadaş). Fiil: <i>u kunt</i> / <i>je kunt</i> (ters: <i>kun je</i>).</p>
""" + table(["Resmi","Samimi"],[["Kunt u mij het rooster sturen?","Kun je me het rooster sturen?"],["Heeft u even tijd?","Heb je even tijd?"],["Waar woont u?","Waar woon je?"]]) + """
<h3>Çalışma saatleri</h3>
""" + ex("Ik werk van maandag tot en met donderdag.", "De vergadering begint om negen uur.") + """
<h3>Kendini hasta bildirmek</h3>
<p>Dönüşlü fiil: <i>zich ziek melden</i>.</p>
""" + ex("Ik meld me ziek.", "Hij meldt zich ziek.") + """
<h3>Neden belirtmek</h3>
""" + ex("Ik ben te laat omdat de trein vertraging had.", "Ik kan niet komen, want ik ben ziek."),
    vocab=[("de werkgever","işveren"),("de collega","iş arkadaşı"),("de leidinggevende","yönetici"),("het contract","sözleşme"),("de vergadering","toplantı"),("het rooster","çalışma çizelgesi"),("zich ziek melden","hastalık bildirmek"),("vrij nemen","izin almak"),("de werktijden","çalışma saatleri"),("de vakantie","tatil"),("te laat","geç"),("de vertraging","gecikme")],
    anki=[("Ik meld me ziek.","Hastalık bildiriyorum."),("Mag ik morgen een dag vrij nemen?","Yarın bir gün izin alabilir miyim?"),("Ik heb een afspraak met mijn leidinggevende.","Yöneticimle bir randevum var."),("De vergadering begint om negen uur.","Toplantı saat dokuzda başlıyor."),("Ik werk van maandag tot en met donderdag.","Pazartesiden perşembeye kadar çalışıyorum."),("Kunt u mij het rooster sturen?","Çizelgeyi bana gönderebilir misiniz?"),("Ik ben te laat omdat de trein vertraging had.","Geç kaldım çünkü trenin gecikmesi vardı."),("Kun je me even helpen?","Bana bir saniye yardım edebilir misin?")],
    extra_title="Diyalog: ziek melden",
    dialog=[("Jij","Goedemorgen, met [naam]. Ik ben ziek en ik kan vandaag niet werken.","Günaydın, ben [isim]. Hastayım ve bugün çalışamam."),("Collega","Dat is vervelend. Heb je koorts?","Üzücü. Ateşin var mı?"),("Jij","Ja, en ik heb hoofdpijn. Ik denk dat ik morgen ook thuisblijf.","Evet, ayrıca başım ağrıyor. Sanırım yarın da evde kalırım."),("Collega","Goed, ik zeg het tegen je leidinggevende. Beterschap!","Tamam, yöneticine söylerim. Geçmiş olsun!"),("Jij","Dank je wel. Tot snel.","Teşekkürler. Görüşürüz.")],
    listen="İş hayatı temalı bir Hollandaca konuşma (NOS veya bir kurum duyurusu)",
    speak="1,5 dakika: İşinizi veya hayalinizdeki işi anlatın (Ik werk ..., Ik wil ...)",
    homework=[
        dict(t="A. Türkçeden Hollandacaya", n="", tasks=["Bugün hasta olduğum için çalışamıyorum.","Yarın bir gün izin alabilir miyim?","Toplantı saat dokuzda başlıyor.","Pazartesiden perşembeye kadar çalışıyorum.","Geç kaldım çünkü tren gecikmeliydi."]),
        dict(t="B. Diyalog soruları", n="Hollandaca kısa cevap verin.", tasks=["Waarom kan de persoon niet werken?","Wat denkt de persoon over morgen?","Wat wenst de collega aan het eind?"]),
        dict(t="C. u / je dönüşümü", n="", tasks=["Resmiden samimiye: Kunt u mij het rooster sturen?","Resmiden samimiye: Heeft u even tijd?","Resmiden samimiye: Ik wil u iets vragen.","Samimiden resmiye: Waar woon je?"]),
        dict(t="D. Kısa mesaj (30-40 kelime)", n="", tasks=["Yöneticinize hastalık bildiren bir mesaj yazın (resmi)."]),
        dict(t="E. Kayıt", n="Kendi kontrolünüz için.", tasks=["1,5 dakika: \"Mijn werk\"."]),
    ],
)

# ---------------------------------------------------------------- 7
WEEKS[7] = dict(
    title="Konut ve belediye",
    goal="Ev, kira, arıza, komşu ve belediye konuşmaları",
    grammar="""
<h3>geen mi niet mi?</h3>
<p><b>geen</b>: <i>een</i> veya artikelsiz isimi olumsuz yapar. <b>niet</b>: geri kalan her şey (fiil, sıfat, belirli isim).</p>
""" + table(["geen","niet"],[["Ik heb geen tijd.","Ik ben niet thuis."],["Hij heeft geen auto.","Wij wonen niet in Amsterdam."],["Er is geen warm water.","Ik vind de buurt niet mooi."]]) + """
<h3>er is / er zijn</h3>
<p>Bir şeyin var olduğunu söylemek için: tekil <i>er is</i>, çoğul <i>er zijn</i>.</p>
""" + ex("Er is een probleem met de verwarming.", "Er zijn twee slaapkamers.") + """
<h3>Resmi talep kalıbı</h3>
""" + ex("Kunt u dit zo snel mogelijk repareren?", "Wanneer kunt u langskomen?"),
    vocab=[("de huur","kira"),("de huurder","kiracı"),("de verhuurder","ev sahibi"),("de woning","konut"),("de buurman","komşu"),("de buurt","mahalle"),("de gemeente","belediye"),("zich inschrijven","kayıt olmak"),("kapot","bozuk"),("de verwarming","ısıtma"),("repareren","tamir etmek"),("het lawaai","gürültü"),("de verhuizing","taşınma")],
    anki=[("Ik huur een appartement in Utrecht.","Utrecht'te bir daire kiralıyorum."),("De verwarming is kapot.","Kalorifer bozuk."),("Kunt u dit zo snel mogelijk repareren?","Bunu mümkün olan en kısa sürede tamir edebilir misiniz?"),("Ik betaal de huur elke maand op de eerste.","Kirayı her ayın birinde ödüyorum."),("Ik wil mij inschrijven bij de gemeente.","Belediyeye kayıt olmak istiyorum."),("Mijn buurman maakt veel lawaai.","Komşum çok gürültü yapıyor."),("Er is geen warm water.","Sıcak su yok."),("Wanneer kunt u langskomen om het te bekijken?","Bakmak için ne zaman uğrayabilirsiniz?")],
    listen="Konut veya belediye ile ilgili bir kısa Hollandaca bilgilendirme videosu",
    speak="2 dakika: Evinizi ve mahallenizi anlatın (Er is ..., Er zijn ...)",
    homework=[
        dict(t="A. Türkçeden Hollandacaya", n="", tasks=["Utrecht'te bir daire kiralıyorum.","Kalorifer bozuk.","Bunu mümkün olan en kısa sürede tamir edebilir misiniz?","Belediyeye kayıt olmak istiyorum.","Komşum çok gürültü yapıyor."]),
        dict(t="B. geen mi niet mi?", n="Boşluğa <i>geen</i> veya <i>niet</i> yazın.", tasks=["Ik heb ___ tijd.","Ik ben ___ thuis.","Hij heeft ___ auto.","Wij wonen ___ in Amsterdam.","Er is ___ warm water.","Ik vind de buurt ___ mooi."]),
        dict(t="C. Evi anlatın", n="", tasks=["<i>Er is ...</i> ve <i>Er zijn ...</i> ile 4 cümle yazın."]),
        dict(t="D. Resmi e-posta (60-80 kelime)", n="", tasks=["Ev sahibine yazın: kalorifer bozuk. Kullanın: <i>Geachte ..., Ik schrijf u omdat ..., Kunt u ..., Alvast bedankt, Met vriendelijke groet</i>."]),
        dict(t="E. Kayıt", n="Kendi kontrolünüz için.", tasks=["2 dakika: \"Mijn huis en mijn buurt\"."]),
    ],
)

# ---------------------------------------------------------------- 8
WEEKS[8] = dict(
    title="Ulaşım ve alışveriş",
    goal="Saat, fiyat, bilet, kasa konuşmaları",
    grammar="""
<h3>Saati söylemek</h3>
<p><b>Dikkat:</b> <i>half vier</i> = 3:30 (dörde yarım kala). Türkçedeki \"dört buçuk\" değil.</p>
""" + table(["Saat","Hollandaca"],[["3:10","tien over drie"],["3:15","kwart over drie"],["3:25","vijf voor half vier"],["3:30","half vier"],["3:35","vijf over half vier"],["3:45","kwart voor vier"],["3:50","tien voor vier"]]) + """
<h3>Fiyat</h3>
""" + ex("€ 2,50 = twee euro vijftig", "€ 0,75 = vijfenzeventig cent", "€ 12,99 = twaalf euro negenennegentig") + """
<p>Hollandacada birler önce söylenir: 25 = <i>vijfentwintig</i> (beş ve yirmi).</p>
<h3>Kullanışlı kalıplar</h3>
""" + ex("Hoe laat vertrekt de volgende trein?", "Van welk spoor vertrekt hij?", "Kan ik met de pinpas betalen?"),
    vocab=[("de trein","tren"),("de bus","otobüs"),("het station","istasyon"),("het spoor","peron"),("overstappen","aktarma yapmak"),("de enkele reis","tek yön bilet"),("de retour","gidiş-dönüş bilet"),("vertrekken","kalkmak"),("aankomen","varmak"),("de kassa","kasa"),("de bon","fiş"),("pinnen","kartla ödemek"),("contant","nakit"),("de maat","beden")],
    anki=[("Hoe laat vertrekt de volgende trein naar Amsterdam?","Amsterdam'a bir sonraki tren kaçta kalkıyor?"),("Van welk spoor vertrekt de trein?","Tren hangi perondan kalkıyor?"),("Ik moet in Utrecht overstappen.","Utrecht'te aktarma yapmam gerekiyor."),("Een enkele reis naar Rotterdam, alstublieft.","Rotterdam'a bir tek yön bilet lütfen."),("Kan ik met de pinpas betalen?","Banka kartıyla ödeyebilir miyim?"),("Ik zoek melk. Waar staat die?","Süt arıyorum. Nerede?"),("Heeft u ook een kleinere maat?","Daha küçük bedeni var mı?"),("Ik heb mijn bon verloren.","Fişimi kaybettim.")],
    listen="Bir tren veya istasyon anonsu (NS duyuruları), saatleri not edin",
    speak="1 dakika: \"Mijn dag\" (Ik sta om ... op, Ik ga om ... naar mijn werk)",
    homework=[
        dict(t="A. Saati yazın", n="Hollandaca olarak yazın (rakam değil).", tasks=["7:15","8:30","9:45","10:10","11:25","12:50"]),
        dict(t="B. Fiyatı yazın", n="", tasks=["€ 2,50","€ 12,99","€ 0,75","€ 19,95"]),
        dict(t="C. Türkçeden Hollandacaya", n="", tasks=["Bir sonraki tren saat kaçta kalkıyor?","Utrecht'te aktarma yapmam gerekiyor.","Rotterdam'a bir gidiş bileti lütfen.","Banka kartıyla ödeyebilir miyim?","Fişimi kaybettim."]),
        dict(t="D. Kasada diyalog", n="", tasks=["6-8 satırlık bir kasa diyaloğu yazın (selamlama, fiyat, ödeme, teşekkür)."]),
        dict(t="E. Kayıt", n="Kendi kontrolünüz için.", tasks=["1 dakika: \"Mijn dag\" ve saatler."]),
    ],
)

# ---------------------------------------------------------------- 9
WEEKS[9] = dict(
    title="Yazma I: e-posta ve mesaj",
    goal="Resmi ve samimi kısa metin yazmak",
    grammar="""
<h3>E-posta iskeleti</h3>
<ol><li><b>Hitap:</b> Geachte heer/mevrouw, (resmi), Hoi Anna, (samimi)</li><li><b>Neden yazıyorsunuz:</b> Ik schrijf u omdat ...</li><li><b>Asıl istek:</b> Kunt u ...? Ik wil graag ...</li><li><b>Kapanış:</b> Alvast bedankt. Met vriendelijke groet, (resmi) / Groetjes, (samimi)</li></ol>
<h3>Örnek resmi e-posta</h3>
""" + ex("Geachte heer/mevrouw,", "", "Ik schrijf u omdat ik mijn afspraak van dinsdag wil verzetten.", "Ik ben die dag ziek. Kunt u mij laten weten of donderdag mogelijk is?", "", "Alvast bedankt voor uw hulp.", "", "Met vriendelijke groet,", "[naam]") + """
<h3>Örnek samimi mesaj</h3>
""" + ex("Hoi Anna,", "Bedankt voor je uitnodiging! Ik kom graag. Hoe laat begint het?", "Groetjes, [naam]") + """
<p><b>Kural:</b> resmide <i>u / uw</i>, samimide <i>je / jouw</i>. Tek bir metinde ikisini karıştırmayın.</p>""",
    vocab=[("de aanhef","hitap"),("de afsluiting","kapanış"),("geachte","sayın"),("de reactie","yanıt"),("de bijlage","ek"),("verzetten","ertelemek, değiştirmek"),("laten weten","haber vermek"),("alvast","şimdiden"),("het onderwerp","konu"),("de uitnodiging","davet"),("de bestelling","sipariş"),("ontvangen","almak")],
    anki=[("Geachte heer/mevrouw,","Sayın Bay/Bayan,"),("Ik schrijf u omdat ik een vraag heb.","Size bir sorum olduğu için yazıyorum."),("Ik wil graag mijn afspraak verzetten.","Randevumu değiştirmek istiyorum."),("Kunt u mij laten weten of dat mogelijk is?","Bunun mümkün olup olmadığını bana bildirebilir misiniz?"),("Alvast bedankt voor uw hulp.","Yardımınız için şimdiden teşekkürler."),("Met vriendelijke groet,","Saygılarımla,"),("Hoi Anna, hoe gaat het met je?","Merhaba Anna, nasılsın?"),("Ik hoor graag van je.","Senden haber bekliyorum.")],
    listen="Bir sesli mesaj veya kısa konuşmayı dinleyip içinden bir e-posta yazılsa ne olurdu diye düşünün",
    speak="1 dakika: Yazdığınız e-postalardan birini sesli okuyun",
    homework=[
        dict(t="A. Resmiye çevirin", n="", tasks=["Hoi Anna, kun je me helpen?","Ik hoor graag van je.","Tot ziens!","Groetjes, Mehmet"]),
        dict(t="B. Resmi e-posta 1 (60-80 kelime)", n="", tasks=["Kursa veya bir kuruma yazın: randevunuzu değiştirmek istiyorsunuz."]),
        dict(t="C. Resmi e-posta 2 (60-80 kelime)", n="", tasks=["Geçen hafta bir mont sipariş ettiniz ama paket gelmedi. Mağazaya yazın."]),
        dict(t="D. Samimi mesaj (40-50 kelime)", n="", tasks=["Bir arkadaşınızı cumartesi akşamı yemeğe davet edin."]),
        dict(t="E. Kendi kontrolünüz", n="Göndermeden önce bakın.", tasks=["Hitap ve kapanış doğru mu? u/je karışmadı mı? Yan cümlelerde fiil sonda mı? Kısa bir cümleyle yaptığınız en sık hatayı yazın."]),
    ],
)

# ---------------------------------------------------------------- 10
WEEKS[10] = dict(
    title="Yazma II: formlar ve resmi mektuplar",
    goal="Resmi mektupları okuyup anlamak, formları doldurmak",
    grammar="""
<h3>Resmi mektuplarda sık görülen kalıplar</h3>
""" + table(["Kalıp","Anlam"],[["U moet ... sturen.","... göndermeniz gerekiyor."],["U ontvangt binnen twee weken bericht.","İki hafta içinde haber alacaksınız."],["vóór 1 maart","1 Mart'tan önce"],["uiterlijk 15 januari","en geç 15 Ocak"],["In de bijlage vindt u ...","Ekte ... bulursunuz."],["Wij hebben uw aanvraag ontvangen.","Başvurunuzu aldık."]]) + """
<h3>Tarihi okumak</h3>
""" + ex("03-02-2027 → drie februari tweeduizend zevenentwintig") + """
<p>Kurumlar: <b>de gemeente</b> (belediye), <b>DUO</b>, <b>IND</b>, <b>de Belastingdienst</b> (vergi dairesi). Sınav ve başvuru koşullarını mutlaka kurumun kendi sitesinden doğrulayın.</p>""",
    vocab=[("het formulier","form"),("invullen","doldurmak"),("ondertekenen","imzalamak"),("de handtekening","imza"),("de geboortedatum","doğum tarihi"),("de woonplaats","ikamet edilen yer"),("de aanvraag","başvuru"),("indienen","sunmak, başvurmak"),("binnen","içinde"),("uiterlijk","en geç"),("het bezwaar","itiraz"),("het besluit","karar")],
    anki=[("Wat is uw geboortedatum?","Doğum tarihiniz nedir?"),("Vul uw naam en adres in.","Adınızı ve adresinizi doldurun."),("U moet het formulier ondertekenen.","Formu imzalamanız gerekiyor."),("Stuur het formulier vóór 1 maart terug.","Formu 1 Mart'tan önce geri gönderin."),("Ik heb mijn aanvraag online ingediend.","Başvurumu internetten yaptım."),("U ontvangt binnen twee weken bericht.","İki hafta içinde haber alacaksınız."),("In de bijlage vindt u mijn contract.","Ekte sözleşmemi bulursunuz."),("Ik wil bezwaar maken tegen dit besluit.","Bu karara itiraz etmek istiyorum.")],
    extra_title="Okuma: örnek resmi mektup",
    letter="""Gemeente Voorbeeldstad
Betreft: uw aanvraag

Geachte heer/mevrouw,

Wij hebben uw aanvraag voor een parkeervergunning ontvangen. U moet nog een kopie van uw rijbewijs sturen. Stuur dit uiterlijk 15 januari naar ons. Daarna ontvangt u binnen vier weken bericht.

Met vriendelijke groet,
Gemeente Voorbeeldstad""",
    listen="Bir kurumun telefon menüsü veya bilgilendirme mesajı (varsa)",
    speak="1 dakika: Bir mektubun içeriğini kendi kelimelerinizle sesli özetleyin",
    homework=[
        dict(t="A. Mektup soruları", n="Hollandaca kısa cevap verin.", tasks=["Wat heeft de gemeente ontvangen?","Wat moet u nog sturen?","Voor wanneer moet u dat sturen?","Wanneer ontvangt u bericht?"]),
        dict(t="B. Formu doldurun", n="Kendi bilgilerinizi değil, uydurma bilgiler kullanın.", tasks=["Uydurma bilgiyle yazın: naam, geboortedatum, adres, postcode, woonplaats, telefoonnummer, e-mailadres.","Tarihi yazıyla yazın: 03-02-2027","Tarihi yazıyla yazın: 12-11-2026"]),
        dict(t="C. Türkçeden Hollandacaya", n="", tasks=["Formu doldurun ve imzalayın.","Başvurumu internetten yaptım.","İki hafta içinde haber alacaksınız.","Bu karara itiraz etmek istiyorum.","Formu 1 Mart'tan önce geri gönderin."]),
        dict(t="D. E-posta (60-80 kelime)", n="", tasks=["Başvurunuzun durumunu soran resmi bir e-posta yazın."]),
    ],
)

# ---------------------------------------------------------------- 11
WEEKS[11] = dict(
    title="Konuşma I: geçmişi anlatmak",
    goal="Hikaye anlatmak: olaylar (perfectum) ve durum (was, had, kon)",
    grammar="""
<h3>Imperfectum: sık kullanılan fiiller</h3>
<p>Sözlü anlatımda olaylar çoğunlukla <i>perfectum</i> ile, durum ve zorunluluklar kısa <i>imperfectum</i> ile anlatılır.</p>
""" + table(["Mastar","ik / hij","wij / zij"],[["zijn","was","waren"],["hebben","had","hadden"],["kunnen","kon","konden"],["willen","wilde","wilden"],["moeten","moest","moesten"],["gaan","ging","gingen"],["komen","kwam","kwamen"]]) + """
<h3>Düzenli fiillerde imperfectum</h3>
<p>kök + <b>-te / -de</b> ('t kofschip yine geçerli): werken → werkte, wonen → woonde.</p>
""" + ex("Ik was moe, dus ik ging naar bed.", "Ik had geen tijd.", "Toen ik aankwam, was het al laat.") + """
<h3>Hikaye bağlayıcıları</h3>
<p><i>eerst, toen, daarna, later, uiteindelijk</i>: bunlardan biri cümleyi açarsa fiil ikinci sıraya gelir.</p>
""" + ex("Eerst ben ik naar de markt gegaan. Daarna heb ik koffie gedronken."),
    vocab=[("vroeger","eskiden"),("toen","o zaman / ... -dığında"),("later","daha sonra"),("eindelijk","nihayet"),("uiteindelijk","sonunda"),("plotseling","aniden"),("druk","kalabalık, yoğun"),("rustig","sakin"),("het weer","hava"),("de herinnering","anı"),("vorige zomer","geçen yaz"),("op een dag","bir gün")],
    anki=[("Vroeger woonde ik in een klein huis.","Eskiden küçük bir evde yaşıyordum."),("Ik was moe, dus ik ging naar bed.","Yorgundum, bu yüzden yatmaya gittim."),("Ik had geen tijd.","Vaktim yoktu."),("Ik kon niet komen omdat ik moest werken.","Çalışmam gerektiği için gelemedim."),("Het was druk op straat.","Sokak kalabalıktı."),("Toen ik aankwam, was het al laat.","Vardığımda çoktan geç olmuştu."),("Wij wilden naar het strand gaan, maar het regende.","Plaja gitmek istedik ama yağmur yağıyordu."),("Gisteren was ik bij de huisarts.","Dün doktordaydım.")],
    listen="Bir kişinin geçmişten bir şey anlattığı kısa konuşma; was/had/kon kalıplarını yakalayın",
    speak="2 dakika: \"Vertel over een belangrijke dag in het verleden\" (eerst, toen, daarna, uiteindelijk)",
    homework=[
        dict(t="A. Imperfectum tamamlayın", n="", tasks=["Gisteren ___ ik moe. (zijn)","Wij ___ geen tijd. (hebben)","Ik ___ niet komen omdat ik moest werken. (kunnen)","Zij ___ naar het strand gaan. (willen)","Ik ___ vroeg naar huis. (gaan)","Hij ___ om vijf uur thuis. (komen)"]),
        dict(t="B. Hikaye yazın (5 cümle)", n="", tasks=["Bir gün gezisini anlatın. <i>Eerst ..., toen ..., daarna ..., later ..., uiteindelijk ...</i> kullanın. Olaylar perfectum, durumlar was/had ile."]),
        dict(t="C. Türkçeden Hollandacaya", n="", tasks=["Yorgundum bu yüzden yatmaya gittim.","Vaktim yoktu.","Çalışmam gerektiği için gelemedim.","Hava çok güzeldi."]),
        dict(t="D. Kayıt", n="Kendi kontrolünüz için.", tasks=["2 dakika: Geçmişten önemli bir gün. Kaydı dinleyip 3 hatanızı not edin."]),
    ],
)

# ---------------------------------------------------------------- 12
WEEKS[12] = dict(
    title="Konuşma II: fikir, karşılaştırma, plan",
    goal="Fikir söylemek, iki şeyi karşılaştırmak, gelecek planı anlatmak",
    grammar="""
<h3>Fikir bildirmek</h3>
""" + ex("Volgens mij is dat een goed idee.", "Ik vind dat de bus te duur is.", "Ik ben het met je eens.", "Ik ben het er niet mee eens.", "Dat hangt ervan af.") + """
<h3>Karşılaştırma: sıfat + er + dan</h3>
""" + table(["Düz","Karşılaştırma","Not"],[["snel","sneller","De trein is sneller dan de bus."],["duur","duurder",""],["goedkoop","goedkoper",""],["groot","groter",""],["goed","beter","düzensiz"],["veel","meer","düzensiz"],["graag","liever","Ik blijf liever thuis."]]) + """
<h3>Gelecek</h3>
<p>Gelecek için <i>gaan + mastar</i> veya şimdiki zaman + zaman zarfı.</p>
""" + ex("Ik ga volgend jaar mijn examen doen.", "Volgende week reis ik naar Utrecht."),
    vocab=[("de mening","fikir"),("volgens mij","bence"),("het eens zijn","aynı fikirde olmak"),("het oneens zijn","aynı fikirde olmamak"),("het hangt ervan af","duruma bağlı"),("sneller","daha hızlı"),("goedkoper","daha ucuz"),("beter","daha iyi"),("liever","tercihen"),("het liefst","en çok"),("het plan","plan"),("volgend jaar","gelecek yıl")],
    anki=[("Volgens mij is dat een goed idee.","Bence bu iyi bir fikir."),("Ik vind dat de bus te duur is.","Bence otobüs çok pahalı."),("Ik ben het met je eens.","Seninle aynı fikirdeyim."),("Ik ben het er niet mee eens.","Buna katılmıyorum."),("Dat hangt ervan af.","Duruma bağlı."),("De trein is sneller dan de bus.","Tren otobüsten daha hızlı."),("Ik ga volgend jaar mijn examen doen.","Gelecek yıl sınavıma gireceğim."),("Ik blijf liever thuis.","Evde kalmayı tercih ederim.")],
    listen="İki kişinin fikir tartıştığı bir konuşma veya kısa bir röportaj",
    speak="2 dakika: Hollanda'da bisiklet mi toplu taşıma mı? (fikir, karşılaştırma, neden)",
    homework=[
        dict(t="A. Fikrinizi yazın", n="<i>Ik vind dat ..., omdat ...</i> kalıbıyla.", tasks=["openbaar vervoer","Nederlands leren","het weer in Nederland"]),
        dict(t="B. Karşılaştırın", n="", tasks=["trein / bus","fiets / auto","huis / appartement"]),
        dict(t="C. Geleceğe dair plan", n="", tasks=["<i>Wat ga je volgend jaar doen?</i> sorusuna 5 cümleyle <i>gaan</i> kullanarak cevap verin."]),
        dict(t="D. Türkçeden Hollandacaya", n="", tasks=["Bence bu iyi bir fikir.","Seninle aynı fikirdeyim.","Buna katılmıyorum.","Duruma bağlı.","Evde kalmayı tercih ederim."]),
        dict(t="E. Kayıt", n="Kendi kontrolünüz için.", tasks=["2 dakika: gelecek yıl için planlarınız ve bir fikriniz."]),
    ],
)

# ---------------------------------------------------------------- 13
WEEKS[13] = dict(
    title="Sınav çalışması: okuma ve dinleme",
    goal="Resmi örnek sınavlarla okuma ve dinleme sürelerini alıştırmak",
    grammar="""
<h3>Strateji</h3>
<ul><li><b>Önce soruları okuyun</b>, sonra metne bakın. Anahtar kelimeleri işaretleyin.</li>
<li>Her kelimeyi çevirmeye çalışmayın. Cevap genelde bir cümlede yatar.</li>
<li>Dinlemede cevabı ilk dinlemede işaretleyin, ikincide kontrol edin (kaç kez dinleneceği sınava göre değişir).</li>
<li>Şaşırtıcı seçenekler: metinde geçen kelime her zaman doğru cevap demek değildir.</li>
<li>Bilmediğiniz kelimeyi bir kenara yazın, sonra Anki'ye ekleyin.</li></ul>
<h3>Bu hafta</h3>
<p>Sınavın güncel formatı, süreleri ve resmi örnekleri için <b>DUO</b> ve <b>Staatsexamens NT2</b> sitelerindeki resmi materyali kullanın. Süre tutarak çözün, sonuçlarınızı aşağıdaki ödevde bana yazın.</p>""",
    vocab=[("de tekst","metin"),("de vraag","soru"),("het antwoord","cevap"),("juist","doğru"),("onjuist","yanlış"),("de alinea","paragraf"),("de opdracht","görev"),("kloppen","doğru olmak"),("bedoelen","kastetmek"),("de bedoeling","amaç"),("de uitleg","açıklama"),("bijvoorbeeld","örneğin")],
    anki=[("Wat bedoelt de schrijver?","Yazar ne demek istiyor?"),("Kunt u iets langzamer praten?","Biraz daha yavaş konuşabilir misiniz?"),("Ik heb het niet goed verstaan.","Tam anlayamadım (duyamadım)."),("Wat betekent dit woord?","Bu kelime ne demek?"),("Kunt u dat spellen?","Bunu harf harf söyleyebilir misiniz?"),("Volgens de tekst is het zo.","Metne göre öyle."),("Dat klopt.","Doğru."),("Ik ben er niet zeker van.","Emin değilim.")],
    listen="Bir resmi dinleme örneği (süre tutarak) veya NOS haberi",
    speak="1 dakika: Okuduğunuz bir metni kendi kelimelerinizle özetleyin",
    homework=[
        dict(t="A. Sonuçlar", n="Resmi örnek materyalden bir okuma ve bir dinleme bölümü çözün (süre tutarak).", tasks=["Okuma: kaç soru, kaç doğru, kaç dakika sürdü?","Dinleme: kaç soru, kaç doğru?"]),
        dict(t="B. Hata analizi", n="Yanlış yaptığınız 3 soru için: nedeni ne? (kelime, dikkat, hız, gramer)", tasks=["Yanlış 1","Yanlış 2","Yanlış 3"]),
        dict(t="C. Bilmediğiniz kelimeler", n="", tasks=["10 yeni kelimeyi çevirileriyle yazın."]),
        dict(t="D. Özet", n="", tasks=["NOS Nieuws in Gewone Taal'dan bir haberi dinleyin, Hollandaca 3-4 cümleyle özetleyin."]),
    ],
)

# ---------------------------------------------------------------- 14
WEEKS[14] = dict(
    title="Sınav çalışması: yazma ve konuşma",
    goal="Yazma ve konuşma bölümlerinde süre ve yapı rahatlığı",
    grammar="""
<h3>Yazma</h3>
<ul><li>Hitap, neden, istek, kapanış: dört parça.</li><li>Kısa ve doğru cümleler uzun ama hatalı cümlelerden iyidir.</li><li>Yazdıktan sonra: fiil yerleri, ortaçlar, u/je.</li></ul>
<h3>Konuşma</h3>
<ul><li>Kısa ama tam cümleyle cevap verin: <i>Ik woon in ...</i></li><li>Bir bağlayıcı ekleyin: <i>omdat, maar, want</i></li><li>Takılırsanız: <i>Kunt u dat herhalen? Hoe zeg je ... in het Nederlands?</i></li></ul>""",
    vocab=[("de uitleg","açıklama"),("de reactie","tepki, yanıt"),("beginnen","başlamak"),("afsluiten","bitirmek"),("het begin","başlangıç"),("het einde","son"),("spijt","pişman, üzgün"),("jammer","yazık"),("een momentje","bir dakika"),("even denken","bir düşüneyim"),("dat is waar","bu doğru"),("ik twijfel","tereddüt ediyorum")],
    anki=[("Ik wil u graag iets vragen.","Size bir şey sormak istiyorum."),("Bedankt voor uw snelle reactie.","Hızlı yanıtınız için teşekkürler."),("Ik zou graag een afspraak willen maken.","Bir randevu almak isterdim."),("Het spijt me dat ik te laat ben.","Geç kaldığım için üzgünüm."),("Mag ik u iets vragen?","Size bir şey sorabilir miyim?"),("Heeft u even tijd?","Biraz vaktiniz var mı?"),("Dat is jammer.","Yazık, üzücü."),("Ik leg het even uit.","Kısaca açıklayayım.")],
    listen="Bir röportaj dinleyip soruları sizin cevaplayacağınız gibi içinizden yanıtlayın",
    speak="Aşağıdaki 5 soruyu 30-45 saniyede cevaplayın",
    homework=[
        dict(t="A. Yazma görevleri", n="", tasks=["Resmi e-posta (80 kelime): Komşunuzun gürültüsü hakkında ev sahibine yazın.","Samimi mesaj (50 kelime): Bir arkadaşınıza teşekkür edin ve cumartesi için plan önerin.","Kısa betimleme (5 cümle): Normal bir gününüzü anlatın."]),
        dict(t="B. Konuşma soruları (kayıt)", n="Her biri için 30-45 saniye kaydedin.", tasks=["Stel jezelf voor.","Wat doe je op een vrije dag?","Vertel over een leuke dag in het verleden.","Wat vind je van het weer in Nederland?","Wat ga je volgend weekend doen?"]),
        dict(t="C. Kayıtları dinleyin", n="", tasks=["Dinlerken fark ettiğiniz 3 hatayı yazın."]),
    ],
)

# ---------------------------------------------------------------- 15
WEEKS[15] = dict(
    title="Deneme sınavı 1",
    goal="Tüm bölümleri tek oturumda süreli çözmek, zayıf noktaları bulmak",
    grammar="""
<h3>Nasıl yapılır?</h3>
<ul><li>Resmi örnek sınavı (tüm bölümler) sessiz bir yerde, gerçek süreyle çözün.</li><li>Sonra hataları sınıflandırın: <b>kelime</b>, <b>gramer</b>, <b>dikkat</b>, <b>hız</b>.</li><li>Her hata için bir Anki kartı yapın.</li></ul>
<h3>Hatalar için kart formatı</h3>
""" + ex("Ön yüz: yanlış yaptığınız kalıbın Türkçesi", "Arka yüz: doğru Hollandaca cümle") + """
<p>Sonuçlarınızı ve yazma metninizi ödevde gönderin, hataları birlikte inceleriz.</p>""",
    vocab=[("de score","puan"),("de fout","hata"),("de herhaling","tekrar"),("de toets","test"),("het examen","sınav"),("de pauze","mola"),("goed","iyi, doğru"),("fout","yanlış"),("de zwakte","zayıf yön"),("de sterke kant","güçlü yön"),("verbeteren","geliştirmek"),("oefenen","alıştırma yapmak")],
    anki=[("Daarom ben ik naar de huisarts gegaan.","Bu yüzden doktora gittim."),("Eerst heb ik gewacht, daarna ben ik naar huis gegaan.","Önce bekledim, sonra eve gittim."),("Ten slotte wil ik u bedanken.","Son olarak size teşekkür etmek isterim."),("Ik heb veel fouten gemaakt.","Çok hata yaptım."),("Ik moet meer oefenen.","Daha çok alıştırma yapmam gerekiyor."),("Het examen begint om negen uur.","Sınav dokuzda başlıyor."),("Ik heb dit niet begrepen.","Bunu anlamadım."),("Kunt u dat uitleggen?","Bunu açıklayabilir misiniz?")],
    listen="Dinleme bölümünde yanlış yaptığınız kısımları yeniden dinleyin ve transkript ile karşılaştırın",
    speak="Sınavın konuşma bölümünü gerçek koşullarda yeniden kaydedin",
    homework=[
        dict(t="A. Sonuçlar", n="", tasks=["Okuma: kaç doğru / toplam, süre?","Dinleme: kaç doğru / toplam?","Yazma: metninizi buraya yapıştırın.","Konuşma: hangi sorularda zorlandınız?"]),
        dict(t="B. Hata analizi", n="", tasks=["En sık 5 hatanız nedir?","Hatalarınızın çoğu hangi kuraldan geliyor?"]),
        dict(t="C. Hatalardan kartlar", n="", tasks=["Hatalarınızdan 10 yeni Anki kartı yazın (Hollandaca cümle + Türkçe)."]),
        dict(t="D. 16. hafta planı", n="", tasks=["Son hafta için en çok vakit ayıracağınız 3 konuyu yazın."]),
    ],
)

# ---------------------------------------------------------------- 16
WEEKS[16] = dict(
    title="Deneme sınavı 2 ve son tekrar",
    goal="İkinci tam deneme, ilerlemeyi görmek, sınava hazır olmak",
    grammar="""
<h3>Bu hafta</h3>
<ul><li>Pazartesi-çarşamba: 2. deneme sınavı (tüm bölümler) ve hata analizi.</li><li>Perşembe-cuma: Anki'deki tüm hata kartları, yazma ve konuşma tekrarı.</li><li>Hafta sonu: dinlenin, son tekrar.</li></ul>
<h3>Sınav günü listesi</h3>
<ul><li>Sınav yeri, saati ve gerekli belgeleri sınavı veren kurumun sitesinden bir gün önce yeniden kontrol edin.</li><li>Yola erken çıkın, ihtiyacınız olan her şeyi bir gece önce hazırlayın.</li><li>Takıldığınız soruyu atlayıp sonra dönün.</li></ul>""",
    vocab=[("het examen","sınav"),("de uitslag","sonuç"),("zenuwachtig","gergin"),("de voorbereiding","hazırlık"),("het legitimatiebewijs","kimlik belgesi"),("de pen","kalem"),("de tijd","zaman"),("klaar","hazır, bitti"),("de pauze","mola"),("succes","başarılar"),("gelukt","başardım"),("rustig","sakin")],
    anki=[("Ik heb een afspraak voor het examen.","Sınav için randevum var."),("Waar moet ik zijn?","Nerede olmam gerekiyor?"),("Mag ik een pen lenen?","Bir kalem ödünç alabilir miyim?"),("Hoeveel tijd heb ik nog?","Ne kadar zamanım kaldı?"),("Ik ben klaar.","Bitirdim."),("Ik heb nog een vraag.","Bir sorum daha var."),("Ik ben een beetje zenuwachtig.","Biraz gerginim."),("Dank u wel, tot ziens.","Teşekkürler, görüşürüz.")],
    listen="Tüm hafta boyunca günlük 20 dakika Hollandaca dinleme",
    speak="Son kayıt: 2 dakika \"Mijn leven in Nederland\"",
    homework=[
        dict(t="A. 2. deneme sonuçları", n="", tasks=["Okuma: kaç doğru / toplam, süre?","Dinleme: kaç doğru / toplam?","Yazma: metninizi buraya yapıştırın.","Konuşma: nasıl geçti?"]),
        dict(t="B. İlerleme", n="", tasks=["1. denemeye göre hangi alanda ilerlediniz, hangisi hâlâ zayıf?"]),
        dict(t="C. Son metin", n="", tasks=["\"Mijn leven in Nederland\" 100 kelime, geçmiş, şimdiki ve gelecek zaman kullanın."]),
        dict(t="D. Son kayıt", n="Kendi kontrolünüz için.", tasks=["2 dakika aynı konuyu kaydedin ve 1. hafta kaydınızla karşılaştırın."]),
    ],
)
