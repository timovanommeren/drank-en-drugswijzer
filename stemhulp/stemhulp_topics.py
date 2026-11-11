import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
P = ['50PLUS','BBB','CDA','CU','D66','DENK','FvD','GroenLinks-PvdA','JA21','PVV','PvdD','SGP','SP','VVD','Volt']
DNPP = {'2025':{'50PLUS':'88767/7/50PLUS%20Verkiezingsprogramma%202025-2029.pdf','BBB':'88739/7/BBB%20Verkiezingsprogramma%20TK2025.pdf','CDA':'88765/7/CDA%20Verkiezingsprogramma%20TK%202025%20Definitief.pdf','CU':'88763/1/CU%20Verkiezingsprogramma%20TK%202025.pdf','D66':'88770/43/D66%20Verkiezingsprogramma%20TK%202025-2030.pdf','DENK':'88779/1/DENK%20Verkiezingsprogramma%20TK%202025.pdf','FvD':'88769/1/FVD%20Verkiezingsprogramma%20TK%202025.pdf','GroenLinks-PvdA':'88754/7/GL-PvdA%20Verkiezingsprogramma%20TK%202025-2029.pdf','JA21':'88762/7/JA21%20Verkiezingsprogramma%20TK%202025%20definitief.pdf','PVV':'88766/1/PVV%20Verkiezingsprogramma%20TK%202025.pdf','PvdD':'88761/7/PvdD%20Verkiezingsprogramma%20TK%202025.pdf','SGP':'88768/7/SGP%20Verkiezingsprogramma%20TK%202025-2029.pdf','SP':'88738/7/SP-verkiezingsprogramma-TK2025.pdf','VVD':'88735/1/VVD%20Verkiezingsprogramma%20TK%202025.pdf','Volt':'88740/13/Volt%20Verkiezingsprogramma%20TK%202025.pdf'},
        '2023':{'CDA':'87714/7/CDA%20Verkiezingsprogramma%202023-2027.pdf','CU':'87723/7/CU%20Verkiezingsprogramma%202023-2028.pdf','D66':'87786/7/D66%20Verkiezingsprogramma%202023-2027.pdf','DENK':'87815/7/DENK%20Verkiezingsprogramma%202023-2027.pdf','GroenLinks-PvdA':'87717/13/GL-PvdA%20Verkiezingsprogramma%202023-2027.pdf','JA21':'87715/7/JA21%20Verkiezingsprogramma%20TK%202023_A4_v2.pdf','BBB':'87720/7/BBB%20Verkiezingsprogramma%20TK%202023%20def.pdf','50PLUS':'87787/7/50PLUS%20Verkiezingsprogramma%202023-2027.pdf','VVD':'87710/7/VVD%20Verkiezingsprogramma%202023-2027.pdf'}}
def src(key, party):
    t, _, ref = key.partition(':')
    if t in ('M25','M23'):
        yr = '2025' if t=='M25' else '2023'
        return (f'verkiezingsprogramma {yr}', f'pdf p{ref}', f'https://dnpprepo.ub.rug.nl/{DNPP[yr][party]}' + (f'#page={ref}' if ref.isdigit() else ''))
    if t == 'SW':
        return ('StemWijzer 2025', 'stelling coffeeshops', 'https://ikformeer.nl/tweede-kamerverkiezingen-2025/partij/' + {'GroenLinks-PvdA':'groenlinks-pvda','CU':'christenunie'}.get(party, party.lower()))
    if t == 'CK':
        return ('Cannabis-Kieswijzer 2025', f'vraag {ref}', 'https://www.cannabis-kieswijzer.nl/verkiezingen/tweede-kamer-2025/')
    if t == 'V':
        return ('stemming Tweede Kamer', ref, f'https://www.tweedekamer.nl/zoeken?qry={ref}')
    return (t, ref, '')
VOTE_TITLE = {
 '2024Z03162':'Motie Claassen over het on hold zetten van het gehele experiment gesloten coffeeshopketen (verworpen)',
 '2026Z01615':'Amendement Bikker c.s. over een verlaging van de middelen voor het experiment gesloten coffeeshopketen (verworpen)',
 '2026Z08610':'Motie Bikker c.s. over een landelijk ingezetenencriterium bij coffeeshops (verworpen)',
 '2026Z08609':'Motie Bikker en Diederik van Dijk over een blowverbod in de publieke ruimte (verworpen)',
 '2026Z21042':'Motie Sneller c.s. over MDMA-therapie bij PTSS mogelijk maken voor een kleine groep met hoge urgentie (verworpen)',
 '2026Z18310':'Motie Faber over minimumstraffen voor strafbare feiten gelieerd aan drugs (verworpen)',
 '2026Z01854':'Motie Bikker c.s. over de campagne over de gevolgen van drugsgebruik voor criminaliteit en de samenleving voortzetten (aangenomen)',
 '2024Z02000':'Gewijzigde motie Bikker c.s. over een landelijke campagne om drugsgebruikers te confronteren met de gevolgen van drugsgebruik voor de samenleving (aangenomen)',
 '2026Z08606':'Motie Faber over drugsgebruik niet langer normaliseren (verworpen)',
 '2024Z03214':'Motie Dobbe en Slagt-Tichelman over een algeheel verbod instellen op reclame voor alcohol (verworpen)',
 '2024Z03372':'Gewijzigde motie D. Jansen en Krul over in kaart brengen of en hoe alcoholmarketing via wetgeving beperkt of verboden kan worden voor kwetsbare groepen (aangenomen)',
 '2024Z21212':'Gewijzigde motie D. Jansen en Krul over onderzoek naar een voorstel om de leeftijdsgrens voor nicotineproducten vanaf 2028 stapsgewijs te verhogen (verworpen)',
 '2024Z20944':'Motie Krul en D. Jansen over onderzoek naar een verbod op de verkoop van nicotinehoudende producten aan mensen geboren op of na een bepaalde datum (aangenomen)',
 '2025Z02093':'Motie D. Jansen c.s. over de verkoop van nicotineproducten vanaf 2028 voorbehouden aan enkel tabaksspeciaalzaken (aangenomen)',
 '2025Z11860':'Motie Crijns over afzien van verdere beperkingen op locaties voor verkoop van tabak (verworpen)',
 '2024Z18359':'Motie Vijlbrief c.s. over een verhoging van de tabaksaccijnzen op sigaretten (verworpen)',
 '2025Z20503':'Motie F. Jansen en Vermeer over de meest recente verhoging van de accijns op tabak terugdraaien (verworpen)',
 '2024Z08199':'Motie D. Jansen c.s. over het zo snel mogelijk verbieden van wegwerp-e-sigaretten (verworpen)',
 '2024Z09825':'Motie D. Jansen en Krul over zo snel mogelijk wegwerp-e-sigaretten verbieden (aangenomen)',
 '2026Z08615':'Motie Sneller over een gecombineerde beleidslogica voor effectief drugsbeleid, gericht op zowel veiligheid als gezondheid (aangenomen)',
 '2024Z20947':'Motie Slagt-Tichelman en Krul over het rook- en vapeverbod uitbreiden naar sportterreinen, speeltuinen, kinderopvanglocaties, dagattracties en openbare ruimtes (aangenomen)',
}
def votes(num, voor, tegen):
    d = {}
    for p in voor: d[p] = ('eens', 'V:'+num, 'voor: '+VOTE_TITLE[num], '')
    for p in tegen: d[p] = ('oneens', 'V:'+num, 'tegen: '+VOTE_TITLE[num], '')
    return d
T = []
def topic(tid, substance, label, statement, cells): T.append((tid, substance, label, statement, cells))

# ---------- CANNABIS
topic('T01','cannabis','Legalisering cannabisketen','De teelt en verkoop van cannabis moet volledig legaal en gereguleerd worden.',{
 '50PLUS':('eens','SW','De in en verkoop moet goed gereguleerd worden. Bij verbod wordt de illegaliteit groter.','Oneens met verbod op coffeeshops'),
 'BBB':('eens','SW','We willen inkoop én verkoop via coffeeshops legaliseren','Bij voorkeur Europees geregeld, met genoeg politiecapaciteit'),
 'CDA':('oneens','SW','Het CDA wil stoppen met het wietexperiment','Eens met verbod op inkoop en verkoop door coffeeshops'),
 'CU':('oneens','M25:37','Alle coffeeshops dicht Er komt een einde aan het gedoogbeleid van soft-drugs.',''),
 'D66':('eens','M25:33','Door softdrugs en XTC te legaliseren, halen we de handel en productie uit criminele handen',''),
 'DENK':('neutraal','SW','Een totaalverbod op de inkoop en verkoop door coffeeshops leidt tot méér overlast en criminaliteit.','Tegen verbod én tegen legalisering (2023: "Legalisering van drugs is voor ons onbespreekbaar."); coffeeshops strenger reguleren en uit woonwijken'),
 'FvD':('eens','M25:61','We legaliseren de hele keten van softdrugs — van productie tot verkoop',''),
 'GroenLinks-PvdA':('eens','M25:115','We legaliseren softdrugs en breiden de lijst van softdrugs uit met MDMA.',''),
 'JA21':('eens','M25:18','De huidige situatie dat coffeeshops illegaal worden bevoorraad werkt criminaliteit in [de hand].','2023: "Wij willen toewerken naar een verstandige, stapsgewijze legalisering van softdrugs."; drempel om te beginnen moet hoog blijven'),
 'PVV':('oneens','SW','De PVV is tegen het gebruik van en handel in drugs.','Eens met verbod op coffeeshops'),
 'PvdD':('eens','M25:70','Gebruik en de productie van softdrugs wordt gelegaliseerd, zodat teelt legaal wordt en er accijns over kan worden geheven.',''),
 'SGP':('oneens','M25:27','Coffeeshops gaan dicht.',''),
 'SP':('eens','M25:53','Softdrugs gaan we reguleren en legaliseren.',''),
 'VVD':('neutraal','M25:55','We wachten de resultaten van het experiment gesloten coffeeshopketen af, voordat we een definitief besluit nemen over het vervolg hiervan.',''),
 'Volt':('eens','CK:1','Ja. Volt vindt dat Nederlandse volwassenen het recht moeten hebben om voor eigen gebruik cannabis te bezitten en te telen','Ook oneens met verbod op coffeeshops (StemWijzer)'),
})
topic('T02','cannabis','Wietexperiment voortzetten en uitbreiden','Het wietexperiment moet doorgaan, en gemeenten die dat willen moeten kunnen meedoen.',{
 '50PLUS':('eens','V:2026Z01615','tegen: '+VOTE_TITLE['2026Z01615'],'Afgeleid uit stemgedrag'),
 'BBB':('neutraal','CK:2','BBB wil eerst de evaluatie van het experiment ‘gesloten coffeeshop’ afwachten alvorens er meer gemeenten mee gaan doen.','Stemde in 2026 wel vóór verlaging van het budget van het experiment'),
 'CDA':('oneens','CK:2','Nee. Het CDA vindt dat het wietexperiment volledig moet stoppen.',''),
 'CU':('oneens','M25:37','Ook het heilloze wiet-experiment wordt per direct stopgezet.',''),
 'D66':('eens','CK:2','D66 wil de coffeeshopketen reguleren in alle gemeenten.',''),
 'DENK':('oneens','CK:2','Nee, DENK is niet voor versoepeling van de regels.',''),
 'FvD':('eens','V:2024Z03162','tegen: '+VOTE_TITLE['2024Z03162'],'Afgeleid uit stemgedrag; stemde ook tegen budgetverlaging (2026Z01615)'),
 'GroenLinks-PvdA':('eens','CK:2','Ja, GL-PvdA wil dat we verder gaan met de huidige experimenten voor de legalisering van hennepteelt.',''),
 'JA21':('eens','V:2024Z03162','tegen: '+VOTE_TITLE['2024Z03162'],'Afgeleid uit stemgedrag; stemde ook tegen budgetverlaging (2026Z01615)'),
 'PVV':('oneens','V:2024Z03162','voor: '+VOTE_TITLE['2024Z03162'],'Stemde ook vóór budgetverlaging (2026Z01615)'),
 'PvdD':('eens','CK:2','De Partij voor de Dieren vindt dat het ‘experiment gesloten coffeeshopketen’ moet worden voortgezet en versneld.',''),
 'SGP':('oneens','CK:2','Nee, Wat de SGP betreft wordt het wietexperiment beëindigd.',''),
 'SP':('eens','CK:2','De SP zou er voorstander van zijn het wietexperiment verder uit te breiden.',''),
 'VVD':('neutraal','CK:2','Daarom willen we nu nog niet dat het experiment gesloten coffeeshopketen wordt uitgebreid.','Wacht evaluatie af; stemde tegen pauzeren en tegen budgetverlaging'),
 'Volt':('eens','CK:2','Ja. Volt vindt dat gemeenten die dat willen, moeten kunnen deelnemen aan het wietexperiment.',''),
})
topic('T03','cannabis','Thuisteelt','Volwassenen moeten een paar cannabisplanten voor eigen gebruik mogen telen.',{
 'BBB':('neutraal','CK:1','BBB is daar terughoudend in.','Wil eerst effecten wietexperiment kennen'),
 'CDA':('oneens','CK:1','Nee. Het CDA wil het gebruik en de teelt van cannabis niet normaliseren','' ),
 'D66':('eens','CK:1','Daarbij hoort ook veilige thuisteelt voor eigen gebruik, net als in Duitsland en Tsjechië.',''),
 'DENK':('oneens','CK:1','thuisteelt wettelijk beschermen zijn wij niet perse een voorstander van.','Wel begrensd bezit en gecontroleerde levering'),
 'GroenLinks-PvdA':('eens','CK:1','thuisteelt en bezit van cannabis voor eigen gebruik niet alleen maar gedoogd moet worden, maar dat het niet langer strafbaar wordt.',''),
 'PvdD':('eens','CK:1','Wij vinden dat we hier soepeler mee om moeten gaan.',''),
 'SGP':('oneens','CK:1','Nee, de productie en het gebruik van drugs zijn enorm schadelijk voor mensen en het milieu.',''),
 'SP':('eens','CK:1','De SP kan zich daarbij goed vinden in de huidige regelgeving voor het bezit van maximaal 5 wietplanten wat deze mogelijkheid schept.','Geen grote thuisplantages'),
 'VVD':('neutraal','CK:1','Daarom wachten we de resultaten van het experiment gesloten coffeeshopketen af, voordat we een beslissing nemen over het eventueel reguleren van thuisteelt van cannabis.',''),
 'Volt':('eens','CK:1','Volt vindt dat Nederlandse volwassenen het recht moeten hebben om voor eigen gebruik cannabis te bezitten en te telen, binnen redelijke en gecontroleerde grenzen.',''),
})
c = votes('2026Z08610',['SGP','CU','PVV','CDA','BBB','DENK'],['FvD','Volt','SP','D66','50PLUS','VVD','PvdD','GroenLinks-PvdA'])
c['JA21'] = ('eens','M25:19','Daarom willen wij een beperking van de toegang tot coffeeshops voor niet-Nederlanders.','Stemde wel tegen een landelijk ingezetenencriterium (2026Z08610)')
topic('T04','cannabis','Ingezetenencriterium','Alleen inwoners van Nederland mogen cannabis kopen in een coffeeshop.', c)
topic('T05','cannabis','Blowverbod openbare ruimte','Blowen op straat en in andere openbare ruimtes moet verboden worden.',
 votes('2026Z08609',['SGP','BBB','PVV','CU','DENK'],['CDA','VVD','PvdD','Volt','GroenLinks-PvdA','FvD','JA21','50PLUS','D66','SP']))
# ---------- MDMA / psychedelics
topic('T06','mdma','MDMA-therapie','MDMA moet als medicijn kunnen worden ingezet bij de behandeling van ernstige PTSS.',
 votes('2026Z21042',['PvdD','BBB','SP','50PLUS','D66','GroenLinks-PvdA','Volt','FvD'],['JA21','CU','DENK','PVV','CDA','VVD','SGP']))
topic('T07','mdma','Regulering xtc en paddo’s','Middelen als xtc en paddo’s moeten onder strikte regels legaal verkocht kunnen worden.',{
 'CDA':('oneens','M25:21','Iedereen die met harddrugs op zak wordt gepakt, krijgt naast een strafrechtelijke sanctie ook een educatieve cursus',''),
 'CU':('oneens','M25:37','moeten we drugs zonder uitzondering verbieden en zorgen voor een stevige strafrechtelijke aanpak van productie en handel.',''),
 'D66':('eens','M25:33','Door een select aantal drugs, zoals cannabis, XTC, en paddo’s hiermee op een witte lijst te zetten',''),
 'DENK':('oneens','M23:64','Legalisering van drugs is voor ons onbespreekbaar.',''),
 'FvD':('neutraal','M25:61','We versoepelen de regelgeving rondom partydrugs, zodat verantwoord gebruik onder veilige omstandigheden mogelijk is.','Versoepeling, geen legale verkoop genoemd'),
 'GroenLinks-PvdA':('eens','M25:115','We legaliseren softdrugs en breiden de lijst van softdrugs uit met MDMA.','2023 ook: "We legaliseren softdrugs en drugs zoals MDMA, paddo’s en andere middelen met aantoonbaar weinig risico."'),
 'JA21':('oneens','M25:18','JA21 is harder voor harddrugs, maar daartegenover zijn we softer voor softdrugs.',''),
 'PVV':('oneens','SW','De PVV is tegen het gebruik van en handel in drugs.',''),
 'SGP':('oneens','M25:27','Legaliseren van drugs is een schijnoplossing.',''),
 'SP':('neutraal','M25:53','De lijst met harddrugs wordt geregeld vernieuwd op basis van de laatste wetenschappelijke inzichten.',''),
 'Volt':('neutraal','M25:121','Volt wil daarom nader onderzoeken of en, zo ja, hoe we bepaalde drugs, zoals mdma (xtc) en lsd, kunnen legaliseren en reguleren.','Wil onderzoek, nog geen keuze'),
})
# ---------- other hard drugs
topic('T08','harddrugs','Decriminalisering gebruikers','Wie drugs voor eigen gebruik bij zich heeft, moet daarvoor niet gestraft worden.',{
 'CDA':('oneens','M25:21','Iedereen die met harddrugs op zak wordt gepakt, krijgt naast een strafrechtelijke sanctie ook een educatieve cursus',''),
 'CU':('oneens','M23:112','Op festivals en andere evenementen worden bezit en gebruik van drugs verboden.',''),
 'D66':('eens','M25:33','We stigmatiseren en criminaliseren mensen die drugs gebruiken niet.',''),
 'FvD':('neutraal','M25:61','Wij vinden dat mensen in beginsel het recht hebben om zelf te bepalen wat zij innemen, zolang dit niet ten koste gaat van anderen.','Wil wel overlast door gebruikers zwaarder bestraffen'),
 'SP':('eens','M25:53','Daarom moedigen we drugsgebruik niet aan, maar criminaliseren we gebruikers ook niet.',''),
 'Volt':('eens','M25:121','Ook willen we gecontroleerde decriminalisering van specifieke drugs, naar Portugees voorbeeld.',''),
})
topic('T09','harddrugs','Minimumstraffen','Voor drugsmisdrijven moeten minimumstraffen komen.',
 votes('2026Z18310',['SGP','JA21','PVV','BBB'],['D66','PvdD','DENK','VVD','CU','CDA','Volt','FvD','GroenLinks-PvdA','SP','50PLUS']))
c = votes('2026Z01854',['SP','BBB','VVD','SGP','CDA','50PLUS','PvdD','DENK','CU','JA21'],['D66','GroenLinks-PvdA','PVV','Volt','FvD'])
c['PVV'] = ('neutraal','V:2026Z01854','tegen: '+VOTE_TITLE['2026Z01854'],'Stemde in 2024 wel vóór zo’n campagne (2024Z02000)')
c['SP'] = ('eens','V:2026Z01854','voor: '+VOTE_TITLE['2026Z01854'],'Stemde in 2024 tegen (2024Z02000)')
topic('T10','harddrugs','Campagne tegen drugsgebruik','De overheid moet campagnes voeren die drugsgebruikers wijzen op hun bijdrage aan drugscriminaliteit.', c)
topic('T11','harddrugs','Normalisering','De overheid moet stoppen met het normaliseren van drugsgebruik.',
 votes('2026Z08606',['SGP','BBB','PVV','JA21','CU','DENK','VVD'],['CDA','FvD','SP','50PLUS','D66','GroenLinks-PvdA','Volt','PvdD']))
# ---------- alcohol
c = votes('2024Z03372',['CDA','SP','D66','GroenLinks-PvdA','DENK','SGP','PvdD','CU','Volt'],['FvD','JA21','BBB','VVD','PVV'])
for p,q in [('DENK','Verbod op alcohol- en gokreclames.'),('PvdD','Reclames voor alcohol worden verboden.')]:
    c[p] = ('eens','M25:'+('36' if p=='DENK' else '86'), q, 'Stemde ook vóór algeheel reclameverbod (2024Z03214)')
c['SGP'] = ('eens','M25:13','De SGP wil geen schadelijke reclame toestaan die verslavingen in de hand werken.','Stemde vóór algeheel reclameverbod (2024Z03214)')
c['CU'] = ('eens','M25:23','Alcohol moet minder zichtbaar worden in de openbare ruimte, zeker voor jongeren.','Stemde vóór algeheel reclameverbod (2024Z03214)')
topic('T12','alcohol','Alcoholreclame','Reclame voor alcohol moet verder beperkt of verboden worden.', c)
topic('T13','alcohol','Alcohol duurder','Alcohol moet duurder worden, bijvoorbeeld via hogere accijns of een minimumprijs.',{
 'CDA':('eens','M25:89','accijns (tabak, e-sigaretten, alcohol) heffen we vanuit een gezondheidsdoelstelling.',''),
 'CU':('eens','M25:23','De goedkoopste alcohol wordt duurder, zodat we buitensporig alcoholgebruik financieel ontmoedigen.','Ook: accijnzen op tabak en alcohol omhoog'),
 'D66':('eens','M23:41','Om gezonde keuzes makkelijker te maken verhogen we de accijns op alcohol, tabak en suiker','Verkiezingsprogramma 2023'),
 'DENK':('eens','M25:37','Wij verhogen de accijns op alcohol en tabak.',''),
 'SGP':('eens','M25:13','Accijns op alcohol, tabak en vapen worden verhoogd.',''),
})
# ---------- tobacco
c = votes('2024Z20944',['SP','PvdD','GroenLinks-PvdA','CDA','VVD','D66','CU','Volt','DENK'],['SGP','FvD','PVV','JA21','BBB'])
c['CDA'] = ('eens','M25:25','We verhogen de leeftijdsgrens van tabaksverkoop naar 21 jaar en willen een generatiegebonden rookverbod waarbij we roken stapsgewijs verbieden.','')
c['CU'] = ('eens','M25:23','Voor het roken van tabak kiezen we voor het Nieuw-Zeelandse rookbeleid.','Verbod voor iedereen geboren na 2008')
c['DENK'] = ('eens','M25:36','Wij gaan voor een rookvrije generatie door de verkoop van tabak te verbieden voor jongeren die na een bepaald jaar geboren zijn','')
c['PvdD'] = ('eens','M25:86','De minimumleeftijd om tabaksproducten en vapes te mogen kopen wordt jaarlijks met één jaar verhoogd, zodat kinderen die na 2008 zijn geboren nooit gaan roken.','')
c['Volt'] = ('eens','M25:60','We realiseren de rookvrije generatie zo snel mogelijk, voor zowel tabak als vapes.','')
c['SP'] = ('neutraal','V:2024Z20944','voor: '+VOTE_TITLE['2024Z20944'],'Stemde tegen stapsgewijze leeftijdsverhoging (2024Z21212)')
c['VVD'] = ('neutraal','V:2024Z20944','voor: '+VOTE_TITLE['2024Z20944'],'Stemde tegen stapsgewijze leeftijdsverhoging (2024Z21212)')
c['SGP'] = ('neutraal','V:2024Z20944','tegen: '+VOTE_TITLE['2024Z20944'],'Stemde wel vóór stapsgewijze leeftijdsverhoging (2024Z21212)')
topic('T14','tabak_en_vapes','Rookvrije generatie','De verkoop van tabak en nicotine moet verboden worden voor iedereen die na een bepaald jaar is geboren.', c)
c = votes('2025Z02093',['PvdD','DENK','GroenLinks-PvdA','SP','CDA','CU','D66','Volt'],['FvD','PVV','SGP','BBB','VVD'])
c['JA21'] = ('neutraal','V:2025Z02093','voor: '+VOTE_TITLE['2025Z02093'],'Stemde ook vóór afzien van verdere beperkingen op verkooplocaties (2025Z11860)')
c['PvdD'] = ('eens','M25:86','De verkoop van (e)sigaretten en andere tabaksproducten wordt vergunningplichtig en kan alleen nog in tabakszaken.','')
topic('T15','tabak_en_vapes','Alleen speciaalzaken','Tabak en vapes mogen alleen nog in speciale tabakswinkels verkocht worden.', c)
c = votes('2024Z18359',['CDA','PvdD','GroenLinks-PvdA','DENK','D66','SGP','JA21','Volt'],['BBB','SP','VVD','FvD','CU','PVV'])
c['CU'] = ('eens','M25:12','Accijnzen op tabak en alcohol gaan verder omhoog.','Stemde in 2024 tegen motie-Vijlbrief')
c['FvD'] = ('oneens','M25:37','Accijns op tabak verlagen met 75%','')
c['SP'] = ('neutraal','V:2024Z18359','tegen: '+VOTE_TITLE['2024Z18359'],'Stemde ook tegen terugdraaien van de laatste verhoging (2025Z20503)')
c['VVD'] = ('neutraal','V:2024Z18359','tegen: '+VOTE_TITLE['2024Z18359'],'Stemde ook tegen terugdraaien van de laatste verhoging (2025Z20503)')
c['50PLUS'] = ('neutraal','V:2025Z20503','tegen: '+VOTE_TITLE['2025Z20503'],'Alleen stem over terugdraaien bekend')
topic('T16','tabak_en_vapes','Tabaksaccijns','De accijns op tabak moet verder omhoog.', c)
c = votes('2024Z08199',['PvdD','SP','CU','CDA','D66','GroenLinks-PvdA','Volt'],['FvD','DENK','VVD','PVV'])
for p in ['JA21','BBB','SGP']:
    c[p] = ('neutraal','V:2024Z08199','tegen: '+VOTE_TITLE['2024Z08199'],'Stemde wel vóór latere motie (2024Z09825)')
topic('T17','tabak_en_vapes','Verbod wegwerpvapes','Wegwerpvapes moeten zo snel mogelijk verboden worden.', c)
topic('T18','tabak_en_vapes','Rookverbod buiten','Roken en vapen moet verboden worden op plekken waar veel kinderen komen, zoals speeltuinen en sportvelden.',
 votes('2024Z20947',['CDA','SGP','PvdD','CU','GroenLinks-PvdA','SP','Volt','DENK','D66'],['VVD','BBB','PVV','FvD','JA21']))

# ---------- added topics
topic('T19','harddrugs','Schadebeperking','De overheid moet meer investeren in het anoniem testen van drugs en andere hulp die de schade van drugsgebruik beperkt.',{
 'BBB':('eens','M25:76','Bij de aanpak van verslavingsproblematiek kiest BBB bovendien voor een evenwichtig beleid dat gebaseerd is op wetenschappelijk onderbouwde methoden van risico preventie en schadebeperking.',''),
 'D66':('eens','M23:134','D66 wil dat het Drugs Informatie en Monitoring Systeem nieuwe drugs niet alleen test om trends te ontdekken, maar ook gebruikers informeert over de samenstelling en mogelijke risico’s van de drug.','Verkiezingsprogramma 2023'),
 'SP':('eens','M25:53','Drugs kunnen gratis en veilig getest worden.',''),
})
topic('T20','alcohol','Alcohol uit de supermarkt','Supermarkten mogen geen alcohol meer verkopen.',{
 'Volt':('eens','M25:60','We verminderen alcoholgebruik door de zichtbaarheid en beschikbaarheid te verminderen, onder andere door alcohol geheel uit supermarkten te weren.',''),
})
c = votes('2026Z08615',['VVD','GroenLinks-PvdA','SP','PvdD','Volt','CDA','BBB','DENK','50PLUS','D66','JA21'],['CU','SGP','PVV','FvD'])
c['D66'] = ('eens','M25:33','Tegelijkertijd kiest D66 voor een realistische aanpak, gericht op gezondheid, veiligheid en het beperken van schade – voor mens, milieu en maatschappij.','Stemde vóór motie-Sneller (2026Z08615)')
c['Volt'] = ('eens','M25:121','Drugsbeleid moet niet worden gedreven door een moreel (voor)oordeel, maar door feiten en onderzoek.','Stemde vóór motie-Sneller (2026Z08615)')
topic('T21','harddrugs','Gezondheid als doel','Drugsbeleid moet evenveel gericht zijn op gezondheid als op veiligheid en criminaliteitsbestrijding.', c)
topic('T22','harddrugs','Internationale drugsverdragen','Nederland moet zich internationaal inzetten voor drugsbeleid dat gezondheid voorop zet, ook als de VN-drugsverdragen daarvoor moeten veranderen.',{
 'D66':('eens','M23:134','In Europees en internationaal verband zet Nederland zich in voor een realistischer en effectiever drugsbeleid dat het voorkomen van gezondheidsschade vooropzet.','Verkiezingsprogramma 2023'),
})

rows = []
for tid, sub, label, st, cells in T:
    for p in P:
        if p in cells:
            pos, key, q, note = cells[p]
            s, ref, url = src(key, p)
        else:
            pos, s, ref, url, q, note = 'onbekend', '', '', '', '', ''
        rows.append(dict(topic_id=tid, substance=sub, topic=label, statement=st, party=p, position=pos, source=s, ref=ref, url=url, quote=q, note=note))
# eigen woorden (moties, amendementen, schriftelijke vragen, debatten) vervangen stemgedrag of vullen een onbekend standpunt in
from eigen_woorden import E
for r in rows:
    e = E.get((r['topic_id'], r['party']))
    if not e:
        continue
    if r['position'] != 'onbekend' and not r['source'].startswith('stemming'):
        print('niet toegepast (eigen woorden al bekend):', r['topic_id'], r['party']); continue
    if r['position'] not in ('onbekend', e['pos']):
        print('let op, wijkt af van stemgedrag:', r['topic_id'], r['party'], r['position'], '->', e['pos'])
    r.update(position=e['pos'], source=e['source'], ref=e['ref'], url=e['url'], quote=e['quote'], note=e['note'])
with open(ROOT / 'data' / 'stemhulp' / 'stemhulp_topics.csv','w',encoding='utf-8',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
# coverage summary
import collections
for tid, sub, label, st, cells in T:
    c = collections.Counter(r['position'] for r in rows if r['topic_id'] == tid)
    print(tid, label.ljust(32), dict(c))
print(collections.Counter(r['source'] for r in rows if r['source']))
