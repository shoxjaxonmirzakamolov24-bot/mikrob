# -*- coding: utf-8 -*-
"""Laboratoriya savollariga javoblar."""

lab_blocks = []
_counter = [0]

def H(text):
    lab_blocks.append(("h2", text))

def LQ(question, answer):
    _counter[0] += 1
    lab_blocks.append(("qnum", "%d. %s" % (_counter[0], question)))
    lab_blocks.append(("answer", "Javob: " + answer))


H("Laboratoriyalar va ularning tashkil etilishi")

LQ("Bakteriologik laboratoriya nima va uning asosiy vazifalari nimalardan iborat?",
   "Bakteriologik laboratoriya - bakteriyalarni aniqlash, o'stirish va o'rganishga ixtisoslashgan laboratoriya. Vazifalari: namunadan qo'zg'atuvchini ajratish, sof kultura olish, identifikatsiya qilish, antibiotikka sezuvchanlikni aniqlash va kasallikka mikrobiologik tashxis qo'yish.")

LQ("Virusologik laboratoriyaning bakteriologik laboratoriyadan asosiy farqlari nimada?",
   "Viruslar obligat hujayra ichki parazitlar bo'lgani uchun virusologik laboratoriyada ular oddiy ozuqa muhitida emas, balki tirik tizimlarda (hujayra kulturalari, tovuq embrioni, laboratoriya hayvonlari) ko'paytiriladi. Bundan tashqari aniqlashda PZR, serologik va elektron mikroskopiya usullari ko'proq qo'llaniladi va biologik xavfsizlik talablari yuqoriroq.")

LQ("Immunologik laboratoriyada qanday tekshiruv usullari qo'llaniladi?",
   "Antigen-antitana reaksiyalariga asoslangan serologik usullar: agglutinatsiya, presipitatsiya, komplement bog'lanish reaksiyasi, IFA (ELISA), immunofluoressensiya, immunoblotting, shuningdek immun hujayralar sonini aniqlash (immunofenotiplash).")

LQ("Bakteriologik laboratoriyada ishlatiladigan asosiy jihozlar va ularning vazifasini tushuntiring.",
   "Termostat - mikroblarni ma'lum haroratda (37 C) inkubatsiya qilish; autoklav - bug' bosimi ostida sterilizatsiya; quruq havo shkafi - shisha idishlarni quruq issiqlik bilan sterilizatsiya; mikroskop - preparatlarni ko'rish; sentrifuga, bakterial ilmoq, gaz gorelkasi va dozatorlar - namuna bilan ishlash uchun.")

LQ("Virusologik laboratoriyada hujayra kulturasi bilan ishlash uchun qanday jihozlar zarur?",
   "Laminar boks (steril ish joyi), CO2-inkubator, invert (teskari) mikroskop, sentrifuga, suvli termostat, sovutgich/muzlatgich va sterilizatsiya jihozlari; hujayralarni o'stirish uchun maxsus flakonlar va ozuqa muhitlari.")

LQ("Immunologik laboratoriyada antigen-antitana reaksiyalarini aniqlash uchun qanday usullar va apparatlar ishlatiladi?",
   "IFA (ELISA) uchun planshetli spektrofotometr (rider) va yuvuvchi apparat, immunofluoressensiya uchun lyuminestsent mikroskop, oqim sitometri (immunofenotiplash), shuningdek termostat, dozatorlar va sentrifuga.")

LQ("Laboratoriyalarda ishlashda biologik xavfsizlik qoidalari nimalardan iborat?",
   "Maxsus kiyim (xalat, qo'lqop, niqob) kiyish, ishni belgilangan zonalarda olib borish, namunalarni ehtiyotkorlik bilan ishlash, ish joyi va qo'llarni dezinfeksiya qilish, chiqindilarni zararsizlantirish, laboratoriyada ovqatlanmaslik va belgilangan biologik xavfsizlik darajasiga (BSL) rioya qilish.")

LQ("Bakteriologik laboratoriyada sterillash usullari va ularning ahamiyatini tushuntiring.",
   "Autoklav (bug', 120 C), quruq issiqlik (160-180 C), gaz gorelkasida kuydirish, filtrlash va kimyoviy dezinfeksiya. Sterilizatsiya muhit va asboblarni begona mikroblardan tozalaydi, natijalar aniqligini ta'minlaydi va kontaminatsiya hamda infeksiya tarqalishining oldini oladi.")

LQ("Virusologik va immunologik laboratoriyalarda ishlatiladigan laminar boksning vazifasi nima?",
   "Laminar boks steril havo oqimi (HEPA filtr orqali) yaratib, namuna va kulturalarni tashqi ifloslanishdan himoya qiladi, shu bilan birga xodimni aerozol orqali yuqumdan saqlaydi - steril ish sharoitini ta'minlaydi.")

LQ("Mikrobiologik laboratoriyalarni zonalarga ajratish nima uchun zarur?",
   "Toza va iflos (kontaminatsiyalangan) zonalarni ajratish kesishgan ifloslanish (krost-kontaminatsiya) va infeksiya tarqalishining oldini oladi, natijalar ishonchliligi va xodimlar xavfsizligini ta'minlaydi.")



H("Bakteriya hujayrasining tuzilishi va kimyoviy tarkibi")

LQ("Bakteriya hujayrasi qanday tuzilishga ega va u boshqa hujayralardan nimasi bilan farq qiladi?",
   "Bakteriya - prokariot hujayra: hujayra devori, sitoplazmatik membrana, sitoplazma, ribosomalar va nukleoiddan iborat. Eukariotlardan farqi - shakllangan yadrosi (yadro membranasi) va membranali organoidlari (mitoxondriya, EPT) yo'q, genetik materiali bitta halqasimon DNK shaklida.")

LQ("Bakteriya hujayra devorining tuzilishi va uning asosiy funksiyalari qanday?",
   "Asosini peptidoglikan (murein) tashkil etadi. Gram-musbatlarda u qalin, Gram-manfiylarda yupqa va ustida tashqi membrana (LPS) bor. Funksiyalari: hujayra shaklini saqlash, mexanik himoya, osmotik bosimga chidamlilik va Gram bo'yalishini belgilash.")

LQ("Bakteriya hujayrasining sitoplazmatik membranasi qanday tuzilgan va u qanday vazifalarni bajaradi?",
   "Ikki qavatli fosfolipid va oqsillardan iborat (yarim o'tkazuvchan). Vazifalari: moddalarni tanlab o'tkazish (transport), nafas olish (energiya almashinuvi), fermentlar va devor komponentlari sintezi - eukariot organoidlari vazifasini ham bajaradi.")

LQ("Bakteriya hujayrasida nukleoid nima va u qanday ahamiyatga ega?",
   "Nukleoid - membrana bilan o'ralmagan, bitta halqasimon ikki zanjirli DNKdan iborat genetik tuzilma (bakteriyaning 'yadrosi'). U irsiy axborotni saqlaydi va hujayra faoliyatini boshqaradi.")

LQ("Bakteriya hujayrasida ribosomalar qanday rol o'ynaydi?",
   "Ribosomalar (70S tipida: 30S va 50S subbirliklar) oqsil sintezini amalga oshiradi. Ular ko'pgina antibiotiklarning (masalan, aminoglikozidlar, makrolidlar) nishoni hisoblanadi.")

LQ("Bakteriya hujayrasining sitoplazmasida qanday asosiy tuzilmalar va moddalar mavjud?",
   "Ribosomalar, nukleoid, plazmidalar, zaxira oziq moddalar (volyutin, glikogen, lipid donachalari), fermentlar, RNK va oqsillar joylashgan kolloid tizim.")

LQ("Bakteriya hujayrasining kapsulasi nima va uning biologik ahamiyati qanday?",
   "Kapsula - hujayra devori ustidagi shilimshiq (asosan polisaxarid) qatlam. Ahamiyati: fagotsitozdan himoya (virulentlik omili), qurishdan saqlash va to'qimaga yopishishni ta'minlash.")

LQ("Bakteriyalarning harakatlanish organlari qanday tuzilgan va qanday ishlaydi?",
   "Harakat organi - flagella (xivchin), oqsil flagellindan tuzilgan. U motor (bazal tanacha) yordamida aylanib, bakteriyani suyuq muhitda harakatlantiradi va xemotaksisni ta'minlaydi. Joylashuviga ko'ra monotrix, lofotrix, amfitrix, peritrix bo'ladi.")

LQ("Bakteriya hujayrasining o'lchamlari odatda qanday bo'ladi va bu o'lchamlar qanday omillarga bog'liq?",
   "Odatda 0,5-10 mkm oralig'ida. O'lchamlar bakteriya turiga, o'sish fazasiga, ozuqa muhiti tarkibiga va sharoit (harorat, namlik) ga bog'liq.")

LQ("Bakteriya hujayrasining asosiy kimyoviy elementlari qaysilar va ular qanday ahamiyatga ega?",
   "Asosiy elementlar: uglerod, vodorod, kislorod, azot, fosfor, oltingugurt (organik biomolekulalar asosi); shuningdek K, Na, Mg, Ca, Fe kabi mineral elementlar fermentativ va tuzilish vazifalarini bajaradi.")

LQ("Bakteriya hujayrasida suvning roli qanday va uning miqdori taxminan qancha bo'ladi?",
   "Suv hujayra massasining taxminan 75-85 % ini tashkil etadi. U erituvchi va barcha biokimyoviy reaksiyalar muhiti, moddalar tashilishi va turgor (shakl)ni ta'minlaydi.")

LQ("Bakteriya hujayrasida plazmidlar nima va ular qanday funksiyani bajaradi?",
   "Plazmidalar - nukleoiddan tashqaridagi mayda, mustaqil ko'payadigan halqasimon DNK molekulalari. Ular qo'shimcha belgilarni (antibiotikka chidamlilik - R-plazmida, toksin ishlab chiqarish, konyugatsiya - F-plazmida) kodlaydi.")

LQ("Bakteriya hujayrasining shakllari qanday bo'ladi va ular qanday nomlanadi?",
   "Sharsimon - kokklar (mikrokokk, diplokokk, streptokokk, stafilokokk, sarsina), tayoqchasimon - bakteriya/batsilla, egri-spiral shakldagilar - vibrion, spirilla, spiroxeta.")

LQ("Bakteriya hujayrasida zaxira oziq moddalar qanday shaklda va qayerda to'planadi?",
   "Sitoplazmada donachalar (inkluziyalar) shaklida: volyutin (polifosfat), glikogen va kraxmal (uglevod), lipid (yog') tomchilari, oltingugurt - ozuqa kam bo'lganda sarflanadi.")

LQ("Bakteriya hujayrasida oqsillarning roli qanday?",
   "Oqsillar fermentativ (metabolizm), tuzilish (membrana, flagella, devor), transport va himoya vazifalarini bajaradi; quruq moddaning asosiy qismini tashkil etadi.")

LQ("Bakteriya hujayrasining kimyoviy tarkibida lipidlar qanday vazifani bajaradi?",
   "Lipidlar membrana asosini tashkil qiladi, energiya zaxirasi bo'lib xizmat qiladi; mikobakteriyalarda esa devordagi mum (mikolat) kislotalar kislotorezistentlikni ta'minlaydi.")

LQ("Bakteriya hujayrasida uglevodlarning biologik ahamiyati nimadan iborat?",
   "Uglevodlar energiya manbai va zaxirasi (glikogen), hujayra devori va kapsula tarkibiy qismi, shuningdek antigen xususiyatini belgilashda ishtirok etadi.")

LQ("Bakteriya hujayrasida mineral moddalar qanday vazifalarni bajaradi?",
   "Mineral moddalar fermentlar faolligini ta'minlaydi (kofaktor), osmotik bosim va pH muvozanatini saqlaydi, tuzilish va energetik jarayonlarda (P) ishtirok etadi.")

LQ("Bakteriya hujayrasining quruq moddasi tarkibiga qanday birikmalar kiradi?",
   "Suv chiqarib tashlangach qoladigan quruq modda asosan oqsillar, nuklein kislotalar, uglevodlar, lipidlar va mineral tuzlardan iborat.")

LQ("Bakteriya hujayrasining umumiy kimyoviy tarkibi qanday moddalardan tashkil topgan?",
   "Suv (75-85 %), hamda quruq moddada oqsillar, nuklein kislotalar (DNK, RNK), uglevodlar, lipidlar va mineral moddalar.")



H("Ozuqa muhitlari va mikroorganizmlar fiziologiyasi")

LQ("Ozuqa muhiti nima?",
   "Ozuqa muhiti - mikroorganizmlarni laboratoriyada o'stirish uchun zarur oziq moddalar (uglerod, azot manbalari, tuzlar, suv) ni o'z ichiga olgan sun'iy yoki tabiiy substrat.")

LQ("Ozuqa muhitlari qanday asosiy guruhlarga bo'linadi?",
   "Maqsadiga ko'ra: oddiy (umumiy), boyitilgan, elektiv (tanlovchi), differensial-diagnostik va maxsus (spetsifik) muhitlarga bo'linadi.")

LQ("Konsistensiyasiga ko'ra ozuqa muhitlari qanday turlarga bo'linadi?",
   "Suyuq (bульон), yarim suyuq (oz agar bilan) va qattiq (1,5-2 % agar bilan, masalan agarli muhit).")

LQ("Tarkibiga ko'ra ozuqa muhitlari qanday tasniflanadi?",
   "Tabiiy (qon, sut, kartoshka kabi tabiiy mahsulotlardan), sun'iy (ma'lum kimyoviy moddalardan) va sintetik (tarkibi aniq belgilangan) muhitlarga.")

LQ("Mikroorganizmlarning o'sishini baholash nima?",
   "Muhitda mikroblar ko'payishini aniqlash: suyuq muhitda loyqalanish, cho'kma, parda hosil bo'lishi; qattiq muhitda koloniyalar soni, shakli, rangi va o'sish xususiyatlari bo'yicha baholanadi.")

LQ("Ozuqa muhitlariga qo'yiladigan asosiy talablar qanday?",
   "Zarur oziq moddalar bo'lishi, optimal pH va namlik, izotoniklik, sterillik, shaffoflik va ma'lum mikrob uchun mos sharoit (harorat, kislorod rejimi).")

LQ("Ozuqa muhitiga ekish turlari qanday?",
   "Suyuq muhitga ekish, qattiq muhit yuzasiga shtrix (chiziq) bilan ekish, chuqurlikka (Koch usuli) ekish, ko'pchilik usuli (gazon) va sof kultura ajratish uchun bosqichli ekish.")

LQ("Sof kultura olish va uning ahamiyati qanday?",
   "Sof kultura - bitta tur (bitta hujayradan kelib chiqqan) mikroorganizmlardan iborat kultura. U qo'zg'atuvchini aniq identifikatsiya qilish, xususiyatlarini o'rganish va antibiotikka sezuvchanlikni tekshirish uchun zarur.")

LQ("Mikroorganizmlar fiziologiyasi nimani o'rganadi?",
   "Mikroblarning oziqlanishi, nafas olishi (energiya almashinuvi), o'sishi, ko'payishi va metabolizmini, ya'ni hayotiy jarayonlarini o'rganadi.")

LQ("Mikroorganizmlarning o'sishi va ko'payishiga qanday omillar ta'sir qiladi?",
   "Harorat, pH, namlik, kislorod miqdori (aerob/anaerob rejim), osmotik bosim, oziq moddalar mavjudligi va ingibitorlar (antibiotik, dezinfektant).")


H("Mikroorganizmlar genetikasi")

LQ("Mikroorganizmlar genetikasi nimani o'rganadi va tibbiyotdagi ahamiyati qanday?",
   "U mikroblarning irsiyati va o'zgaruvchanligini (mutatsiya, rekombinatsiya) o'rganadi. Tibbiyotda - antibiotikka chidamlilik mexanizmlarini tushunish, diagnostika (PZR), vaksina va rekombinant preparatlar (insulin, interferon) yaratishda muhim.")

LQ("Prokariot hujayralarda genetik materialning tashkil topishi qanday?",
   "Genetik material - bitta halqasimon, ikki zanjirli, gistonlarsiz DNK (nukleoid), membrana bilan o'ralmagan; qo'shimcha ravishda plazmidalar mavjud bo'lishi mumkin.")

LQ("Prokariotlarda gen ekspressiyasining boshqarilishi (operon modeli) qanday?",
   "Genlar operonlar (masalan, laktoza operoni) sifatida tashkil topgan: promotor, operator va struktura genlar. Repressor yoki induktor moddalar operatorga ta'sir qilib transkripsiyani yoqadi yoki o'chiradi (Jakob-Mono modeli).")

LQ("Plazmidlarning tuzilishi, turlari hamda funksiyalarini izohlang.",
   "Plazmidalar - mustaqil ko'payadigan halqasimon DNK. Turlari: F-plazmida (konyugatsiya), R-plazmida (antibiotikka chidamlilik), Col-plazmida (bakteriotsinlar), virulentlik plazmidalari. Ular bakteriyaga qo'shimcha moslashuv belgilarini beradi.")

LQ("Gen mutatsiyasi nima? Mikroorganizmlarda mutatsiya turlarini tavsiflang.",
   "Mutatsiya - DNK nukleotidlar ketma-ketligining irsiy o'zgarishi. Turlari: gen (nuqtali - almashinish, qo'shilish/yo'qolish), xromosoma o'zgarishlari; kelib chiqishiga ko'ra spontan va induksiyalangan (mutagenlar ta'sirida).")

LQ("Bakteriyalarda genetik rekombinatsiya turlari qanday?",
   "Transformatsiya (tashqi erkin DNKni o'zlashtirish), transduksiya (fag orqali gen o'tishi) va konyugatsiya (bevosita kontakt orqali, pilus yordamida DNK o'tishi).")

LQ("Transduktsiya nima va uning tibbiyotdagi ahamiyati nimadan iborat?",
   "Transduksiya - genning bir bakteriyadan ikkinchisiga bakteriofag yordamida o'tishi. Ahamiyati: virulentlik va antibiotikka chidamlilik genlarining tarqalishini tushuntiradi, genetik tadqiqotlarda vosita sifatida ishlatiladi.")

LQ("Transpozonlar va ularning tibbiyotdagi ahamiyatini izohlang.",
   "Transpozonlar - genom ichida joyini o'zgartira oladigan harakatchan genetik elementlar. Ular antibiotikka chidamlilik genlarini bir DNK molekulasidan boshqasiga ko'chirib, rezistentlikning tez tarqalishiga sabab bo'ladi.")

LQ("Antibiotikga chidamlilik mexanizmlarini genetik asoslarini izohlang.",
   "Chidamlilik mutatsiya (nishon o'zgarishi) yoki gorizontal gen o'tishi (plazmida, transpozon, integron) orqali yuzaga keladi. Mexanizmlar: antibiotikni parchalovchi ferment (beta-laktamaza), nishonning o'zgarishi, dorini hujayradan chiqarish (efflyuks) va o'tkazuvchanlikning pasayishi.")

LQ("Gen muhandisligi usullari yordamida rekombinant mikroorganizmlar yaratish bosqichlarini tushuntiring va ularning tibbiyotdagi ahamiyatini izohlang.",
   "Bosqichlar: kerakli genni ajratib olish, vektorga (plazmida) joylash (restriktaza va ligaza yordamida), rekombinant DNKni bakteriyaga kiritish, selektsiya va ko'paytirish. Tibbiyotda - insulin, o'sish gormoni, interferon, rekombinant vaksinalar ishlab chiqarishda qo'llaniladi.")



H("Yiringli yallig'lanish kasalliklari")

LQ("Yiringli yallig'lanish nima va uning asosiy qo'zg'atuvchi mikroorganizmlari qaysilar?",
   "Yiringli yallig'lanish - to'qimada neytrofillar to'planib yiring hosil bo'lishi bilan kechadigan jarayon. Asosiy qo'zg'atuvchilar (piogen mikroblar): Staphylococcus aureus, Streptococcus pyogenes, Pseudomonas aeruginosa, Neisseria gonorrhoeae, ichak tayoqchasi.")

LQ("Staphylococcus aureus qanday yiringli kasalliklarni keltirib chiqaradi?",
   "Furunkul, karbunkul, abssess, flegmona, panaritsiy, mastit, yara infeksiyalari, osteomielit, pnevmoniya, endokardit va sepsis.")

LQ("Streptococcus pyogenes qanday yiringli yallig'lanish kasalliklariga sabab bo'lishi mumkin?",
   "Angina (tonzillit), skarlatina, rojа (qizil shamol), impetigo, flegmona, yara infeksiyasi, sepsis; shuningdek revmatizm va glomerulonefrit kabi asoratlar.")

LQ("Yiringli jarohat infeksiyalarida Pseudomonas aeruginosa ning ahamiyati nimada?",
   "Ko'k-yiring tayoqchasi shifoxona ichi infeksiyalari, kuyish va jarohat infeksiyalari qo'zg'atuvchisi; ko'p antibiotiklarga tabiiy chidamli, yiringni ko'kimtir rangga bo'yaydi va immuniteti past bemorlarda og'ir kechadi.")

LQ("Neisseria gonorrhoeae qaysi yiringli kasallikni keltirib chiqaradi?",
   "Gonoreya (so'zak) - jinsiy yo'l bilan yuqadigan, siydik-tanosil a'zolarining yiringli yallig'lanishi; yangi tug'ilganlarda ko'z shilliq qavati yallig'lanishi (blennoreya).")

LQ("Yiringli yallig'lanish jarayonida mikroorganizmlarning patogenlik omillari qanday rol o'ynaydi?",
   "Adgezinlar - yopishishni, kapsula - fagotsitozdan himoyani, fermentlar (koagulaza, gialuronidaza, leykotsidin) - to'qimaga tarqalish va himoyani buzishni, toksinlar - hujayralarni shikastlashni ta'minlaydi.")

LQ("Yiringli yallig'lanish kasalliklarini laboratoriyada aniqlash uchun qanday usullar qo'llaniladi?",
   "Yiringdan surtma tayyorlash va Gram bo'yash (mikroskopiya), bakteriologik ekish va sof kultura ajratish, identifikatsiya hamda antibiotikka sezuvchanlikni aniqlash (disk-diffuziya).")

LQ("Yiringli infeksiyalarda antibiotik tanlashda qaysi omillar hisobga olinadi?",
   "Qo'zg'atuvchi turi va uning antibiotikka sezuvchanligi (antibiotikogramma), infeksiya joyi va og'irligi, dorining to'qimaga o'tishi, bemor holati (allergiya, jigar/buyrak funksiyasi) va chidamlilik xavfi.")

LQ("Yiringli yallig'lanishning asoratlari qanday bo'lishi mumkin?",
   "Infeksiyaning tarqalishi: flegmona, abssess, sepsis, osteomielit, qondagi septik tarqalish (metastatik o'choqlar), septik shok.")

LQ("Yiringli infeksiyalarning oldini olish uchun qanday profilaktik choralar ko'riladi?",
   "Aseptika va antiseptika qoidalariga rioya, jarohatga o'z vaqtida ishlov berish, shaxsiy gigiyena, sterilizatsiya, shifoxona ichi infeksiyasi nazorati va immunitetni mustahkamlash.")


H("Disbakterioz")

LQ("Disbakterioz nima va u qanday sabablarga ko'ra rivojlanadi?",
   "Disbakterioz - normal mikrofloraning sifat va miqdoriy muvozanati buzilishi. Sabablari: uzoq muddatli antibiotikoterapiya, noto'g'ri ovqatlanish, immunitet pasayishi, ichak kasalliklari va stress.")

LQ("Ichak normal mikroflorasining asosiy vakillari qaysilar?",
   "Bifidobakteriyalar, laktobakteriyalar, normal E. coli, bakteroidlar, enterokokklar - ular ustun (asosiy) flora hisoblanadi.")

LQ("Disbakterioz rivojlanishida antibiotiklarning roli qanday?",
   "Keng ta'sir doirali antibiotiklar patogenlar bilan birga foydali normal florani ham nobud qiladi, natijada muvozanat buzilib, chidamli shartli-patogen mikroblar ko'payadi.")

LQ("Disbakteriozda qaysi mikroorganizmlar soni kamayadi?",
   "Foydali flora - bifidobakteriyalar va laktobakteriyalar soni kamayadi.")

LQ("Disbakteriozda qaysi shartli-patogen mikroorganizmlar ko'payishi mumkin?",
   "Candida (zamburug'), Clostridium difficile, Proteus, Klebsiella, patogen E. coli va stafilokokklar ko'payishi mumkin.")

LQ("Disbakteriozni aniqlash uchun qanday laboratoriya usullari qo'llaniladi?",
   "Najasni bakteriologik ekish (mikroflora tarkibini miqdoriy aniqlash), shuningdek zamonaviy molekulyar usullar (PZR) va koprologik tekshiruv.")

LQ("Disbakteriozni aniqlashda najasni bakteriologik tekshirish qanday amalga oshiriladi?",
   "Najas namunasi turli ozuqa muhitlariga ma'lum suyultirishlarda ekiladi, koloniyalar soni hisoblanadi va har bir mikrob guruhi miqdori (1 g najasdagi KOB) me'yor bilan solishtiriladi.")

LQ("Disbakteriozning asosiy klinik belgilariga nimalar kiradi?",
   "Ich ketishi yoki qabziyat, qorin shishi (meteorizm), qorin og'rig'i, ishtaha pasayishi, ko'ngil aynishi va vitaminlar yetishmovchiligi belgilari.")

LQ("Disbakteriozning oldini olish uchun qanday choralar ko'riladi?",
   "Antibiotiklarni faqat ko'rsatma bo'yicha qo'llash, to'g'ri va muvozanatli ovqatlanish, probiotik mahsulotlar iste'mol qilish va immunitetni mustahkamlash.")

LQ("Disbakteriozni davolashda qanday preparatlar qo'llaniladi?",
   "Probiotiklar (Lactobacillus, Bifidobacterium), prebiotiklar, sinbiotiklar, fermentlar va zarurat bo'lganda shartli-patogenga qarshi maqsadli vositalar.")



H("Umumiy virusologiya")

LQ("Viruslarning obligat hujayra ichki parazitlari deb atalishining molekulyar sababi nimada?",
   "Viruslarning o'z ribosomalari, fermentlari va energiya ishlab chiqarish tizimi (metabolizmi) yo'q. Shuning uchun ular faqat tirik hujayra ichida, uning oqsil sintez va energiya apparatidan foydalanib ko'paya oladi.")

LQ("Nima sababdan ayrim viruslar hujayrada latent infeksiya holatini hosil qiladi?",
   "Virus genomi hujayra genomiga integratsiyalanadi yoki faol ko'paymasdan saqlanadi; immun nazorat ostida 'jim' turadi va immunitet pasayganda yoki provokatsiya omillarida reaktivatsiyaga uchraydi.")

LQ("Nima sababdan RNK viruslari DNK viruslariga nisbatan tezroq mutatsiyaga uchraydi?",
   "RNK-polimeraza (replikaza) ning tuzatuvchi (proofreading) faolligi yo'q yoki juda past bo'lgani uchun replikatsiyada xatolar ko'p qoladi - bu yuqori mutatsiya tezligiga olib keladi.")

LQ("Viruslarning Baltimor tasnifi qaysi prinsipga asoslanadi?",
   "Virus genomining turi va iRNK (mRNK) sintezlash strategiyasiga asoslanadi (DNK/RNK, bir yoki ikki zanjirli, musbat/manfiy qutblanish) - jami 7 guruhga ajratiladi.")

LQ("Viruslarning lipoproteid qobig'i ularning tashqi muhitdagi barqarorligiga qanday ta'sir qiladi?",
   "Lipoproteid qobiqli (superkapsidli) viruslar tashqi muhitga, quritish, spirt va detergentlarga chidamsiz; qobiqsiz (yalang'och) viruslar esa barqarorroq va chidamliroq bo'ladi.")

LQ("Retroviruslarning asosiy biologik xususiyati nimada namoyon bo'ladi?",
   "Ular RNK genomli bo'lib, teskari transkriptaza yordamida RNK asosida DNK sintez qiladi va bu DNK xo'jayin genomiga (integraza orqali) qo'shiladi (masalan, OIV).")

LQ("Viruslarning tropizmi nimaga bog'liq?",
   "Virus tropizmi (ma'lum hujayra/to'qimani zararlash moyilligi) hujayra yuzasidagi spetsifik retseptorlar va virus sirt oqsillarining ularga mosligiga bog'liq (masalan, OIV CD4 retseptoriga).")

LQ("Virus infeksiyasi paytida sitopatik effekt nima sababdan yuzaga keladi?",
   "Virus hujayra metabolizmini buzadi, oqsil sintezini to'xtatadi, membrana va organoidlarni shikastlaydi, sinsitiy hosil qiladi yoki apoptozni qo'zg'aydi - natijada hujayra morfologiyasi o'zgaradi va nobud bo'ladi.")

LQ("Viruslarning antigenik o'zgaruvchanligi epidemiologik jihatdan qanday ahamiyatga ega?",
   "Antigen dreyf va shift natijasida yangi shtammlar paydo bo'ladi; aholida mavjud immunitet ta'sir qilmaydi, epidemiya/pandemiya kelib chiqadi va vaksinani muntazam yangilashni talab qiladi.")

LQ("Viruslarning kapsid tuzilishi qanday biologik vazifalarni bajaradi?",
   "Kapsid nuklein kislotani himoya qiladi, hujayra retseptoriga yopishish va genomni kiritishni ta'minlaydi, antigen xususiyatini belgilaydi va virus zarrasi (virion) shaklini hosil qiladi.")


H("Mikozlar (zamburug' kasalliklari)")

LQ("Mikozlar nima?",
   "Mikozlar - patogen yoki shartli-patogen zamburug'lar (achitqi va mog'or zamburug'lari) chaqiradigan kasalliklar.")

LQ("Odamlarda uchraydigan asosiy zamburug' kasalliklari qanday guruhlarga bo'linadi?",
   "Yuza mikozlar (terining shox qatlami, soch), dermatomikozlar (teri, soch, tirnoq), teri osti mikozlari, tizimli (chuqur) mikozlar va opportunistik mikozlar.")

LQ("Zamburug' kasalliklarini laboratoriyada aniqlashning asosiy usullari qaysilar?",
   "Mikroskopik (to'g'ridan-to'g'ri preparat), kulturologik (Saburo muhitida ekish), serologik, allergologik (teri sinamasi) va molekulyar (PZR) usullar.")

LQ("Zamburug'larni mikroskopik tekshirish uchun qanday preparatlar tayyorlanadi?",
   "Materialni (qipiq, soch, tirnoq) 10-20 % KOH eritmasida tindirilgan ('ezilgan tomchi') preparat, shuningdek bo'yalgan surtmalar (Gram, kaliy gidroksid + siyoh, PAS bo'yash) tayyorlanadi.")

LQ("Zamburug'larni o'stirish uchun qaysi oziq muhitlari qo'llaniladi?",
   "Asosan Saburo (Sabouraud) muhiti, shuningdek susl-agar va antibiotik qo'shilgan tanlovchi muhitlar.")

LQ("Dermatomikozlar qo'zg'atuvchilari qaysi zamburug'lar guruhiga kiradi?",
   "Dermatofitlar - Trichophyton, Microsporum va Epidermophyton turkumlari.")

LQ("Kandidoz kasalligini qaysi zamburug' qo'zg'atadi?",
   "Achitqisimon zamburug' Candida albicans (va boshqa Candida turlari).")

LQ("Zamburug' kasalliklarida serologik diagnostika nimaga asoslanadi?",
   "Qondagi zamburug'ga qarshi antitanalar yoki zamburug' antigenlarini (masalan, mannan, galaktomannan) antigen-antitana reaksiyalari (IFA va boshq.) yordamida aniqlashga.")

LQ("Mikozlarning oldini olish uchun qanday profilaktik choralar ko'riladi?",
   "Shaxsiy gigiyena, terini quruq va toza tutish, jamoat joylarida (hammom, basseyn) ehtiyot bo'lish, umumiy buyumlardan foydalanmaslik, immunitetni mustahkamlash va asossiz antibiotik qabulidan saqlanish.")

LQ("Zamburug' kasalliklarini davolashda qanday dorilar qo'llaniladi?",
   "Zamburug'ga qarshi (antimikotik) preparatlar: nistatin, flukonazol, ketokonazol, itrakonazol, amfoteritsin B, terbinafin va mahalliy malhamlar.")

LQ("Zamburug'larning mikroorganizmlar orasidagi o'rni qanday?",
   "Zamburug'lar - eukariot mikroorganizmlar (haqiqiy yadroli, hujayra devori xitin/glyukandan); ular bakteriya (prokariot) va viruslardan tuzilishi bilan keskin farq qiladi.")

LQ("Patogen va shartli patogen zamburug'lar o'rtasidagi farq nimada?",
   "Patogen zamburug'lar sog'lom odamda ham kasallik chaqiradi; shartli-patogenlar (masalan, Candida) faqat immunitet pasayganda yoki muvozanat buzilganda kasallik keltirib chiqaradi.")

LQ("Zamburug'larning morfologik shakllari qanday bo'ladi?",
   "Achitqisimon (bir hujayrali, kurtaklanib ko'payadi), ipsimon (mitseliy/gifalar hosil qiluvchi mog'orlar) va ikki shaklli (dimorf) zamburug'lar.")

LQ("Zamburug'larning sporalarining ahamiyati nimada?",
   "Sporalar ko'payish va tarqalish vositasi, noqulay sharoitda saqlanishni ta'minlaydi; ular yuqumlilik va diagnostik (turni aniqlash) jihatidan muhim.")

LQ("Dermatomikozlarni aniqlash uchun qanday laboratoriya materiallari olinadi?",
   "Zararlangan joydan teri qipig'i (qirindi), soch va tirnoq bo'laklari olinadi.")

LQ("Zamburug' kasalliklarini aniqlashda lyuminestsent diagnostika qanday qo'llaniladi?",
   "Vud lampasi (UB nur) ostida zararlangan soch va teri ba'zi dermatofitlarda (Microsporum) o'ziga xos yashil-yorug' tovlanish beradi - bu tezkor skrining usuli.")

LQ("Zamburug' koloniyalarining oziq muhitida o'sish xususiyatlari qanday baholanadi?",
   "Koloniya shakli, rangi (yuzasi va orqasi), yuza tuzilishi (pushti, baxmal, donador), o'sish tezligi va mikroskopik tuzilishi (gifalar, sporalar) bo'yicha baholanadi.")

LQ("Kandidoz kasalligida laboratoriya tekshiruvlari qanday o'tkaziladi?",
   "Materialdan (shilliq qavat surtmasi, balg'am, najas) mikroskopiya - kurtaklanuvchi achitqi hujayralari va psevdomitseliy aniqlanadi, Saburo muhitida ekiladi va miqdoriy baholanadi.")

LQ("Tizimli mikozlar qaysi organlarni ko'proq zararlaydi?",
   "Ichki organlar: o'pka, jigar, taloq, markaziy asab tizimi, suyak va boshqa to'qimalar (ayniqsa immuniteti pasaygan bemorlarda).")

LQ("Mikozlarning umumiy profilaktikasi qanday tashkil etiladi?",
   "Shaxsiy va jamoat gigiyenasi, sanitar nazorat, kasallarni o'z vaqtida aniqlash va davolash, immunitetni mustahkamlash, antibiotik va gormonlardan oqilona foydalanish.")



H("Mikroorganizmlarni genetik (molekulyar) identifikatsiya qilish")

LQ("Mikroorganizmlarni aniqlashda genetik tahlil usullarining ahamiyati nimada?",
   "Ular o'stirish qiyin bo'lgan yoki sekin o'sadigan mikroblarni ham aniqlaydi, yuqori aniqlik va tezlik beradi, turlar orasidagi qarindoshlikni belgilaydi va chidamlilik genlarini topishga imkon yaratadi.")

LQ("Arxeya va bakteriyalarni aniqlashda eng ko'p qo'llaniladigan gen qaysi va nima uchun aynan shu gen ishlatiladi?",
   "16S rRNK geni. U barcha prokariotlarda mavjud, konservativ (turg'un) hamda o'zgaruvchan qismlarga ega bo'lgani uchun turlarni aniqlash va filogenetik tahlilda 'molekulyar soat' sifatida ishlatiladi.")

LQ("PCR (polimeraza zanjir reaksiyasi) usuli gen tahlilida qanday rol o'ynaydi?",
   "PZR ma'lum DNK qismini ko'p marta nusxalab (amplifikatsiya) ko'paytiradi, shu orqali juda kam miqdordagi genetik materialni ham aniqlash va keyingi tahlil (sekvenirlash) uchun yetarli miqdor olish imkonini beradi.")

LQ("Bioinformatika arxeya va bakteriyalarni aniqlash jarayonida qanday vazifani bajaradi?",
   "Sekvenirlangan genetik ketma-ketliklarni qayta ishlash, ma'lumotlar bazalari bilan solishtirish, filogenetik daraxt qurish va turni aniqlashda hisoblash-tahliliy vazifani bajaradi.")

LQ("Internetdagi genetik ma'lumotlar bazalari mikroorganizmlarni aniqlashda qanday yordam beradi?",
   "GenBank, EzBioCloud, BLAST kabi bazalar aniqlangan ketma-ketlikni ma'lum mikroorganizmlar ketma-ketligi bilan solishtirib, turni tez va aniq identifikatsiya qilishga yordam beradi.")

LQ("DNK sekvensiyasi nima va mikroorganizmlarni identifikatsiya qilishda qanday qo'llaniladi?",
   "DNK sekvenirlash - nukleotidlar ketma-ketligini aniqlash. 16S rRNK yoki butun genom ketma-ketligi o'qib, bazalardagi ma'lum turlar bilan solishtiriladi va mikroorganizm aniq identifikatsiya qilinadi.")

LQ("Filogenetik tahlil nima va u bakteriya hamda arxeyalarning evolyutsion qarindoshligini aniqlashda qanday ishlatiladi?",
   "Filogenetik tahlil genetik ketma-ketliklar o'xshashligi asosida organizmlarning evolyutsion aloqalarini o'rganadi va filogenetik daraxt ko'rinishida tasvirlaydi - qarindoshlik darajasini ko'rsatadi.")

LQ("Metagenomika usuli nima va u tabiiy muhitdagi mikroorganizmlarni o'rganishda qanday qo'llaniladi?",
   "Metagenomika - namunadagi (tuproq, suv, ichak) barcha mikroorganizmlar genetik materialini, ularni alohida o'stirmasdan, birgalikda tahlil qilish usuli; mikrob jamoasi tarkibi va xilma-xilligini aniqlaydi.")

LQ("Arxeya va bakteriyalarni genetik darajada farqlashning asosiy mezonlari qanday?",
   "16S rRNK ketma-ketligidagi farqlar, hujayra devori tarkibi (arxeyalarda peptidoglikan yo'q), membrana lipidlari tuzilishi va ba'zi genlar (RNK-polimeraza, ribosoma oqsillari) tuzilishidagi farqlar.")

LQ("Kompyuter texnologiyalari va bioinformatik dasturlardan foydalanish mikrobiologiya tadqiqotlariga qanday afzalliklar beradi?",
   "Katta hajmdagi genetik ma'lumotlarni tez qayta ishlash, aniq identifikatsiya, epidemiologik kuzatuv, yangi turlarni topish va antibiotikka chidamlilik genlarini bashorat qilish imkonini beradi.")


H("Sterilizatsiya, aseptika va antiseptika")

LQ("Sterilizatsiya tushunchasi va uning dezinfeksiyadan asosiy farqi nimada?",
   "Sterilizatsiya - barcha mikroorganizmlar va ularning sporalarini to'liq yo'q qilish. Dezinfeksiya esa asosan patogen mikroblarning vegetativ shakllarini yo'qotadi, sporalar saqlanib qolishi mumkin.")

LQ("Issiqlik orqali sterilizatsiyaning turlari va ularning biologik ta'sir mexanizmini tushuntiring.",
   "Quruq issiqlik (160-180 C) va nam issiqlik (avtoklav, oqar bug', qaynatish). Mexanizmi: oqsillarning denaturatsiyasi, fermentlar inaktivatsiyasi va hujayra tuzilmalarining buzilishi natijasida mikroblar nobud bo'ladi.")

LQ("Avtoklav apparatining ishlash prinsipi va sterilizatsiya jarayonidagi asosiy parametrlarni tushuntiring.",
   "Avtoklav yuqori bosim ostida to'yingan bug' bilan ishlaydi. Standart rejim: 1 atm (1,1 kgf/sm2) bosimda 120-121 C da 15-20 daqiqa; bosim haroratni ko'taradi va bug' oqsillarni denaturatsiya qilib sporalarni ham yo'q qiladi.")

LQ("Quruq havo sterilizatorining ishlash prinsipi va qo'llanilish sohalari qanday?",
   "Quruq qizdirilgan havo (160 C da 1 soat yoki 180 C da 30 daqiqa) bilan ishlaydi. Shisha idishlar, metall asboblar, Petri kosachalari va boshqa issiqqa chidamli, namlikka beriluvchan bo'lmagan buyumlarni sterilizatsiya qiladi.")

LQ("Filtrlash orqali sterilizatsiya usulining mohiyati va qaysi holatlarda qo'llanilishini tushuntiring.",
   "Suyuqlik yoki gaz mayda teshikli (0,22 mkm) membrana filtridan o'tkazilib, mikroblar ushlab qolinadi. Issiqqa chidamsiz materiallar - zardob, vitamin eritmalari, antibiotik va ozuqa muhiti komponentlarini sterilizatsiya qilishda ishlatiladi.")

LQ("Gazli sterilizatsiya qanday amalga oshiriladi va uning afzalliklari nimada?",
   "Maxsus kamerada etilen oksidi yoki formaldegid gazi bilan amalga oshiriladi. Afzalligi: past haroratda o'tkaziladi, shuning uchun issiqqa chidamsiz materiallarni (plastik, optik va elektron asboblar) sterilizatsiya qilishga mos.")

LQ("Aseptika tushunchasi va uning tibbiyot amaliyotidagi asosiy prinsiplari qanday?",
   "Aseptika - mikroblarning jarohat, to'qima yoki materialga tushishining oldini olish choralari majmui. Prinsiplari: barcha kontaktdagi narsalar steril bo'lishi, steril va nosteril zonalarni ajratish, ish joyi va havoning tozaligini ta'minlash.")

LQ("Antiseptika tushunchasi va uning asosiy turlarini tushuntiring.",
   "Antiseptika - jarohat, to'qima yoki teridagi mikroblarni yo'qotish yoki kamaytirishga qaratilgan choralar. Turlari: mexanik, fizik, kimyoviy va biologik antiseptika.")

LQ("Aseptika va antiseptika birgalikda qo'llanilganda qanday natija beradi?",
   "Mikroblar tushishining oldini olish (aseptika) va mavjudlarini yo'qotish (antiseptika) birga qo'llanilganda jarohat infeksiyasi xavfi keskin kamayadi va davolanish samarali bo'ladi.")

LQ("Tibbiyot muassasalarida sterilizatsiya jarayonini nazorat qilish usullarini tushuntiring.",
   "Fizikaviy (harorat, bosim, vaqtni o'lchash), kimyoviy (rang o'zgartiruvchi indikatorlar/lentalar) va biologik (sporali test-kulturalar) nazorat usullari yordamida sterilizatsiya samaradorligi tekshiriladi.")



H("Suyuq va qattiq muhitlarda o'sishni baholash")

LQ("Suyuq oziq muhitlarda mikroorganizmlarning ko'payishini aniqlashning qanday usullari mavjud?",
   "Loyqalanishni o'lchash (nefelometriya/turbidimetriya), optik zichlikni spektrofotometrda aniqlash, tirik hujayralarni ekib koloniyalar sonini (KOB) hisoblash, sanash kameralarida bevosita sanash va quruq biomassa o'lchash.")

LQ("Mikroorganizmlarning suyuq muhitdagi o'sish egri chizig'ining asosiy fazalarini tushuntiring.",
   "Lag-faza (moslashuv, ko'payish yo'q), log (eksponensial) faza - jadal ko'payish, statsionar faza - ko'payish va o'lim muvozanati (oziq tugaydi, mahsulot to'planadi), o'lim (regress) fazasi - hujayralar nobud bo'ladi.")

LQ("Bakteriyalarning suyuq muhitdagi o'sishini nefelometriya (turbidimetrik) usuli yordamida baholash prinsipini izohlang.",
   "Mikroblar ko'paygan sari muhit loyqalanadi va yorug'likni ko'proq sochadi/yutadi. Yorug'lik o'tishi (optik zichlik) o'lchanib, loyqalik darajasi bo'yicha hujayralar soni baholanadi.")

LQ("Qattiq oziq muhitlarda mikroorganizmlar koloniyalarining morfologik xususiyatlarini tahlil qilishning ahamiyati nimada?",
   "Koloniya shakli, o'lchami, rangi, cheti va profili turlarga xos bo'lib, qo'zg'atuvchini dastlabki identifikatsiya qilishga va sof kulturani ajratishga yordam beradi.")

LQ("Koch usuli (chuqur ekish) va sirtga ekish usullari o'rtasidagi farqni tushuntiring.",
   "Koch usulida namuna eritilgan agar bilan aralashtirilib qotiriladi - koloniyalar muhit chuqurligida ham o'sadi (anaerob va miqdoriy hisob uchun qulay). Sirtga ekishda namuna qotgan agar yuzasiga shpatel bilan tarqatiladi - koloniyalar yuzada o'sib, ajratishga qulay bo'ladi.")

LQ("Qattiq oziq muhitida o'sgan koloniyalarni hisoblash orqali namuna tarkibidagi tirik mikroorganizmlar sonini (KOB/ml) aniqlash bosqichlarini bayon qiling.",
   "Namuna ketma-ket o'n barobardan suyultiriladi, ma'lum hajm muhitga ekiladi va inkubatsiya qilinadi; o'sgan koloniyalar (30-300 ta) sanaladi va suyultirish koeffitsiyentiga ko'paytirib, 1 ml dagi KOB hisoblanadi.")

LQ("Nima sababdan ba'zi bakteriyalar qattiq muhitda silliq (S-forma) va ba'zilari g'adir-budur (R-forma) koloniyalar hosil qiladi? Bu o'zgarishlarning diagnostik ahamiyati bormi?",
   "S-forma kapsula/to'liq LPSli, virulent shtammlarga xos; R-forma kapsulasiz, ko'pincha kam virulent yoki o'zgargan shtammlarga xos. S-R o'zgarishi diagnostik va virulentlikni baholashda ahamiyatga ega (ba'zi turlarda R-forma virulentroq - masalan, sil).")

LQ("Suyuq muhitda mikroorganizmlar o'sishi natijasida muhitning qanday fizik-kimyoviy xususiyatlari o'zgaradi va bu o'zgarishlarni qanday baholash mumkin?",
   "Loyqalik ortadi, pH o'zgaradi (kislota yoki ishqor hosil bo'lishi), rang o'zgaradi (indikatorli muhitda), gaz va cho'kma/parda hosil bo'ladi; bularni vizual, pH-metr va spektrofotometr yordamida baholanadi.")

LQ("Anaerob mikroorganizmlarni qattiq oziq muhitida o'stirish uchun qanday maxsus shart-sharoitlar yaratiladi?",
   "Anaerostat yoki gaz paketli idishda kislorodni chiqarib tashlash, muhitga reduktorlar (tioglikolat, sistein) qo'shish, kislorod indikatorlaridan foydalanish va maxsus muhitlar (Kitt-Tarossi) ishlatish.")

LQ("Sifatli va miqdoriy ekish usullari o'rtasidagi farqni amaliy misollar bilan tushuntiring.",
   "Sifatli ekish - qo'zg'atuvchi bor-yo'qligini va turini aniqlaydi (masalan, najasdan salmonella ajratish). Miqdoriy ekish - mikroblar sonini (KOB) hisoblaydi (masalan, siydikni ekib bakteriuriya darajasini yoki suvdagi mikrob sonini aniqlash).")

LQ("Ko'pchilik mikroorganizmlar uchun asosiy tabiiy yashash muhiti hisoblangan mikroflora qaysi va uning xususiyatlari nimalardan iborat?",
   "Tuproq mikroflorasi - mikroorganizmlarga eng boy tabiiy muhit. U organik moddalarning parchalanishi, azot va uglerod aylanishini ta'minlaydi; xilma-xil bakteriyalar, zamburug'lar va aktinomitsetlardan iborat.")


H("Antibiotikka sezuvchanlikni aniqlash (disk-diffuziya usuli)")

LQ("Disk-diffuziya usulining asosiy prinsipini tushuntiring. Antibiotikning mikroorganizmga ta'siri qanday mexanizm asosida baholanadi?",
   "Antibiotik singdirilgan disk agar yuzasiga qo'yiladi; antibiotik agarga diffuziyalanib, disk atrofida konsentratsiya gradienti hosil qiladi. Sezgir bakteriya o'smaydi va disk atrofida tiniq ingibitsiya (o'sishni to'xtatish) zonasi paydo bo'ladi; zona diametri ta'sir darajasini ko'rsatadi.")

LQ("Disk-diffuziya usulini o'tkazish uchun qanday oziq muhit tanlanadi va nima uchun aynan shu muhit standart hisoblanadi?",
   "Myuller-Hinton agar. U tarkibi standart, antibiotik diffuziyasini yaxshi ta'minlaydi, ko'pchilik bakteriyalar o'sishiga mos va antagonistlar (masalan, sulfanilamid ingibitorlari) miqdori nazoratlangani uchun xalqaro standart hisoblanadi.")

LQ("Antibiotikli disklarni ekilgan bakteriyalar yuzasiga joylashtirishdan oldin muhit yuzasiga mikroorganizm suspenziyasini qanday qilib standart (0.5 McFarland) bo'yicha ekish kerak?",
   "Bakteriya suspenziyasi 0,5 McFarland standartiga (taxminan 1,5x10^8 KOB/ml) moslanadi, tampon bilan agar yuzasiga uch yo'nalishda bir tekis (gazon) ekiladi, 3-5 daqiqa quritilib, so'ng disklar qo'yiladi.")

LQ("Inkubatsiyadan so'ng antibiotik disklari atrofida hosil bo'lgan steril zona diametri qanday o'lchanadi? Zona chegarasi aniq ko'rinmasa nima qilish kerak?",
   "Zona diametri lineyka/kronsirkul bilan kosacha orqa tomonidan, mm da o'lchanadi. Chegara noaniq bo'lsa (mayda koloniyalar) yorug'likka tutib, koloniyalar mutlaqo bo'lmagan chegaragacha o'lchanadi; ba'zi hollarda mayda koloniyalar e'tiborga olinmaydi (mexanizmga qarab).")

LQ("Olingan zona diametrlarini baholashda qanday me'yoriy jadvallar dan foydalaniladi va ular asosida mikroorganizm qanday toifalarga ajratiladi?",
   "CLSI yoki EUCAST standart jadvallaridan foydalaniladi. Zona diametriga ko'ra mikroorganizm sezgir (S), oraliq (I) va rezistent (R) toifalarga ajratiladi.")

LQ("Disk-diffuziya usulining ishonchliligiga ta'sir qiluvchi omillarni sanab bering.",
   "Agar qalinligi va pH, namlik, inokulyat zichligi, disklar orasidagi va chetdan masofa, inkubatsiya harorati va vaqti, disklarning saqlanishi va antibiotik konsentratsiyasi.")

LQ("Ba'zi antibiotiklar (masalan, polimiksinlar) disk atrofida aniq zona hosil qilmaydi yoki juda kichik zona beradi. Buning sababi nimada va bu holatda sezuvchanlikni qanday aniqlash mumkin?",
   "Yirik molekulyar og'irlikdagi (polimiksinlar) antibiotiklar agarda yomon diffuziyalanadi, shuning uchun zona kichik bo'ladi. Bunday hollarda suyultirish usuli bilan MIK (minimal ingibitsiyalovchi konsentratsiya) aniqlanadi.")

LQ("Disk-diffuziya usuli yordamida beta-laktamaza ishlab chiqaruvchi shtammlarni aniqlash uchun qanday maxsus disklar qo'llaniladi?",
   "Beta-laktamaza ingibitori qo'shilgan kombinatsiyalangan disklar (masalan, amoksitsillin + klavulan kislota) va kengaytirilgan spektrli beta-laktamaza (ESBL) ni aniqlovchi maxsus disklar (sefalosporin +/- klavulanat) ishlatiladi.")

LQ("Amaliy mashg'ulotda bir xil antibiotikli disk atrofida turli bakteriyalarda har xil o'lchamdagi zonalar hosil bo'ldi. Bu natijalarni qanday izohlaysiz?",
   "Zona qancha katta bo'lsa, bakteriya shu antibiotikka shuncha sezgir; kichik zona yoki uning yo'qligi chidamlilikni bildiradi. Demak, bakteriyalar antibiotikka turlicha sezuvchanlikka ega.")

LQ("Disk-diffuziya usulining E-test (gradiyentli strips) usulidan afzalliklari va kamchiliklarini solishtiring. Qaysi holatda E-test qo'llash maqsadga muvofiq?",
   "Disk-diffuziya arzon, oson, ammo faqat sifatli (S/I/R) natija beradi. E-test esa aniq MIK qiymatini beradi (miqdoriy), lekin qimmat. E-test og'ir infeksiyalarda, oraliq natijalarda yoki aniq doza zarur bo'lganda qo'llaniladi.")



H("Tuproq, suv va havo mikroflorasi")

LQ("Tuproq mikroflorasini o'rganishda mikroorganizmlarni ajratib olish uchun qanday laboratoriya usullaridan foydalaniladi va bu jarayonda tuproq namunasi qanday tayyorlanadi?",
   "Tuproq namunasi steril sharoitda olinib, ma'lum miqdori steril fiziologik eritmada suspenziya qilinadi va ketma-ket suyultiriladi. So'ng turli ozuqa muhitlariga ekiladi, koloniyalar sanaladi va ajratib olinadi (suyultirish va ekish usuli).")

LQ("Suv mikroflorasining sanitar ko'rsatkichlari nima uchun muhim hisoblanadi?",
   "Ular suvning najas bilan ifloslanganligini va patogenlar bo'lishi ehtimolini ko'rsatadi, ya'ni suvning ichishga yaroqliligi va epidemiologik xavfsizligini baholashga imkon beradi.")

LQ("Suv mikroflorasini laboratoriyada tekshirishda suvning sanitar holatini aniqlash uchun qanday usul qo'llaniladi va qaysi mikroorganizmlar indikator sifatida hisoblanadi?",
   "Umumiy mikrob soni (OMCh) va koliform bakteriyalar (koli-titr, koli-indeks) membranali filtrlash yoki ekish usuli bilan aniqlanadi. Indikator sifatida ichak tayoqchasi (E. coli) va boshqa koliform bakteriyalar olinadi.")

LQ("Suvning maxsus mikroflorasiga qaysi organizmlar kiradi?",
   "Suvga tashqaridan tushadigan patogen va shartli-patogen mikroblar: ichak infeksiyasi qo'zg'atuvchilari (vibrionlar, salmonella, shigella), leptospiralar va boshqa kasallik chaqiruvchilar.")

LQ("Polisaprob zona nima va uning qanday xususiyatlari bor?",
   "Polisaprob zona - organik moddalar bilan kuchli ifloslangan suv hududi. Unda kislorod kam, chirituvchi va anaerob bakteriyalar hamda umumiy mikrob soni juda yuqori bo'ladi; suv sifati past.")

LQ("Havo mikroflorasi nima va uni laboratoriyada qanday usullar bilan o'rganish mumkin?",
   "Havo mikroflorasi - havodagi mikroorganizmlar (asosan vaqtinchalik, chang va tomchilarda). O'rganish usullari: sedimentatsion (Kox - cho'ktirish) va aspiratsion (apparatli, masalan Krotov apparati) usullar.")

LQ("Atrof-muhit obyektlarini sanitariya-bakteriologik jihatdan baholash nima uchun muhim va qanday maqsadlarni ko'zlaydi?",
   "U muhit (suv, havo, sirtlar, oziq-ovqat) ning mikrobiologik xavfsizligini aniqlaydi; maqsad - infeksiya manbalarini topish, ifloslanishni nazorat qilish va kasalliklar tarqalishining oldini olish.")

LQ("Aerozol nima?",
   "Aerozol - havoda muallaq turgan mayda suyuq tomchilar yoki qattiq zarrachalar tizimi; mikroblar shu tomchi/zarrachalarda saqlanib, havo-tomchi yo'li bilan infeksiya tarqalishiga sabab bo'ladi.")

LQ("Sedimentatsion (Kox usuli) usul qachon qo'llaniladi va uni qo'llashdan asosiy maqsad nima?",
   "Ochiq Petri kosachadagi muhitga havodan mikroblarning erkin cho'kishiga asoslangan oddiy usul. U havo mikrob ifloslanishini taxminiy baholash uchun, ayniqsa apparat bo'lmaganda yoki dastlabki nazoratda qo'llaniladi.")


H("Gram bo'yash usuli")

LQ("Gram bo'yash usulining asosiy bosqichlarini sanab bering va har bir bosqichning vazifasini tushuntiring.",
   "1) Kristall violet - barcha hujayralarni binafsha bo'yaydi; 2) Lyugol (yod) - bo'yoq bilan kompleks hosil qilib mahkamlaydi; 3) Spirt/aseton - rangsizlantirish (differensiatsiya); 4) Safranin (fuksin) - qayta bo'yash, rangsizlangan hujayralarni qizil qiladi.")

LQ("Nima sababdan gram-musbat bakteriyalar kristall violet bo'yoqni saqlab qoladi, gram-manfiy bakteriyalar esa safranin bilan qayta bo'yaladi?",
   "Gram-musbatlarda peptidoglikan qatlami qalin, spirt ta'sirida u zichlashib bo'yoq-yod kompleksini ushlab qoladi (binafsha). Gram-manfiylarda peptidoglikan yupqa, spirt tashqi lipid membranani eritib bo'yoqni chiqaradi, shuning uchun ular safranin bilan qizil bo'yaladi.")

LQ("Gram-musbat va gram-manfiy bakteriyalarning hujayra devori tuzilishidagi asosiy farqlarni izohlang.",
   "Gram-musbatlarda qalin peptidoglikan, teixoik va lipoteixoik kislotalar bor, tashqi membrana yo'q. Gram-manfiylarda yupqa peptidoglikan va ustida tashqi membrana (lipopolisaxarid - LPS, oqsillar) joylashgan.")

LQ("Laboratoriya sharoitida gram bo'yash natijasiga ta'sir qiluvchi xatolik omillarini sanab bering.",
   "Surtma qalinligi, eski kultura, ortiqcha yoki yetarli emas rangsizlantirish (spirt vaqti), bo'yoq sifati va konsentratsiyasi, fiksatsiya buzilishi, yuvish va quritishdagi xatolar.")

LQ("Gram-manfiy bakteriyalarning tashqi membranasi qanday komponentlardan tashkil topgan va ularning biologik ahamiyati nimada?",
   "Tashqi membrana fosfolipid, oqsillar (porinlar) va lipopolisaxarid (LPS) dan iborat. LPS - endotoksin (lipid A toksik), isitma va shokka sabab bo'ladi; porinlar moddalar o'tishini, membrana esa antibiotik va antiseptiklardan himoyani ta'minlaydi.")

LQ("Gram-musbat bakteriyalarga xos bo'lgan teixoik va lipoteixoik kislotalarning funksiyasini tushuntiring.",
   "Ular hujayra devori mustahkamligini, kationlar (Mg) bog'lanishini ta'minlaydi, adgeziya (yopishish) va antigen xususiyatlarida ishtirok etadi, immun javobni qo'zg'atishi mumkin.")

LQ("Gram bo'yash usuli mikrobiologik diagnostikada qanday klinik ahamiyatga ega?",
   "Bakteriyani tez (dastlabki) tasniflaydi (Gram +/-, shakli), empirik antibiotik tanlashga yo'naltiradi va keyingi identifikatsiya yo'nalishini belgilaydi.")

LQ("Gram bo'yash usulida spirt yoki asetondan foydalanishning maqsadi nima va bu jarayon qanday natija beradi?",
   "Bu - differensiatsiya (rangsizlantirish) bosqichi: gram-manfiy hujayralardan bo'yoqni yuvib chiqaradi, gram-musbatlarda esa saqlab qoladi. Bu bosqich aniq farqlash uchun hal qiluvchi va eng nozik qadam.")

LQ("Gram-musbat va gram-manfiy bakteriyalarning antibiotiklarga sezgirligi nima sababdan farq qiladi?",
   "Gram-manfiylardagi tashqi membrana ko'p antibiotiklar uchun to'siq bo'lib, ularga chidamlilik beradi; gram-musbatlarda esa bunday to'siq yo'q, shuning uchun penitsillin kabi dorilarga ko'proq sezgir.")

LQ("Mikroskop ostida gram-musbat kokklar va gram-manfiy tayoqchalarni qanday morfologik belgilariga qarab farqlash mumkin?",
   "Gram-musbat kokklar - binafsha-ko'k rangli, sharsimon (zanjir yoki uzum boshi shaklida); gram-manfiy tayoqchalar - qizil-pushti rangli, cho'zinchoq (tayoqcha) shaklida.")



H("Amaliy laboratoriya vaziyatlari va xatolar tahlili")

LQ("Nima sababdan Petri kosachasi qopqog'i to'liq ochilmay, faqat yarim ochiq holda ishlatiladi?",
   "Havodagi mikroblar muhitga tushib kontaminatsiya qilmasligi uchun; yarim ochiq holat sterillikni saqlab, ekishni amalga oshirish imkonini beradi.")

LQ("Agar bakterial ilmoq alanga ustida qizdirilgach sovutilmasdan muhitga tekkizilsa nima sodir bo'ladi?",
   "Qizigan ilmoq muhitdagi bakteriyalarni va olinayotgan namunani kuydirib nobud qiladi, natijada ekish noto'g'ri va natija yolg'on-manfiy bo'ladi; ilmoq avval sovitilishi kerak.")

LQ("Nutrient agar tayyorlangandan so'ng nega avtoklavlanadi?",
   "Muhitni begona mikroorganizmlar va sporalardan to'liq tozalash (sterilizatsiya) uchun; aks holda muhitning o'zida begona o'sish bo'lib, natijalar buziladi.")

LQ("Saburo muhitida bakteriya o'sib ketsa, bunga qanday sabab bo'lishi mumkin?",
   "Saburo zamburug'lar uchun mo'ljallangan (kislotali, antibiotiksiz). Bakteriya o'sgan bo'lsa - muhit antibiotiksiz tayyorlangan, pH noto'g'ri yoki namuna bakteriyalar bilan kuchli ifloslangan (kontaminatsiya) degani.")

LQ("Chapek muhitida bakteriya o'smasligi nimani ko'rsatadi?",
   "Chapek muhiti zamburug' va aktinomitsetlar uchun tanlovchi (elektiv); bakteriyaning o'smasligi muhitning tanlovchanligi to'g'ri ishlayotganini va zamburug'larni ajratishga moslab tayyorlanganini ko'rsatadi.")

LQ("Termostatda namlik past bo'lsa qanday muammo yuz beradi?",
   "Ozuqa muhiti qurib qoladi, agar yorilib/qotib qoladi, mikroblar o'sishi yomonlashadi va natijalar noto'g'ri bo'ladi.")

LQ("37 C o'rniga 25 C da inkubatsiya qilingan patogen bakteriya qanday o'sadi?",
   "Patogen bakteriyalar uchun optimal harorat tana harorati (37 C); 25 C da ular sekin o'sadi yoki umuman o'smaydi, natija kechikadi yoki yolg'on-manfiy bo'ladi.")

LQ("Laminar box ichida alanga yoqish nega taqiqlanadi?",
   "Alanga steril havo oqimini (laminar oqimni) buzadi, HEPA filtr va apparatga zarar yetkazishi, hatto yong'in/portlash xavfini tug'dirishi mumkin.")

LQ("Laminar box yoqilgach nega darhol ishlash mumkin emas?",
   "Havo oqimi barqarorlashishi va ish maydoni sterillanishi uchun vaqt kerak (odatda 15-30 daqiqa UB nur va ventilyatsiya bilan); shundan keyingina steril sharoit ta'minlanadi.")

LQ("Antibiotik disklarini bir-biriga juda yaqin qo'yish nimaga olib keladi?",
   "Qo'shni disklarning ingibitsiya zonalari ustma-ust tushadi, zonalarni aniq o'lchab bo'lmaydi va natija noto'g'ri talqin qilinadi.")

LQ("Nima sababdan antibiotik sezuvchanlik testida faqat sof kultura ishlatiladi?",
   "Aralash kulturada turli bakteriyalarning sezuvchanligi qo'shilib ketib, natijani noaniq qiladi; faqat sof kultura aniq va ishonchli antibiotikogramma beradi.")

LQ("Inhibitsiya zonasi notekis bo'lsa, bunga nima sabab bo'lishi mumkin?",
   "Inokulyat notekis ekilgan, agar yuzasi notekis yoki qalinligi har xil, disk noto'g'ri yopishgan, aralash kultura yoki rezistent submutant koloniyalar mavjudligi.")

LQ("UV nurlanish nega chuqur joylarni sterilizatsiya qila olmaydi?",
   "UB nur o'tkazuvchanligi past - u faqat sirtga va havoga ta'sir qiladi, materiallar ichiga, soya va chuqurliklarga o'ta olmaydi.")

LQ("Spirt bilan ho'l sirtni darhol artib tashlash nima uchun noto'g'ri?",
   "Spirtning ta'sir qilishi (mikroblarni o'ldirishi) uchun ma'lum vaqt (ekspozitsiya) kerak; darhol artib tashlansa, u oqsilni denaturatsiya qilishga ulgurmaydi va dezinfeksiya samarasiz bo'ladi.")

LQ("Avtoklavda sterilizatsiya qilingan muhit nega darhol ochilmaydi?",
   "Ichki bosim va harorat yuqori bo'lib, darhol ochilsa qaynab toshish, sapchish, kuyish xavfi bor; harorat va bosim xavfsiz darajagacha tushishi kutiladi.")

LQ("Agar avtoklav harorati 110 C bo'lsa, sterilizatsiya to'liq bo'ladimi?",
   "Yo'q. Standart sterilizatsiya 120-121 C talab qiladi; 110 C da chidamli sporalar nobud bo'lmaydi, sterilizatsiya to'liq bo'lmaydi.")

LQ("Dozator uchini bir necha marta ishlatish nimaga olib keladi?",
   "Krost-kontaminatsiya (namunalar aralashib ifloslanishi) - natijalar noto'g'ri bo'ladi; har bir namuna uchun toza steril uch ishlatilishi kerak.")

LQ("Dozatorni suyuqlik ichiga chuqur botirish nimaga olib keladi?",
   "Suyuqlik dozator korpusiga kirib uni ifloslantiradi, hajm aniqligi buziladi va keyingi namunalarga kontaminatsiya o'tadi.")

LQ("Yiring namunasi ochiq holda olib kelingan. Qanday xato yuz bergan?",
   "Aseptika qoidasi buzilgan - namuna steril yopiq idishda olib kelinishi kerak edi; ochiq namuna kontaminatsiyalangan va noto'g'ri natija beradi, shuningdek xavfsizlik buzilgan.")

LQ("Laboratoriyada qo'lqopsiz ishlagan talaba nimani buzgan bo'ladi?",
   "Biologik xavfsizlik va shaxsiy himoya qoidasini buzgan - infeksiya yuqishi va namunani ifloslantirish xavfi tug'iladi.")

LQ("Ish jarayonida stol yuzasi spirt bilan artildi, lekin ustiga darhol ish qurollari qo'yildi. Qanday xato qilindi?",
   "Spirtning ekspozitsiya (ta'sir) vaqti kutilmadi - dezinfeksiya tugamasdan asboblar qo'yilgani uchun sirt to'liq zararsizlanmagan bo'ladi.")

LQ("Nima sababdan ish jarayonida gaplashish, yo'talish va telefon ishlatish taqiqlanadi?",
   "Og'iz-burundan aerozol orqali mikroblar muhitga tushib kontaminatsiya qiladi, telefon esa qo'lni ifloslantiradi - sterillik va xavfsizlik buziladi.")

LQ("Nutrient agarda bakteriya koloniyalari juda mayda chiqdi. Sababini ayting.",
   "Inkubatsiya harorati/vaqti yetarli emas, muhit oziq moddalarga kambag'al, pH noto'g'ri yoki bakteriya bu muhitda yaxshi o'smaydi (ingibitor bo'lishi mumkin).")

LQ("Saburo muhitida bakteriya koloniyalari paydo bo'lsa, talaba qanday xulosa qilishi kerak?",
   "Bu kontaminatsiya yoki muhitga antibiotik qo'shilmaganligini bildiradi; natija ishonchsiz, muhit qayta tayyorlanib tekshiruv takrorlanishi kerak.")

LQ("Chapek muhitida zamburug' yaxshi o'sdi, bakteriya o'smadi. Bu nimani isbotlaydi?",
   "Chapek muhitining tanlovchanligi (selektivligi) to'g'ri ishlayotganini - u zamburug'larni o'stirib, bakteriyalar o'sishini cheklashini isbotlaydi.")

LQ("Termostatda harorat o'zgarib turgani qanday oqibatga olib keladi?",
   "Mikroblar o'sishi notekis bo'ladi, ba'zilari sekin o'sadi yoki nobud bo'ladi, natijalar ishonchsiz va takrorlanmaydigan bo'lib qoladi.")

LQ("Nima sababdan patogen bakteriyalar ko'pincha 37 C da inkubatsiya qilinadi?",
   "37 C - inson tana harorati, ya'ni patogenlar uchun optimal o'sish harorati; bu sharoit organizmdagi holatga yaqin va eng yaxshi o'sishni ta'minlaydi.")

LQ("Laminar box ichida ish qurollari tartibsiz joylashtirildi. Qanday xavf tug'iladi?",
   "Havo oqimi (laminar oqim) buziladi, steril zona izdan chiqadi, kontaminatsiya xavfi ortadi va ish samaradorligi pasayadi.")

LQ("Laminar box filtrini vaqtida almashtirmaslik nimaga olib keladi?",
   "HEPA filtr to'lib, havoni to'liq tozalay olmaydi - steril havo ta'minlanmaydi va kontaminatsiya hamda xavfsizlik buzilishiga olib keladi.")

LQ("Disk-diffuziya testida inhibitsiya zonasi yo'q. Qanday xulosaga kelasiz?",
   "Bakteriya bu antibiotikka chidamli (rezistent) - antibiotik uning o'sishini to'xtata olmadi degan xulosaga kelinadi.")

LQ("Antibiotik diskini noto'g'ri saqlash nimaga olib keladi?",
   "Antibiotik faolligi pasayadi (namlik, harorat, yorug'lik ta'sirida), natijada zona kichik yoki yo'q bo'lib, yolg'on rezistentlik natijasi olinadi.")

LQ("Antibiotik testda aralash bakterial kultura ishlatilsa nima bo'ladi?",
   "Turli bakteriyalarning sezuvchanligi qo'shilib ketadi, zonalar aralash bo'ladi va natijani aniq talqin qilib bo'lmaydi - test noto'g'ri chiqadi.")

LQ("Avtoklavdan keyin muhit loyqa bo'lib qolgan. Sababi nimada?",
   "Sterilizatsiya rejimi buzilgan (kontaminatsiya saqlanib qolgan), muhit komponentlari cho'kkan yoki haddan tashqari qizdirilib oqsillar koagulyatsiyaga uchragan bo'lishi mumkin.")

LQ("Avtoklavda sterilizatsiya vaqtini qisqartirish nimaga olib keladi?",
   "Sterilizatsiya to'liq bo'lmaydi - chidamli mikroblar va sporalar tirik qoladi, muhit/asboblar steril bo'lmaydi.")

LQ("Nima uchun UV nurlanish tirik to'qimalarga qo'llanilmaydi?",
   "UB nur DNKni shikastlaydi, kuyish, ko'z va teri zararlanishi, hatto mutatsiya/saraton xavfini tug'diradi - shuning uchun tirik to'qimaga bevosita qo'llanilmaydi.")

LQ("96 % spirt bakteriya sporalariga nega ta'sir qilmaydi?",
   "Sporalar suvsiz, qattiq qobiqli va metabolik nofaol; bundan tashqari 96 % spirt oqsilni tez denaturatsiya qilib sirtda qobiq hosil qiladi va ichkariga o'ta olmaydi (70 % spirt vegetativ shakllarga samaraliroq).")

LQ("Bakterial ilmoqni stolga tekkizib keyin muhitga solish nimaga olib keladi?",
   "Stoldagi begona mikroblar ilmoqqa yuqib muhitga o'tadi - kontaminatsiya yuz beradi va natija noto'g'ri bo'ladi.")

LQ("Dozatorni tez qo'yib yuborish nimaga sabab bo'ladi?",
   "Suyuqlik aerozol/sachrash hosil qilib, hajm aniqligi buziladi va atrofga mikroblar tarqalib kontaminatsiyaga olib kelishi mumkin.")

LQ("Yiring namunasi sovuqda uzoq saqlandi. Qaysi bakteriyalar nobud bo'ladi?",
   "Sovuq va saqlashga chidamsiz nozik (talabchan) bakteriyalar - masalan, gonokokk (Neisseria gonorrhoeae), meningokokk va boshqa noziк qo'zg'atuvchilar nobud bo'ladi, shuning uchun namuna tezda yetkazilishi kerak.")
