# -*- coding: utf-8 -*-
"""Keys (vaziyatli/klinik) savollarga javoblar."""

keys_blocks = []

def Q(num, scenario):
    keys_blocks.append(("qnum", "%d. %s" % (num, scenario)))

def A(question, answer):
    keys_blocks.append(("question", question))
    keys_blocks.append(("answer", "Javob: " + answer))


Q(1, "Bemor 37 yoshda, uzoq davom etgan yo'tal, kechasi terlash va ozib ketishdan shikoyat qiladi. Balg'am tekshirilganda kislotaga chidamli tayoqchalar aniqlandi.")
A("Qaysi mikroorganizmdan shubhalanasiz?",
  "Mycobacterium tuberculosis (sil tayoqchasi). Uzoq davom etgan yo'tal, tungi terlash, vazn yo'qotish va balg'amda kislotaga chidamli tayoqchalar topilishi o'pka silining klassik belgilaridir.")
A("Qaysi bo'yash usuli ishlatilgan?",
  "Sil-Nelsen (Ziehl-Neelsen) bo'yash usuli. Bu usul mikobakteriyalarning kislota-spirtga chidamli (kislotorezistent) hujayra devorini aniqlashga asoslangan; qo'zg'atuvchi qizil rangda ko'rinadi.")
A("Bu metod mikrobiologiyaning qaysi vazifasiga kiradi?",
  "Diagnostik (mikroskopik diagnostika) vazifasiga. Mikroskopiya yordamida qo'zg'atuvchini tezkor aniqlash kasallikka tashxis qo'yishga xizmat qiladi.")

Q(2, "Laboratoriyada noma'lum bakteriya o'stirildi. U faqat anaerob sharoitda rivojlandi va toksin ishlab chiqardi.")
A("Bu qanday turdagi bakteriya?",
  "Obligat (majburiy) anaerob bakteriya. Kislorod mavjudligida o'lib ketadi, faqat kislorodsiz muhitda o'sadi (masalan, Clostridium turlari).")
A("Qaysi muhitda o'stirilgan bo'lishi mumkin?",
  "Anaerob sharoit yaratuvchi maxsus muhitlarda: Kitt-Tarossi muhiti, tioglikolat muhiti, qonli agar anaerostat (yoki gaz paketli idish) ichida.")
A("Toksin ishlab chiqarish nimani bildiradi?",
  "Bakteriyaning patogenlik (kasallik chaqirish) omiliga ega ekanini bildiradi. Ekzotoksin to'qimalarni shikastlaydi va kasallik klinik belgilarini keltirib chiqaradi.")

Q(3, "Jarrohlikdan keyin bemorda yiringli infeksiya rivojlandi. Antibiotik tanlash uchun sezuvchanlik testi o'tkazildi.")
A("Qaysi test qo'llaniladi?",
  "Antibiotikka sezuvchanlikni aniqlash testi - ko'pincha disk-diffuziya (Kirbi-Bauer) usuli yoki minimal ingibitsiyalovchi konsentratsiyani (MIK) aniqlash usuli.")
A("Bu mikrobiologiyaning qaysi amaliy yo'nalishi?",
  "Klinik (sanoat-davolash) mikrobiologiya, antibiotikoterapiyani to'g'ri tanlashga qaratilgan diagnostik yo'nalish.")
A("Nima uchun bu test muhim?",
  "Samarali antibiotikni aniq tanlashga, antibiotikka chidamlilikning oldini olishga va davolanish natijasini yaxshilashga imkon beradi.")

Q(4, "Talaba bakteriyani elektron mikroskopda ko'rib, kapsula mavjudligini aniqladi.")
A("Kapsulaning patogenlikdagi roli qanday?",
  "Kapsula muhim virulentlik omili: bakteriyani quritish va zararli omillardan himoya qiladi, to'qimaga yopishishni (adgeziya) ta'minlaydi.")
A("Bu qaysi immun mexanizmdan himoya qiladi?",
  "Asosan fagotsitozdan himoya qiladi - leykotsitlar kapsulali bakteriyani yutib, hazm qila olmaydi. Shuningdek komplement tizimi ta'siridan ham qisman saqlaydi.")

Q(5, "Oziq-ovqatdan zaharlanish holatida bemorda toksin aniqlangan, lekin bakteriya topilmagan.")
A("Bu qanday infeksiya turi?",
  "Bu infeksiya emas, balki intoksikatsiya (toksikoz) - oziq-ovqatda oldindan to'plangan tayyor ekzotoksin bilan zaharlanish.")
A("Qaysi mikroorganizmlar bunga sabab bo'lishi mumkin?",
  "Staphylococcus aureus (enterotoksin), Clostridium botulinum (botulotoksin), Bacillus cereus - ular ovqatda toksin to'playdi.")


Q(6, "Bemor gripp bilan kasallangan. Virus tez o'zgarib, har yili yangi shtammlar paydo bo'ladi.")
A("Bu qanday genetik hodisa?",
  "Antigen o'zgaruvchanlik: antigen dreyf (nuqtali mutatsiyalar tufayli kichik o'zgarishlar) va antigen shift (genom segmentlari almashinuvi tufayli keskin o'zgarish).")
A("Nima uchun vaksina har yili yangilanadi?",
  "Virusning sirt antigenlari (gemagglyutinin va neyraminidaza) o'zgargani uchun eski vaksina yangi shtammga ta'sir qilmaydi; shuning uchun vaksina tarkibi har yili yangilanadi.")

Q(7, "Virus faqat tirik hujayrada ko'payadi va o'z RNKsini DNK ga aylantiradi.")
A("Bu qanday virus turi?",
  "Retrovirus (masalan, OIV). RNK genomli viruslar bo'lib, teskari yo'nalishda RNK asosida DNK sintez qiladi.")
A("Qaysi ferment ishtirok etadi?",
  "Teskari transkriptaza (revertaza) fermenti RNK matritsasida DNK hosil qiladi; keyin integraza yordamida DNK xo'jayin genomiga qo'shiladi.")

Q(8, "Bemor organizmida virus uzoq vaqt 'yashirin' holatda saqlanib turadi va immunitet pasayganda faollashadi.")
A("Bu qanday infeksiya?",
  "Latent (yashirin, persistent) infeksiya. Virus nofaol holatda saqlanib, immunitet pasayganda reaktivatsiyaga uchraydi.")
A("Qaysi viruslarga xos?",
  "Gerpesviruslarga: Herpes simplex, Varicella-zoster (uchuq/suvchechak), sitomegalovirus, Epstein-Barr virusi.")

Q(9, "Laboratoriyada virusni aniqlash uchun PZR usuli qo'llanildi.")
A("PZR nimani aniqlaydi?",
  "Polimeraza zanjir reaksiyasi qo'zg'atuvchining nuklein kislotasini (DNK yoki RNK) aniqlaydi - ya'ni virusning genetik materialini.")
A("Bu metodning afzalligi nimada?",
  "Yuqori sezgirlik va o'ziga xoslik, juda kam miqdordagi qo'zg'atuvchini ham aniqlay olishi, tezkorligi va kasallikning erta bosqichida tashxis qo'yish imkoni.")

Q(10, "Virus hujayrani lizisga uchratmasdan chiqadi.")
A("Bu qanday chiqish mexanizmi?",
  "Budlanish (kurtaklanish, budding) - virus hujayra membranasidan o'ralib, uni darhol parchalamasdan asta-sekin chiqadi.")
A("Qaysi viruslarga xos?",
  "Qobiqli (lipoproteid superkapsidli) viruslarga: gripp virusi, OIV, gerpesvirus va boshqalar.")

Q(11, "Bemor organizmida antigen kiritilgandan so'ng 7-10 kun ichida antitelalar hosil bo'ldi.")
A("Bu qaysi immun javob?",
  "Birlamchi (primar) immun javob - antigen bilan birinchi marta uchrashganda yuzaga keladi.")
A("Nima uchun vaqt talab etiladi?",
  "Antigen tanib olinishi, T- va B-limfotsitlarning faollashuvi, B-hujayralarning plazmatik hujayraga differensiatsiyasi va antitana sinteziga vaqt ketadi. Dastlab IgM ishlab chiqariladi.")

Q(12, "Allergik bemorda IgE darajasi oshgan.")
A("Bu qaysi tipdagi gipersensitivlik?",
  "I tip (tez kechadigan, anafilaktik) gipersensitivlik - IgE vositachiligidagi allergik reaksiya.")
A("Qanday hujayralar ishtirok etadi?",
  "Semiz hujayralar (mast hujayralar) va bazofillar; ular IgE bilan bog'lanib, gistamin va boshqa mediatorlarni ajratadi. Eozinofillar ham ishtirok etadi.")

Q(13, "Transplantatsiya qilingan organ rad etildi.")
A("Bu qanday immun mexanizm?",
  "Transplantatsion immunitet (transplantat rad etilishi) - hujayraviy immun javobga asoslangan reaksiya. Donor antigenlari (MHC) begona deb tanib olinadi.")
A("Qaysi hujayralar asosiy rol o'ynaydi?",
  "Asosan T-limfotsitlar: sitotoksik T-hujayralar (CD8+) va T-xelperlar (CD4+); makrofaglar ham ishtirok etadi.")

Q(14, "Bemor OIV bilan kasallangan, CD4 hujayralari kamaygan.")
A("Qaysi immun tizim zararlanadi?",
  "Hujayraviy immunitet zararlanadi - virus CD4+ T-xelper limfotsitlarni nobud qiladi, natijada immun tizimning markaziy boshqaruvi izdan chiqadi.")
A("Qaysi infeksiyalar rivojlanadi?",
  "Opportunistik (shartli-patogen) infeksiyalar: pnevmotsist pnevmoniyasi, kandidoz, sil, sitomegalovirus infeksiyasi, toksoplazmoz, shuningdek Kaposi sarkomasi.")

Q(15, "Vaksinatsiyadan keyin xotira hujayralari hosil bo'ldi.")
A("Bu qaysi immunitet turi?",
  "Sun'iy faol orttirilgan immunitet (vaksinatsiya natijasida shakllanadigan adaptiv immunitet).")
A("Xotira hujayralarining ahamiyati nimada?",
  "Antigen qayta tushganda tez va kuchli (ikkilamchi) immun javobni ta'minlaydi, uzoq muddatli himoyani saqlaydi - kasallikning oldini oladi.")

Q(16, "25 yoshli bemorda terida og'riqli yiringli furunkullar paydo bo'ldi. Jarohatdan olingan surtma Gram usulida bo'yalganda uzum shodasi ko'rinishida joylashgan binafsha kokklar aniqlandi. Bakteriya qonli agarda o'stirilganda oltin rangli koloniyalar hosil qildi.")
A("Qo'zg'atuvchini aniqlang.",
  "Staphylococcus aureus (oltin rangli stafilokokk). Uzum boshi ko'rinishidagi Gram-musbat kokklar va qonli agarda oltin rangli, gemoliz beruvchi koloniyalar shunga ishora qiladi.")
A("Klinik ahamiyati.",
  "S. aureus yiringli kasalliklar (furunkul, abssess, panaritsiy), oziq-ovqat toksikozlari va sepsis qo'zg'atuvchisi; ko'pincha antibiotikka chidamli (MRSA) shtammlar uchraydi.")

Q(17, "Bemor ich ketish, isitma bilan murojaat qildi. Najas ekmasida pushti koloniyalar aniqlandi. Mikroskopiyada Gram-manfiy tayoqchalar aniqlandi.")
A("Qaysi bakteriya ehtimoli yuqori?",
  "Laktozani parchalovchi Gram-manfiy ichak tayoqchasi - Escherichia coli (Endo yoki MakKonki muhitida pushti/qizil koloniya beradi). Diareyaning patogen E. coli shtammlari sababchi bo'lishi mumkin.")

Q(18, "Reanimatsiyada yotgan bemorda sepsis rivojlandi. Gram-manfiy bakteriya aniqlanib, bemorda arterial bosim tushib ketdi.")
A("Qaysi hujayra komponenti sababchi va uning tarkibi qanday?",
  "Endotoksin - Gram-manfiy bakteriya tashqi membranasidagi lipopolisaxarid (LPS). Tarkibi: lipid A (toksiklik qismi), o'zak (yadro) polisaxaridi va O-antigen (yon zanjir).")
A("Klinik ahamiyati.",
  "Lipid A isitma, qon bosimi tushishi, DVS-sindrom va septik (endotoksik) shokni keltirib chiqaradi - bemordagi bosim tushishining sababi.")

Q(19, "Bemorda tana harorati ko'tarilishi, nam yo'tal, auskultatsiyada o'pkada xirillashlar aniqlandi. Bemordan balg'am namunasi olib tekshirilganda kapsulali bakteriya aniqlandi. Bemorda immunitet past va fagotsitoz sust kechmoqda.")
A("Tashxis.",
  "Pnevmoniya, ehtimol Streptococcus pneumoniae (pnevmokokk) qo'zg'atgan - kapsulali, o'pka yallig'lanishining tipik qo'zg'atuvchisi (Klebsiella pneumoniae ham bo'lishi mumkin).")
A("Kapsulaning vazifasi qanday?",
  "Kapsula fagotsitozdan himoya qiladi (antifagotsitar), bu pnevmokokkning asosiy virulentlik omili; shuning uchun immuniteti past bemorda infeksiya og'ir kechadi.")

Q(20, "Bemorda tez-tez ich ketishi, tana haroratining ko'tarilishi, ko'ngil aynishi, qorin og'rig'i kuzatildi. Najas namunasida harakatchan Gram-manfiy bakteriya aniqlanib, flagellalar mavjudligi tasdiqlandi.")
A("Taxminiy qo'zg'atuvchi.",
  "Harakatchan Gram-manfiy ichak tayoqchasi - Salmonella yoki Escherichia coli (peritrix flagellalarga ega). Klinik manzara salmonellyoz/o'tkir gastroenteritga mos.")
A("Flagella vazifasi qanday?",
  "Flagella (xivchin) bakteriyaning harakatlanish organi; xemotaksisni ta'minlaydi, qulay muhitga (oziqa tomon) yo'naladi, shilliq qavatga yetib borishida (patogenlikda) ham rol o'ynaydi.")


Q(21, "Bemorda tez-tez ich ketishi, tana haroratining ko'tarilishi, ko'ngil aynishi, qorin og'rig'i kuzatildi. Najasidan ajratilgan bakteriya laktoza parchalamaydi va rangsiz koloniyalar hosil qiladi.")
A("Tashxis.",
  "Laktoza-manfiy Gram-manfiy bakteriya - Salmonella yoki Shigella. MakKonki/Endo muhitida rangsiz (laktozani parchalamaydigan) koloniya berishi shularga xos. Klinik manzara - dizenteriya yoki salmonellyoz.")
A("Hujayra devori xususiyati.",
  "Gram-manfiy hujayra devori: yupqa peptidoglikan qatlami va tashqi membrana (lipopolisaxarid, LPS). LPS endotoksin sifatida isitma va intoksikatsiyaga sabab bo'ladi.")
A("Klinik ahamiyati.",
  "Bunday bakteriyalar o'tkir ichak infeksiyalari (dizenteriya, salmonellyoz) qo'zg'atuvchisi; dehidratatsiya va intoksikatsiya xavfini tug'diradi, sanitar-epidemiologik ahamiyatga ega.")

Q(22, "O'tkir diareya sindromi: 32 yoshli erkak 38,8 darajada isitma, kuniga 10-12 marta suyuq ich ketish, qorinda spazm bilan murojaat qildi. 2 kun oldin ko'cha ovqatini iste'mol qilgan. Najas mikroskopiyasida ko'p leykotsitlar, Gram-manfiy harakatchan tayoqchalar aniqlandi.")
A("Eng ehtimoliy qo'zg'atuvchilarni sanab bering.",
  "Shigella, Salmonella, Campylobacter jejuni, enteroinvaziv yoki enterotoksigen E. coli. Najasda leykotsitlar bo'lishi invaziv (yallig'lanishli) bakterial diareyaga ishora qiladi.")
A("Qaysi differensial diagnostika o'tkaziladi?",
  "Najasni bakteriologik ekish (MakKonki, Endo, SS-agar), laktoza fermentatsiyasiga qarab ajratish, biokimyoviy va serologik identifikatsiya, antibiotikka sezuvchanlik testi; virusli va parazitar diareyadan farqlash.")

Q(23, "Klinik laboratoriyaga bemor balg'ami keltirilgan. Sizdan sil qo'zg'atuvchisini mikroskopik usulda aniqlash talab etilmoqda.")
A("Mycobacterium tuberculosis ni aniqlash uchun qo'llaniladigan bo'yash usulini ayting.",
  "Sil-Nelsen (Ziehl-Neelsen) kislotaga chidamlilikka asoslangan bo'yash usuli.")
A("Nima sababdan aynan shu usul tanlanishini izohlang.",
  "Mikobakteriyalar hujayra devorida ko'p miqdorda mum (mikolat kislotalar) bo'lgani uchun oddiy bo'yoqlarni qabul qilmaydi va kislota-spirt bilan rangsizlanmaydi (kislotorezistent). Sil-Nelsen usuli ana shu xususiyatdan foydalanib, ularni qizil rangda ajratib ko'rsatadi.")

Q(24, "Gram bo'yicha bo'yalgan surtma: ko'k-binafsha kokklar (stafilokokklar) hamda qizil tayoqchalar (Escherichia coli) ko'rinadi.")
A("Gram bo'yash natijasiga asoslanib, surtmaning mikrobiologik tarkibini tavsiflang.",
  "Surtmada ikki xil flora bor: Gram-musbat kokklar (binafsha, qalin peptidoglikanli, bo'yoqni saqlab qoladi) - stafilokokklar; va Gram-manfiy tayoqchalar (qizil, yupqa peptidoglikan + tashqi membrana) - E. coli. Demak, aralash mikroflora.")
A("Ushbu mikroskopik manzara nimani anglatishini klinik nuqtai nazardan izohlang.",
  "Aralash (poliinfeksion) jarayon yoki namuna olishda kontaminatsiya bo'lishi mumkin. Klinikada bu aralash bakterial infeksiyaga ishora qilishi va antibiotikni keng qamrovli tanlashni talab qilishi mumkin.")

Q(25, "Yuqumli kasalliklar shifohonasiga 53-MTM ning bir necha tarbiyalanuvchilari qusish, diareya va qorin og'rig'i bilan keltirildi. Anamnezga ko'ra bolalar MTM da sut iste'mol qilgan; sut mahsuloti sanitar-bakteriologik tekshiruv uchun SESga yuborildi.")
A("Sanitar-bakteriologik tekshiruv nima va uni o'tkazishdan maqsad?",
  "Bu atrof-muhit ob'ektlari, suv va oziq-ovqatning mikrobiologik xavfsizligini baholash. Maqsad - mahsulot ifloslanganligini, patogen va sanitar-ko'rsatkich mikroorganizmlar (E. coli, koliformlar, salmonella) borligini aniqlab, zaharlanish manbasini topish va oldini olish.")
A("Sanitar-bakteriologik tekshiruv uchun sut mahsulotidan boshqa yana qanday namunalar olinishi shart?",
  "Bemorlarning najasi va qusug'i, oziq-ovqat bilan kontaktdagi idish-tovoq va inventardan yuvindi (smiv), oshxona xodimlarining qo'l yuvindisi, suv namunasi, shuningdek shubhali boshqa oziq-ovqat qoldiqlari.")


Q(26, "Bemor to'satdan isitma, bosh og'rig'i va umumiy holsizlik bilan kasallandi. Belgilar 5-7 kun ichida tez rivojlanib, keyin asta-sekin yo'qoldi.")
A("Bu qanday infeksiya turi?",
  "O'tkir (akut) infeksiya - qisqa muddatda boshlanib, tez rivojlanadigan va nisbatan tez tugaydigan kechishga ega.")
A("Bunday infeksiyada immunitet odatda qanday shakllanadi?",
  "Tabiiy faol orttirilgan immunitet shakllanadi; ko'pincha barqaror va uzoq muddatli himoya qoladi (xotira hujayralari hosil bo'ladi).")

Q(27, "Bemor bir necha yil davomida jigar kasalligi bilan og'riydi, vaqti-vaqti bilan alomatlar kuchayadi.")
A("Infeksiya turi qanday?",
  "Surunkali (xronik) infeksiya - uzoq davom etadigan, remissiya va qo'zg'alish (zo'rayish) davrlari bilan kechadi.")
A("Qaysi viruslar bunga ko'proq sabab bo'ladi?",
  "Gepatit B (HBV) va gepatit C (HCV) viruslari - surunkali virusli gepatit va jigar sirroziga olib keladi.")

Q(28, "Bemor organizmida virus aniqlangan, lekin hech qanday klinik belgi yo'q.")
A("Bu qanday infeksiya?",
  "Yashirin (latent) yoki belgisiz (asimptomatik) infeksiya - virus mavjud, ammo klinik ko'rinish yo'q.")
A("Qachon klinik belgilar paydo bo'lishi mumkin?",
  "Immunitet pasayganda, stress, boshqa kasallik yoki provokatsiya omillari ta'sirida virus faollashganda (reaktivatsiya) belgilar paydo bo'ladi.")

Q(29, "Bemor shifoxonaga yotqizilgandan 5 kun o'tib yangi infeksiya rivojlandi.")
A("Infeksiya turi?",
  "Shifoxona ichi (gospital, nozokomial) infeksiyasi - bemorga tibbiy muassasada yuqqan infeksiya.")
A("Bunday infeksiyalarning asosiy xususiyati nima?",
  "Ko'pincha shartli-patogen va antibiotikka chidamli (polirezistent) shtammlar qo'zg'atadi (masalan, MRSA, Pseudomonas, Klebsiella); davolash qiyin va profilaktikasi murakkab.")

Q(30, "Bemor gripp bilan kasallangan, keyinchalik bakterial pnevmoniya qo'shildi.")
A("Infeksiya rivojlanish turi?",
  "Ikkilamchi infeksiya (superinfeksiya / qo'shimcha infeksiya) - virusli kasallik fonida yangi bakterial qo'zg'atuvchi qo'shilishi.")
A("Bu holat nimasi bilan xavfli?",
  "Asosiy kasallik kechishini og'irlashtiradi, immunitet zaiflashgani uchun asoratlar (og'ir pnevmoniya, sepsis) va o'lim xavfi ortadi.")

Q(31, "Bemor sil kasalligidan davolangan, lekin bir necha oy o'tib yana kasallik qaytdi.")
A("Bu relapsmi yoki reinfeksiyami?",
  "Agar organizmda saqlanib qolgan o'sha qo'zg'atuvchi qayta faollashsa - relaps (qaytalanish); yangi tashqi qo'zg'atuvchi yuqsa - reinfeksiya.")
A("Ularni qanday farqlash mumkin?",
  "Qo'zg'atuvchini ajratib, uning shtammini (genotip/molekulyar tipini) avvalgisi bilan solishtirish orqali: bir xil shtamm - relaps, boshqa shtamm - reinfeksiya.")

Q(32, "Virus organizmda uzoq vaqt yashirin bo'lib, keyin faollashdi.")
A("Infeksiya turi?",
  "Latent (yashirin, persistent) infeksiya - keyin reaktivatsiyaga uchragan.")
A("Bunga misol keltiring.",
  "Herpes simplex virusi (labdagi uchuq), Varicella-zoster virusi (o'ralma temiratki - opoyas lishaylar), sitomegalovirus.")

Q(33, "Bakteriya qisqa vaqt ichida ko'p antibiotiklarga chidamli bo'lib qoldi.")
A("Qaysi genetik mexanizm ehtimoliy?",
  "Chidamlilik genlarining gorizontal o'tishi - ko'pincha R-plazmidlar (rezistentlik plazmidalari) orqali; shuningdek mutatsiya ham hissa qo'shadi.")
A("Eng tez tarqalish qaysi yo'l bilan bo'ladi?",
  "Konyugatsiya orqali - plazmidalar bakteriyalar o'rtasida bevosita kontaktda tez tarqaladi.")

Q(34, "Ikki bakteriya kontakt orqali DNK almashdi.")
A("Jarayon nomi?",
  "Konyugatsiya - bakteriyalar o'rtasida bevosita kontakt orqali genetik material (ko'pincha plazmida) o'tishi.")
A("Qanday struktura ishtirok etadi?",
  "Jinsiy pilus (F-pilus, seks-pili) - donor va retsipient hujayralarni bog'lab, DNK o'tish kanalini hosil qiladi.")

Q(35, "Bakteriya tashqi DNKni o'zlashtirdi.")
A("Jarayon nomi?",
  "Transformatsiya - muhitdagi erkin (tashqi) DNK bo'lagini bakteriyaning o'zlashtirishi.")
A("Bu jarayon uchun bakteriyada qanday holat bo'lishi kerak?",
  "Bakteriya kompetent holatda bo'lishi kerak - hujayra devori va membranasi tashqi DNKni qabul qila oladigan o'tkazuvchanlik holatiga kelishi lozim.")

Q(36, "Bakteriofag orqali gen o'tdi.")
A("Jarayon nomi?",
  "Transduksiya - genetik materialning bir bakteriyadan ikkinchisiga bakteriofag yordamida o'tishi.")
A("Bu jarayonda vositachi nima?",
  "Bakteriofag (vositachi - vektor); fag ko'payayotganda donor bakteriya DNKsining bo'lagini qamrab olib, yangi bakteriyaga olib o'tadi.")

Q(37, "Antibiotikga chidamlilik geni tez tarqalmoqda.")
A("Qaysi genetik element ishtirok etmoqda?",
  "R-plazmida (rezistentlik plazmidasi); shuningdek transpozonlar va integronlar chidamlilik genlarini tashiydi.")
A("Klinik xavfi nimada?",
  "Ko'p dorilarga chidamli (polirezistent) shtammlar tarqaladi, davolash samarasiz bo'ladi, infeksiyalar og'ir kechadi - jamoat sog'ligi uchun jiddiy tahdid.")

Q(38, "DNK bo'lagi genom ichida joyini o'zgartirdi.")
A("Bu qanday element?",
  "Transpozon ('sakrovchi genlar') - genom ichida bir joydan ikkinchi joyga ko'cha oladigan harakatchan genetik element.")
A("Natijada nima o'zgaradi?",
  "Genlar faolligi o'zgaradi: mutatsiya, gen ekspressiyasining buzilishi yoki yangi belgilar (masalan, antibiotikka chidamlilik) paydo bo'lishi mumkin.")

Q(39, "Bakteriya uzoq antibiotik ta'sirida chidamli bo'ldi.")
A("Qanday jarayon sodir bo'lgan?",
  "Tanlanma (selektsiya): antibiotik sezgir hujayralarni yo'q qilib, mutatsiya yoki rezistentlik geniga ega chidamli hujayralarning saralanib ko'payishiga olib keldi.")
A("Bu jarayonning biologik asosini ayting.",
  "Mutatsion o'zgaruvchanlik va tabiiy tanlanish: chidamli hujayra omon qoladi va ko'payadi, populyatsiyada chidamlilik ustun bo'lib boradi (adaptiv evolyutsiya).")


Q(40, "Qishloq hududida ichimlik suvi quduqdan olinadi. Aholida ich ketish kasalliklari ko'paydi. Suvda E. coli aniqlangan.")
A("Bu nimaning ko'rsatkichi?",
  "E. coli najas (fekal) ifloslanishining sanitar-ko'rsatkich mikroorganizmi; suvga axlat/najas aralashganini bildiradi.")
A("Suv ifloslanishining manbasi nima bo'lishi mumkin?",
  "Hojatxona/chuqurlar, kanalizatsiya yoki chorva chiqindilarining quduqqa sizib o'tishi, najas bilan ifloslangan tuproq va yuza suvlar.")
A("Qanday laborator tekshiruv usuli qo'llaniladi?",
  "Suvning sanitar-bakteriologik tekshiruvi: koli-titr va koli-indeks aniqlash, membranali filtrlash usuli, umumiy mikrob soni (OMCh) ni hisoblash.")

Q(41, "Laboratoriyada suv namunasi tekshirildi. 1 ml suvda 500 ta bakteriya bor.")
A("Bu ko'rsatkich qanday baholanadi?",
  "Bu umumiy mikrob soni (OMCh) - 1 ml suvdagi koloniya hosil qiluvchi birliklar miqdori; suvning mikrobiologik tozaligini ko'rsatadi.")
A("Qanday me'yorlar bilan solishtiriladi?",
  "Ichimlik suvi me'yorlari bilan: OMCh odatda 1 ml da 50-100 tadan oshmasligi, ichimlik suvida koliform bakteriyalar bo'lmasligi kerak. 500 - me'yordan yuqori.")
A("Suv ichish uchun yaroqlimi?",
  "Yo'q. Mikrob soni me'yordan yuqori bo'lgani uchun bunday suv ichishga yaroqsiz; tozalash va zararsizlantirish (dezinfeksiya) talab etiladi.")

Q(42, "Qishloq xo'jaligida ishlovchi shaxsda gazli gangrena rivojlandi.")
A("Qaysi mikroorganizmlar sababchi?",
  "Klostridiyalar: Clostridium perfringens (asosiy), C. novyi, C. septicum - anaerob, sporahosil qiluvchi bakteriyalar.")
A("Ular tuproqda qanday yashaydi?",
  "Sporalar shaklida - tuproqda uzoq vaqt chidamli holatda saqlanadi; jarohatga tushganda anaerob sharoitda vegetativ shaklga o'tib ko'payadi.")
A("Profilaktika choralarini ayting.",
  "Jarohatni o'z vaqtida xirurgik ishlov berish (PXO) va tozalash, nekrotik to'qimani olib tashlash, antibiotik, zarurat bo'lsa antitoksik zardob va kislorodli (giperbarik) terapiya.")

Q(43, "Bola yerda o'ynab yurib, keyin qo'lini yuvmasdan ovqatlandi. Bir necha kundan keyin gelmintoz aniqlangan.")
A("Qanday patogenlar bo'lishi mumkin?",
  "Geogelmintlar: Ascaris lumbricoides (askarida), Trichuris (qiljilon), shuningdek Enterobius (ostritsa) tuxumlari.")
A("Tuproqning roli qanday?",
  "Tuproq geogelmint tuxumlarining yetilish (rivojlanish) va saqlanish muhiti; ifloslangan tuproq orqali tuxumlar qo'lga, undan og'iz orqali organizmga tushadi.")
A("Oldini olish choralari?",
  "Shaxsiy gigiyena - qo'lni sovun bilan yuvish, sabzavot-mevalarni yaxshilab yuvish, tirnoqlarni toza tutish, tuproq va najas bilan ifloslanishning oldini olish.")

Q(44, "Operatsiya xonasida infeksiya ko'paygan. Havo tekshirildi va bakteriyalar soni yuqori.")
A("Havo mikroflorasini aniqlash usullari?",
  "Sedimentatsion (Kox) usul - ochiq Petri kosachasiga cho'ktirish; aspiratsion (apparatli, masalan Krotov apparati) usul - havoni so'rib muhitga o'tkazish.")
A("Qanday sterilizatsiya usullari qo'llaniladi?",
  "UB (ultrabinafsha) nurlar bilan havoni zararsizlantirish, ventilyatsiya va havo filtratsiyasi (HEPA), sirtlarni dezinfeksiya qilish, kварц lampalar.")
A("Qanday me'yorlar mavjud?",
  "Operatsiya xonasi havosi uchun umumiy mikrob soni va patogen (S. aureus) bo'yicha qat'iy chegaralar belgilangan; ish boshlanishidan oldin va davomida sanitar me'yorlarga rioya qilinishi shart.")

Q(45, "Kasalxonada yotgan bemorlar orasida pnevmoniya ko'paydi. Havo orqali yuqishi taxmin qilinmoqda.")
A("Qanday mikroorganizmlar sababchi bo'lishi mumkin?",
  "Streptococcus pneumoniae, Staphylococcus aureus, Klebsiella pneumoniae, Legionella, shuningdek gripp va boshqa respirator viruslar.")
A("Tarqalish yo'li?",
  "Havo-tomchi (aerozol) yo'li - yo'tal, aksirish orqali; havo-chang yo'li bilan ham tarqalishi mumkin.")
A("Profilaktika?",
  "Palata havosini almashtirish va dezinfeksiya, niqob taqish, bemorlarni izolyatsiya qilish, qo'l gigiyenasi, vaksinatsiya (pnevmokokk, gripp).")

Q(46, "Antibiotiklarni uzoq muddat qabul qilgan bemorda disbakterioz rivojlandi.")
A("Normal mikroflora vazifasi nima?",
  "Patogenlarni siqib chiqarish (antagonizm), vitaminlar (K, B guruhi) sintezi, hazmga ko'maklashish, immunitetni rag'batlantirish va kolonizatsion qarshilikni ta'minlash.")
A("Nima uchun disbakterioz yuzaga keldi?",
  "Antibiotik patogenlar bilan birga foydali normal florani ham nobud qildi, mikroblar muvozanati buzilib, shartli-patogenlar (masalan, Candida, C. difficile) ko'paydi.")
A("Tiklash usullari?",
  "Probiotiklar (Lactobacillus, Bifidobacterium), prebiotiklar, ratsional ovqatlanish, asossiz antibiotiklarni to'xtatish.")

Q(47, "Bemor ich ketishdan shikoyat qilmoqda. Analizda foydali bakteriyalar kamaygan.")
A("Ichak mikroflorasining asosiy vakillari?",
  "Bifidobakteriyalar, laktobakteriyalar, normal E. coli, bakteroidlar, enterokokklar.")
A("Ularning funksiyasi?",
  "Hazm va so'rilishga yordam, vitaminlar sintezi, patogenlarga qarshi himoya, immunitetni qo'llab-quvvatlash.")
A("Qanday davolash mumkin?",
  "Probiotik va prebiotiklar bilan florani tiklash, parhez, suv-tuz muvozanatini tiklash, sababchi omilni bartaraf etish.")

Q(48, "Noma'lum bakteriya aniqlash uchun laboratoriyaga material keltirildi.")
A("Qanday usullar qo'llaniladi?",
  "Mikroskopiya (Gram bo'yash), bakteriologik ekish va sof kultura ajratish, biokimyoviy identifikatsiya, serologik usullar va molekulyar usullar (PZR).")
A("Mikroskopiya va ekish farqi?",
  "Mikroskopiya tezkor, bakteriya morfologiyasi va bo'yalishini ko'rsatadi, lekin turni aniq aytmaydi; ekish esa qo'zg'atuvchini ko'paytirib, aniq identifikatsiya va antibiotikka sezuvchanlikni aniqlashga imkon beradi.")
A("Zamonaviy usullarni ayting.",
  "PZR (polimeraza zanjir reaksiyasi), DNK sekvenirlash, MALDI-TOF mass-spektrometriya, IFA (ELISA), avtomatlashtirilgan biokimyoviy tizimlar.")

Q(49, "Jarrohlik asboblari sterilizatsiyadan o'tkazildi, lekin infeksiya kuzatildi.")
A("Sterilizatsiya nazorati qanday o'tkaziladi?",
  "Uch xil nazorat: fizikaviy (harorat, bosim, vaqt), kimyoviy (indikator chiziqlar/lentalar) va biologik (sporali test-kulturalar yordamida).")
A("Qanday xatolar bo'lishi mumkin?",
  "Sterilizatsiya rejimi (harorat/vaqt/bosim) buzilishi, asboblar zич joylanishi, oldindan to'liq tozalanmaganligi, sterillikning saqlanmasligi yoki muddati o'tib ketishi.")
A("Biologik indikatorlar nima?",
  "Chidamli spora hosil qiluvchi test-mikroorganizmlar (masalan, Bacillus stearothermophilus, B. subtilis sporalari) joylangan indikatorlar; sterilizatsiyadan keyin ular o'lgan bo'lsa, jarayon samarali hisoblanadi.")

Q(50, "Bemor immuniteti pasaygan va opportunistik infeksiya rivojlangan.")
A("Opportunistik mikroflora nima?",
  "Shartli-patogen mikroorganizmlar - normal sharoitda zararsiz, ammo immunitet pasayganda kasallik chaqiradigan mikroblar.")
A("Qachon kasallik chaqiradi?",
  "Immunitet zaiflashganda (OITS, antibiotik, sitostatiklar, og'ir kasalliklar), to'siq buzilganda yoki ular boshqa, odatdagi bo'lmagan to'qimaga tushganda.")
A("Misollar keltiring.",
  "Candida albicans, Pseudomonas aeruginosa, Pneumocystis jirovecii, sitomegalovirus, shartli-patogen E. coli.")

Q(51, "Jarrohlikdan oldin qo'l to'g'ri ishlov berilmagan va infeksiya yuzaga kelgan.")
A("Antiseptika turlari?",
  "Mexanik, fizik, kimyoviy va biologik antiseptika.")
A("Dezinfeksiya va sterilizatsiya farqi?",
  "Dezinfeksiya - patogen mikroblarni (asosan vegetativ shakllarni) yo'qotish; sterilizatsiya esa barcha mikroorganizmlar va ularning sporalarini to'liq yo'q qilish.")
A("Qanday vositalar ishlatiladi?",
  "Teri/qo'l uchun: spirt (70 %), xlorgeksidin, yod preparatlari; sirtlar uchun: xlorli birikmalar, vodorod peroksidi va boshqa antiseptik-dezinfektantlar.")

Q(52, "Sanoat chiqindilari tufayli daryo mikroflorasi o'zgardi.")
A("Bu qanday oqibatlarga olib keladi?",
  "Suv ekotizimi muvozanati buziladi, suvning o'z-o'zini tozalashi pasayadi, patogen va chidamli mikroblar ko'payadi, suv sifati yomonlashadi.")
A("Qaysi mikroorganizmlar ko'payadi?",
  "Organik moddaga boy (polisaprob) zonalarda chirituvchi va anaerob bakteriyalar, shuningdek shartli-patogen va patogen mikroorganizmlar ko'payadi.")
A("Ekologik nazorat usullari?",
  "Suvning sanitar-bakteriologik monitoringi (sanitar-ko'rsatkich mikroblar), chiqindilarni tozalash, sanitar me'yorlarni nazorat qilish va ifloslanish manbalarini cheklash.")

Q(53, "Bemor terisida yiringli jarayon rivojlangan.")
A("Teri normal mikroflorasi vakillari?",
  "Staphylococcus epidermidis, mikrokokklar, difteroidlar (Corynebacterium), propionibakteriyalar, oz miqdorda S. aureus.")
A("Qanday sharoitda patogen bo'ladi?",
  "Teri butunligi buzilganda (jarohat), gigiyena pasayganda, immunitet zaiflashganda yoki mikroblar to'qima ichiga tushganda.")
A("Profilaktika?",
  "Teri gigiyenasi, jarohatga antiseptik ishlov berish, immunitetni mustahkamlash, qirilish va shikastlardan saqlanish.")


Q(54, "Oziqa muhitida o'stirilayotgan bakteriya kulturasi dastlab loyqa bo'lgan. Vaqt o'tib muhit tiniqlashib, hujayralar soni keskin kamaydi. Mikroskopiyada hujayralar parchalanayotgani, muhitda bakteriofaglar borligi aniqlandi.")
A("Bakteriyalar sonining kamayishiga asosiy sabab nima?",
  "Bakteriofaglar bakteriyalarni zararlab, ular ichida ko'payib, hujayralarni parchalashi (lizis) natijasida bakteriyalar soni kamaydi - muhit tiniqlashdi.")
A("Bu jarayon bakteriofag rivojlanishining qaysi sikliga xos?",
  "Litik (produktiv) siklga - fag ko'payib, hujayrani yorib chiqadi.")
A("Bakteriya hujayrasining parchalanish jarayoni nima deb ataladi?",
  "Lizis.")

Q(55, "Bakteriofag bakteriyaga yopishib, genetik materialini kiritdi. Biroq hujayra uzoq vaqt normal faoliyatini davom ettirdi. Keyinchalik fag DNKsi bakteriya genomiga qo'shilgani aniqlandi.")
A("Ushbu holat bakteriofag rivojlanishining qaysi turiga kiradi?",
  "Lizogen (lizogeniya) turiga - fag hujayrani darhol parchalamaydi.")
A("Fag DNKsining bakteriya genomiga qo'shilgan shakli qanday ataladi?",
  "Profag.")
A("Qanday sharoitlarda bu holat faol infeksiyaga o'tishi mumkin?",
  "Tashqi zararli omillar (UB nur, kimyoviy mutagenlar, stress) ta'sirida profag faollashib, litik siklga o'tadi (induksiya).")

Q(56, "Turli bakteriya turlariga bir xil bakteriofag qo'llanildi. Fag faqat bitta turni zararladi, qolganlariga ta'sir qilmadi. Bu bakteriya yuzasidagi maxsus tuzilmalar bilan bog'liq.")
A("Bakteriofaglarning bu xususiyati qanday ataladi?",
  "Spetsifiklik (o'ziga xoslik, tor doirali ta'sir).")
A("Bu hodisa nimaga bog'liq?",
  "Bakteriya yuzasidagi maxsus retseptorlarga - fag faqat o'ziga mos retseptorga ega bakteriyaga yopishadi.")
A("Ushbu xususiyat amaliyotda qayerda qo'llaniladi?",
  "Fagodiagnostika (bakteriyalarni fagotiplash orqali aniqlash) va fagoterapiya hamda fagoprofilaktikada.")

Q(57, "Bakteriofag bakteriyaga birikib, ichiga faqat genetik materialini kiritdi. Tashqi oqsil qobig'i hujayra tashqarisida qoldi.")
A("Bu jarayonning umumiy nomi nima?",
  "Penetratsiya (genetik materialni hujayraga kiritish) - infeksiya boshlanishi (adsorbsiyadan keyingi bosqich).")
A("Fagning qaysi qismi hujayra ichiga kiradi?",
  "Faqat nuklein kislotasi (fag DNKsi yoki RNKsi) kiradi; oqsil qobiq (kapsid) tashqarida qoladi.")

Q(58, "Bakteriyaga kirgan bakteriofag hujayraning barcha resurslarini o'ziga bo'ysundirib, yangi fag zarrachalarini sintez qila boshladi. Hujayra ichida ko'plab yangi viruslar yig'ildi.")
A("Bu jarayon qaysi bosqichga tegishli?",
  "Biosintez (reproduksiya/replikatsiya) va yig'ilish (montaj) bosqichiga.")
A("Ushbu bosqichning asosiy maqsadi nima?",
  "Xo'jayin hujayra resurslari hisobiga fag komponentlari (nuklein kislota va oqsillar)ni ko'plab sintez qilib, yangi fag zarralarini hosil qilish.")

Q(59, "Fag bilan zararlangan bakteriya devori buzilib, ichidagi komponentlar tashqariga chiqdi va ko'plab yangi faglar ajralib chiqdi.")
A("Bu jarayon nima deb ataladi?",
  "Lizis (hujayraning parchalanib, yangi faglarning chiqishi).")
A("Bu jarayonda qanday fermentlar ishtirok etadi?",
  "Lizotsim (endolizin) va boshqa litik fermentlar - hujayra devorini (peptidoglikanni) parchalaydi.")

Q(60, "Fag bilan zararlangan bakteriyada yangi irsiy xususiyat paydo bo'ldi. Bu o'zgarish fag orqali boshqa bakteriyadan gen o'tishi bilan bog'liq.")
A("Bu genetik hodisa qanday ataladi?",
  "Transduksiya.")
A("U bakteriofag faoliyatining qaysi turi bilan bog'liq?",
  "Asosan mo''tadil (lizogen) faglar faoliyati bilan; fag donor bakteriya genining bo'lagini olib, boshqa bakteriyaga o'tkazadi.")

Q(61, "Elektron mikroskop yordamida bakteriofag tuzilishi o'rganildi: bosh qism va dum qismi, bosh ichida genetik material aniqlandi.")
A("Bosh qismida qanday modda joylashgan?",
  "Nuklein kislota (fag DNKsi yoki RNKsi) - oqsil kapsid bilan o'ralgan.")
A("Dum qismi qanday vazifani bajaradi?",
  "Bakteriya yuzasiga yopishish (adsorbsiya) va hujayra devorini teshib, genetik materialni ichkariga kiritish.")

Q(62, "Bakteriya yuzasidagi retseptorlar o'zgartirilgandan so'ng bakteriofag hujayraga yopisha olmadi va infeksiya sodir bo'lmadi.")
A("Virus infeksiyasining qaysi bosqichi buzildi?",
  "Adsorbsiya (yopishish) bosqichi - fagning retseptorga birikishi.")
A("Bu holat nimaga olib keladi?",
  "Fag hujayraga kira olmaydi, infeksiya boshlanmaydi - bakteriya fagga chidamli (rezistent) bo'lib qoladi.")

Q(63, "Noma'lum bakteriya turini aniqlash uchun turli faglar qo'llanildi. Faqat bitta fag ta'sirida bakteriya nobud bo'ldi.")
A("Bu usul nima deb ataladi?",
  "Fagotiplash (fagodiagnostika, fagoidentifikatsiya).")
A("U nimaga asoslangan?",
  "Bakteriofaglarning qat'iy spetsifikligiga - har bir fag faqat o'ziga mos (ma'lum) bakteriya turi yoki shtammini lizisga uchratadi.")

Q(64, "Lizogen holatdagi bakteriya zararli tashqi omillar ta'siriga uchragach, fag faollashib bakteriyani tezda nobud qildi.")
A("Bu jarayon qanday ataladi?",
  "Profag induksiyasi (lizogen siklning faollashuvi).")
A("Qaysi siklga o'tish sodir bo'ldi?",
  "Lizogen sikldan litik siklga o'tdi.")

Q(65, "Bakteriofag hujayraga kirgach, bakteriya metabolizmini o'zgartirib, faqat o'z komponentlarini ishlab chiqarishga majbur qildi.")
A("Bu jarayonning asosiy maqsadi nima?",
  "Xo'jayin hujayraning metabolik tizimini fag komponentlarini (nuklein kislota va oqsil) sintez qilishga yo'naltirib, yangi faglar hosil qilish.")
A("Bu qaysi bosqichga kiradi?",
  "Biosintez (reproduksiya) bosqichiga.")

Q(66, "Tibbiyotda antibiotikga chidamli bakteriyalarga qarshi bakteriofaglardan foydalanish amaliyoti yo'lga qo'yilgan.")
A("Bu davolash usuli nima deb ataladi?",
  "Fagoterapiya.")
A("Uning asosiy ustunligi nimada?",
  "Qat'iy spetsifik - faqat patogen bakteriyani yo'q qiladi, normal florani saqlaydi; antibiotikka chidamli shtammlarga ham ta'sir qiladi va kam yon ta'sir beradi.")

Q(67, "Bakteriofag bakteriyada ko'payib bo'lgach, ko'plab yangi virus zarrachalari hosil bo'lib tashqariga chiqdi.")
A("Bu jarayon qanday yakunlanadi?",
  "Lizis bilan - hujayra devori parchalanib, yangi faglar tashqariga chiqadi.")
A("Natijada bakteriya hujayrasiga nima bo'ladi?",
  "Bakteriya hujayrasi parchalanib (lizisga uchrab) nobud bo'ladi.")


Q(68, "Bakterial infeksiyadan so'ng bemorda holsizlik, isitma, yallig'lanish kuzatildi. Keyin qon zardobida patogenni tanib, bog'lab zararsizlantiruvchi maxsus oqsillar paydo bo'lgani aniqlandi. Bu oqsillar antigen bilan ta'sirlashib patogen faoliyatini susaytirdi.")
A("Ushbu oqsillar nima deb ataladi?",
  "Antitanalar (immunoglobulinlar).")
A("Ular nimaga qarshi hosil bo'ladi?",
  "Antigenlarga qarshi - bu holda patogen (bakteriya) antigenlariga qarshi.")
A("Ushbu jarayon qanday immunitet turiga kiradi?",
  "Gumoral (orttirilgan, adaptiv) immunitetga - antitanalar vositachiligidagi himoya.")

Q(69, "Bemor qon zardobiga maxsus antigen eritmasi qo'shildi. Ma'lum vaqtdan so'ng eritmada ko'zga ko'rinadigan cho'kma hosil bo'ldi. Bu antigen-antitana kompleksi hosil bo'lganini ko'rsatadi.")
A("Bu reaksiya qanday ataladi?",
  "Presipitatsiya (cho'ktirish) reaksiyasi.")
A("Antigen va antitana o'rtasidagi bog'lanish qanday xususiyatga ega?",
  "Spetsifik (o'ziga xos) va komplementar - antitana faqat o'ziga mos antigen bilan bog'lanadi (kalit-qulf prinsipi).")
A("Ushbu reaksiya qaysi maqsadda qo'llaniladi?",
  "Diagnostikada: antigen yoki antitanani aniqlash, kasallikni tashxislash va antigen tarkibini o'rganishda.")

Q(70, "Profilaktika maqsadida sog'lom odamga zaiflashtirilgan mikroorganizmlardan iborat vaksina yuborildi. Immun tizim faollashib maxsus antitanalar ishlab chiqildi va uzoq muddatli himoya shakllandi.")
A("Bu jarayon nima deb ataladi?",
  "Vaksinatsiya (emlash, faol immunizatsiya).")
A("Qanday immunitet turi hosil bo'ladi?",
  "Sun'iy faol orttirilgan immunitet - uzoq muddatli, xotira hujayralari bilan.")
A("Antitanalar qayerda hosil bo'ladi?",
  "B-limfotsitlardan farqlangan plazmatik hujayralarda (limfa tugunlari, taloq va boshqa limfoid to'qimalarda).")

Q(71, "Og'ir infeksiya xavfi bo'lgan bemorga tezkor yordam sifatida tayyor antitanalar (zardob) yuborildi. Qisqa vaqt ichida himoya yuzaga keldi, ammo uzoq davom etmadi.")
A("Bu qanday immunitet turi?",
  "Sun'iy passiv (orttirilgan) immunitet - tashqaridan tayyor antitanalar kiritish.")
A("Ushbu immunitetning xususiyati nima?",
  "Tezda ta'sir qiladi (darhol himoya beradi), lekin qisqa muddatli (bir necha hafta), chunki o'z xotira hujayralari hosil bo'lmaydi.")
A("Qachon qo'llaniladi?",
  "Shoshilinch profilaktika va davolashda: quturish, qoqshol (stolbnyak), botulizm, difteriya, ilon zahari kabi holatlarda tezkor himoya kerak bo'lganda.")

Q(72, "Qon quyishdan oldin donor va retsipient qonlari tekshirildi. Eritrotsitlar bir-biriga yopishib, ko'zga ko'rinadigan donador struktura hosil qildi. Bu qon guruhlari mos kelmasligini ko'rsatdi.")
A("Agglutinatsiya nimani bildiradi?",
  "Antigen (eritrotsit yuzasida) va unga mos antitananing bog'lanib, hujayralarni bir-biriga yopishtirib cho'ktirishini - ya'ni qon guruhlari mos emasligini.")
A("Qaysi modda bu reaksiyada ishtirok etadi?",
  "Eritrotsitlardagi antigenlar (agglutinogenlar A va B) va zardobdagi antitanalar (agglutininlar - alfa va beta).")
A("Noto'g'ri qon quyish nimaga olib keladi?",
  "Gemotransfuzion shok: eritrotsitlar agglyutinatsiyasi va gemolizi, buyrak yetishmovchiligi, og'ir hollarda o'limga olib kelishi mumkin.")

Q(73, "Mikroorganizmlar organizmga kirgach, yuzasidagi maxsus oqsil tuzilmalar immun tizim tomonidan begona deb tanildi va ularga qarshi himoya reaksiyasi yuzaga keldi.")
A("Bu moddalar nima deb ataladi?",
  "Antigenlar.")
A("Ularning asosiy vazifasi nima?",
  "Immun javobni qo'zg'atish - antitanalar ishlab chiqarilishi va hujayraviy immunitetni faollashtirishga sabab bo'lish (immunogenlik) hamda antitana bilan spetsifik bog'lanish.")
A("Qaysi hujayralar ularni tanib oladi?",
  "Antigen taqdim etuvchi hujayralar (makrofaglar, dendrit hujayralar) va limfotsitlar (T- va B-hujayralar).")

Q(74, "Eritrotsitlar yuzasidagi antigenlar va ularga mos antitanalar ta'sirlashdi. Natijada eritrotsitlar yopishib, agglutinatsiya reaksiyasi kuzatildi.")
A("Bu qanday reaksiya?",
  "Gemagglyutinatsiya (eritrotsitlar agglutinatsiyasi).")
A("Qaysi holatda kuzatiladi?",
  "Qon guruhini aniqlashda, qon mosligini tekshirishda hamda ba'zi serologik reaksiyalarda antigen yoki antitana mavjudligida.")
A("Amaliy ahamiyati nimada?",
  "Qon guruhi va rezus-omilni aniqlash, qon quyishda moslikni tekshirish, shuningdek bir qator infeksiyalarni serodiagnostika qilish.")

Q(75, "Organizmga begona oqsil tushgach, immun tizim uni aniqlab, unga qarshi maxsus antitanalar ishlab chiqara boshladi. Bu organizmni keyingi infeksiyalardan himoya qiladi.")
A("Begona oqsil nima deyiladi?",
  "Antigen.")
A("Antitana ishlab chiqaruvchi hujayralar qaysilar?",
  "B-limfotsitlardan farqlangan plazmatik hujayralar.")
A("Bu jarayon qanday nomlanadi?",
  "Antitana hosil bo'lishi - gumoral immun javob (immunogenez).")

Q(76, "Bemorda allergik reaksiya kuzatildi. IgE antitanalari miqdori oshgan, bu antitanalar mast hujayralar bilan bog'lanib gistamin ajralishiga sabab bo'lgan.")
A("Qaysi turdagi antitana oshgan?",
  "IgE (immunoglobulin E).")
A("Bu qaysi reaksiyaga xos?",
  "I tip (tez kechadigan, anafilaktik) gipersensitivlikka - allergik reaksiya.")
A("Qaysi hujayralar ishtirok etadi?",
  "Semiz hujayralar (mast hujayralar) va bazofillar (gistamin ajratadi), shuningdek eozinofillar.")

Q(77, "Virus organizmga kirgach, immun tizim tomonidan begona deb tanildi. Unga qarshi maxsus antitanalar ishlab chiqilib, virus zararsizlantirildi.")
A("Virus bu yerda nima hisoblanadi?",
  "Antigen.")
A("Antitanalar qanday ta'sir ko'rsatadi?",
  "Virusni neytrallaydi (zararsizlantiradi) - hujayraga kirishiga to'sqinlik qiladi, opsonizatsiya orqali fagotsitozni va komplement faollashuvini ta'minlaydi.")
A("Bu immunitet qaysi turga kiradi?",
  "Gumoral (orttirilgan, adaptiv) immunitetga.")

Q(78, "Bemor qon zardobi yordamida turli antigenlar bilan reaksiyalar o'tkazilib, kasallik aniqlanmoqda. Bu usul antigen-antitana ta'siriga asoslangan.")
A("Bu qanday usul?",
  "Serologik diagnostika (serodiagnostika) - qon zardobini tekshirish.")
A("Qaysi reaksiyalar ishlatiladi?",
  "Agglutinatsiya, presipitatsiya, komplement bog'lanish reaksiyasi (KBR), IFA (ELISA), immunofluoressensiya, RPGA.")
A("Ahamiyati nimada?",
  "Qondagi antitana yoki antigenni aniqlab, kasallikka tashxis qo'yish, immunitet darajasini va infeksiya bosqichini baholash.")

Q(79, "Bemor qonida IgG antitanalari aniqlanib, bu uning ilgari shu infeksiyani boshdan kechirganini ko'rsatdi. Bu antitanalar organizmni uzoq muddat himoya qiladi.")
A("IgG nimani bildiradi?",
  "Avval o'tkazilgan infeksiya yoki vaksinatsiyani, ya'ni shakllangan immunitet va immun xotirani bildiradi.")
A("Qanday immunitet shakllangan?",
  "Faol orttirilgan, barqaror (uzoq muddatli) immunitet.")
A("Bu antitananing xususiyati nima?",
  "IgG - qonda eng ko'p uchraydigan asosiy immunoglobulin; yo'ldosh (platsenta) orqali o'tadi, uzoq saqlanadi va ikkilamchi immun javobning asosiy antitanasidir.")

Q(80, "Organizmda antigen va antitana ta'sirlashib immunkomplekslar hosil bo'ldi. Bu komplekslar keyin fagotsitar hujayralar tomonidan yo'q qilindi.")
A("Bu komplekslar nima deyiladi?",
  "Immun komplekslar (antigen-antitana komplekslari).")
A("Qaysi tizim ularni yo'q qiladi?",
  "Fagotsitar tizim (makrofaglar, neytrofillar) - komplement tizimi ishtirokida.")
A("Natijada nima yuz beradi?",
  "Antigen zararsizlantiriladi va organizmdan chiqariladi; biroq komplekslar ko'p to'planib qolsa, immunokompleks (III tip) reaksiyasi va to'qima shikastlanishiga olib kelishi mumkin.")

Q(81, "Organizmga antigen qayta tushganda immun tizim tez va kuchli javob qaytardi. Bu oldingi kontakt natijasidagi immun xotira bilan bog'liq.")
A("Bu qanday javob?",
  "Ikkilamchi (sekundar, anamnestik) immun javob.")
A("Qaysi hujayralar bunga sabab bo'ladi?",
  "Xotira hujayralari (B- va T-xotira limfotsitlari).")
A("Ahamiyati nimada?",
  "Antigen qayta uchraganda tez, kuchli va uzoq immun javobni ta'minlaydi (asosan IgG); vaksinatsiya va uzoq muddatli himoyaning asosi shu.")
