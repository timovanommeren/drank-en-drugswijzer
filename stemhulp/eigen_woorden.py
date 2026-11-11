# Eigen woorden die stemgedrag vervangen of een onbekend standpunt invullen (verbeterpunt 2, november 2026).
# Bronnen: moties en amendementen die een partij zelf indiende of mede-indiende, schriftelijke vragen, het officiële
# verslag van het commissiedebat Drugsbeleid (12 maart 2026), debatten in de Eerste Kamer,
# en uitspraken in debatten: gevonden via de transcripties van gehoord.de, citaat overgenomen uit het stenogram
# van de Tweede Kamer (Handelingen; gegevensmagazijn, Verslag). De link verwijst naar het fragment op gehoord.de.
# Bronvolgorde: verkiezingsprogramma 2025 > 2023 > stemhulpen > deze eigen woorden > stemgedrag.
# stemhulp_topics.py past een regel alleen toe als het standpunt nu op stemgedrag rust of onbekend is.

TK = 'https://www.tweedekamer.nl/zoeken?qry='
KV = 'https://www.tweedekamer.nl/kamerstukken/kamervragen/detail?id={}&did={}'
STENO = {True: 'citaat uit het gecorrigeerde stenogram (Handelingen)', False: 'citaat uit het ongecorrigeerde stenogram (Handelingen)'}


def motie(nr, title, who, soort='motie'):
    return dict(source=f'{soort} (indiener)', ref=nr, url=TK + nr, quote=title, note=who)


def debat(who, date, debate, url, quote, note='', corrected=False):
    return dict(source='debat Tweede Kamer', ref=f'{who}, {debate}, {date}', url=url, quote=quote,
                note='; '.join(x for x in (note, STENO[corrected], 'fragment terugkijken via gehoord.de') if x))


CD_DRUGS = 'https://zoek.officielebekendmakingen.nl/kst-24077-569.html'
EK_NPS = 'https://www.eerstekamer.nl/verslagdeel/20250121/tegengaan_productie_van_en_handel'


def verslag(who, date, debate, url, quote, note):
    # officieel verslag (commissiedebat) of Eerste Kamer-verslag: geen gehoord.de-link
    return dict(source='debat Tweede Kamer', ref=f'{who}, {debate}, {date}', url=url, quote=quote, note=note)


def ek(who, date, debate, url, quote, note=''):
    return dict(source='debat Eerste Kamer', ref=f'{who}, {debate}, {date}', url=url, quote=quote,
                note='; '.join(x for x in (note, 'senator; gecorrigeerd verslag Eerste Kamer') if x))


def vragen(zaak, doc, who, date, quote, note=''):
    return dict(source='schriftelijke vragen', ref=f'{doc}, {who}, {date}', url=KV.format(zaak, doc), quote=quote, note=note)


M_CLAASSEN = 'Motie van het lid Claassen over het on hold zetten van het gehele experiment gesloten coffeeshopketen'
M_ICRIT = 'Motie van het lid Bikker c.s. over een landelijk ingezetenencriterium bij coffeeshops'
M_BLOW = 'Motie van de leden Bikker en Diederik van Dijk over een blowverbod in de publieke ruimte'
M_MDMA = 'Motie van het lid Sneller c.s. over MDMA-therapie bij PTSS mogelijk maken voor een kleine groep met hoge urgentie'
M_MIN = 'Motie van het lid Faber over minimumstraffen voor strafbare feiten gelieerd aan drugs'
M_CAMP = 'Motie van het lid Bikker c.s. over de campagne over de gevolgen van drugsgebruik voor criminaliteit en de samenleving voortzetten'
M_NORM = 'Motie van het lid Faber over drugsgebruik niet langer normaliseren'
M_ALCMARK = 'Gewijzigde motie van de leden Daniëlle Jansen en Krul over in kaart brengen of en hoe alcoholmarketing via wetgeving beperkt of verboden kan worden voor kwetsbare groepen'
M_SPECIAAL = 'Motie van het lid Daniëlle Jansen c.s. over de verkoop van nicotineproducten vanaf 2028 voorbehouden aan enkel tabaksspeciaalzaken'
A_ACCIJNS = 'Amendement van het lid Vijlbrief c.s. over een verhoging van de tabaksaccijnzen op sigaretten'
M_TERUG = 'Motie van de leden Frederik Jansen en Vermeer over de meest recente verhoging van de accijns op tabak terugdraaien'
M_VAPES = 'Motie van het lid Daniëlle Jansen c.s. over het zo snel mogelijk verbieden van wegwerp-e-sigaretten'
M_ROOK = 'Motie van de leden Slagt-Tichelman en Krul over het rook- en vapeverbod uitbreiden naar sportterreinen, speeltuinen, kinderopvanglocaties, dagattracties en openluchtzwembaden'

E = {
    # ---- cannabis
    ('T02', 'PVV'): dict(pos='oneens', **motie('2024Z03162', M_CLAASSEN, 'Indiener: Claassen (toen PVV, sinds 2026 Groep Markuszower); PVV stemde ook vóór budgetverlaging (2026Z01615)')),
    ('T04', 'CU'): dict(pos='eens', **motie('2026Z08610', M_ICRIT, 'Indiener: Bikker (ChristenUnie)')),
    ('T04', 'SGP'): dict(pos='eens', **motie('2026Z08610', M_ICRIT, 'Mede-indiener: Diederik van Dijk (SGP)')),
    ('T04', 'PVV'): dict(pos='eens', **vragen('2026Z08875', '2026D19816', 'Faber', '23 april 2026',
        'Bent u het ermee eens dat het onacceptabel is dat gemeentes die het i-criterium wel in hun lokale beleid hebben opgenomen dit niet handhaven?',
        'PVV stemde ook vóór de motie-Bikker (2026Z08610)')),
    ('T05', 'CU'): dict(pos='eens', **motie('2026Z08609', M_BLOW, 'Indiener: Bikker (ChristenUnie)')),
    ('T05', 'SGP'): dict(pos='eens', **motie('2026Z08609', M_BLOW, 'Mede-indiener: Diederik van Dijk (SGP)')),
    # ---- andere drugs
    ('T06', 'D66'): dict(pos='eens', **motie('2026Z21042', M_MDMA, 'Indiener: Sneller (D66)')),
    ('T06', 'GroenLinks-PvdA'): dict(pos='eens', **motie('2026Z21042', M_MDMA, 'Mede-indieners: Mutluer en Tseggai (inmiddels PRO); Mutluer diende in april 2026 ook een motie in voor een pilot met MDMA-therapie')),
    ('T08', 'PVV'): dict(pos='oneens', **debat('Geert Wilders (PVV)', '17 september 2026', 'Algemene Politieke Beschouwingen',
        'https://gehoord.de/beraadslagingen/217110?segment=197825',
        'Ik wil dat u harder dan nu die gebruikers van die rotzooi aanpakt en vervolgt', corrected=True)),
    ('T08', 'GroenLinks-PvdA'): dict(pos='eens', **verslag('Songül Mutluer (GroenLinks-PvdA)', '12 maart 2026', 'commissiedebat Drugsbeleid', CD_DRUGS,
        'Wij hebben tegen die motie gestemd omdat het criminaliseren van de drugsgebruiker in mijn beleving niet de oplossing is.',
        'Officieel verslag, Kamerstuk 24 077, nr. 569')),
    ('T08', 'PvdD'): dict(pos='eens', **ek('Peter Nicolaï (PvdD)', '21 januari 2025', 'Eerste Kamer, wetsvoorstel nieuwe psychoactieve stoffen (36159)', EK_NPS,
        'En wie bang is voor eventuele schadelijke gevolgen van het gebruik van de designerdrugs, voorkomt die niet door het gebruik te criminaliseren.',
        'Over designerdrugs')),
    ('T09', 'PVV'): dict(pos='eens', **motie('2026Z18310', M_MIN, 'Indiener: Faber (PVV)')),
    ('T10', 'CU'): dict(pos='eens', **motie('2026Z01854', M_CAMP, 'Indiener: Bikker (ChristenUnie)')),
    ('T10', 'SGP'): dict(pos='eens', **motie('2026Z01854', M_CAMP, 'Mede-indiener: Diederik van Dijk (SGP)')),
    ('T10', 'VVD'): dict(pos='eens', **motie('2026Z01854', M_CAMP, 'Mede-indiener: Michon-Derkzen (VVD)')),
    ('T11', 'PVV'): dict(pos='eens', **motie('2026Z08606', M_NORM, 'Indiener: Faber (PVV)')),
    ('T11', 'CDA'): dict(pos='eens', **debat('Tijs van den Brink (CDA)', '21 april 2026', 'tweeminutendebat Drugsbeleid',
        'https://gehoord.de/beraadslagingen/39385?segment=26189',
        'De CDA-fractie heeft als ambitie om de komende jaren een bijdrage te leveren aan de denormalisering van drugsgebruik.',
        'CDA stemde wel tegen de motie-Faber over normalisering (2026Z08606), die het wietexperiment noemde', corrected=True)),
    ('T11', 'SGP'): dict(pos='eens', **verslag('Diederik van Dijk (SGP)', '12 maart 2026', 'commissiedebat Drugsbeleid', CD_DRUGS,
        'Drugs zijn niet normaal.', 'Officieel verslag, Kamerstuk 24 077, nr. 569; SGP stemde ook vóór de motie-Faber (2026Z08606)')),
    ('T19', 'GroenLinks-PvdA'): dict(pos='eens', **verslag('Songül Mutluer (GroenLinks-PvdA)', '12 maart 2026', 'commissiedebat Drugsbeleid', CD_DRUGS,
        'betekent dit ook dat het testen van drugs daar onderdeel van kan zijn? In het verleden is het namelijk een bewezen maatregel gebleken om gezondheidsschade te beperken.',
        'Officieel verslag, Kamerstuk 24 077, nr. 569; over het drugspreventieplan voor festivals')),
    ('T19', 'PvdD'): dict(pos='eens', **ek('Peter Nicolaï (PvdD)', '21 januari 2025', 'Eerste Kamer, wetsvoorstel nieuwe psychoactieve stoffen (36159)', EK_NPS,
        'Nee, dat voorkom je door goede voorlichting, door testfaciliteiten te ondersteunen en door een toegankelijk waarschuwingssysteem dat door instellingen als de Jellinek kan worden gerund.')),
    # ---- alcohol
    ('T12', 'CDA'): dict(pos='eens', **motie('2024Z03372', M_ALCMARK, 'Mede-indiener: Krul (CDA)')),
    ('T12', 'VVD'): dict(pos='oneens', **debat('Hilde Wendel (VVD)', '23 april 2026', 'commissiedebat Leefstijlpreventie',
        'https://gehoord.de/beraadslagingen/45993?segment=39902',
        'Zorgen voor een gezonde samenleving doet de VVD het liefst met zo min mogelijk wetgeving en zo veel mogelijk samen met onze ondernemers',
        'Noemt de alcoholbranche als voorbeeld van zelfregulering; stemde tegen motie-Jansen/Krul (2024Z03372)')),
    ('T13', 'JA21'): dict(pos='oneens', **debat('Annabel Nanninga (JA21)', '14 oktober 2026', 'begroting Economische Zaken 2027',
        'https://gehoord.de/beraadslagingen/286147?segment=232046',
        'concreet worden de alcoholaccijns en de btw op hotelovernachtingen verhoogd. Zou het CDA van mevrouw Bühler bereid zijn om daarin weer dingen terug te draaien',
        'Over de grensregio')),
    ('T13', 'BBB'): dict(pos='oneens', **debat('Henk Vermeer (BBB)', '30 september 2026', 'Algemene Financiële Beschouwingen',
        'https://gehoord.de/beraadslagingen/246690?segment=215591',
        'de btw op sierteelt en de alcoholaccijnzen, die desastreus zijn voor de grensregio’s. Dat soort dingen moeten we aanpakken.')),
    ('T13', 'FvD'): dict(pos='oneens', **vragen('2026Z15701', '2026D35203', 'Van Duijvenvoorde', '3 juli 2026',
        'Erkent u dat alcoholgebruik [...] nooit volledig risicovrij is, maar dat dit op zichzelf nog geen vrijbrief vormt voor steeds verdergaande overheidsinmenging?',
        'Kritische vragen over het advies van de Gezondheidsraad, dat onder meer alcohol duurder wil maken; geen expliciet standpunt over accijns')),
    # ---- tabak
    ('T15', 'GroenLinks-PvdA'): dict(pos='eens', **motie('2025Z02093', M_SPECIAAL, 'Mede-indiener: Slagt-Tichelman (GroenLinks-PvdA)')),
    ('T15', 'CDA'): dict(pos='eens', **motie('2025Z02093', M_SPECIAAL, 'Mede-indiener: Krul (CDA)')),
    ('T16', 'D66'): dict(pos='eens', **motie('2024Z18359', A_ACCIJNS, 'Indiener: Vijlbrief (D66); Synhaeve (D66) diende in juni 2026 ook een motie in om verhitte tabak zwaarder te belasten', 'amendement')),
    ('T16', 'CDA'): dict(pos='eens', **motie('2024Z18359', A_ACCIJNS, 'Mede-indiener: Inge van Dijk (CDA)', 'amendement')),
    ('T16', 'JA21'): dict(pos='eens', **motie('2024Z18359', A_ACCIJNS, 'Mede-indiener: Eerdmans (JA21)', 'amendement')),
    ('T16', 'BBB'): dict(pos='oneens', **motie('2025Z20503', M_TERUG, 'Mede-indiener: Vermeer (BBB)')),
    ('T17', 'CDA'): dict(pos='eens', **motie('2024Z08199', M_VAPES, 'Mede-indiener: Krul (CDA)')),
    ('T17', 'GroenLinks-PvdA'): dict(pos='eens', **motie('2024Z08199', M_VAPES, 'Mede-indiener: Slagt-Tichelman (GroenLinks-PvdA)')),
    ('T18', 'GroenLinks-PvdA'): dict(pos='eens', **motie('2024Z20947', M_ROOK, 'Indiener: Slagt-Tichelman (GroenLinks-PvdA), die er in 2025 ook een amendement over indiende')),
    ('T18', 'CDA'): dict(pos='eens', **motie('2024Z20947', M_ROOK, 'Mede-indiener: Krul (CDA)')),
}
