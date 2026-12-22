# USB Protocol
Door Koen Herrebrugh


# Hoofdvraag
Welke verschillende USB protocollen zijn er?

# Deelvragen

- Wat zijn de kenmerken en specificaties van de belangrijkste USB-protocollen.

- Hoe werkt USB protocollen?

- Hoe heeft de ontwikkeling van USB-protocollen zich door de jaren heen ontwikkeld?

- Wat zijn de voor en nadelen van elk USB-protocol


# Bevindingen

### Wat zijn de kenmerken en specificaties van de belangrijkste USB-protocollen.

Er zijn verschillende USB standaarden.

![USB standaard](/Documentatie/Onderzoek/media/USB_2.0_and_3.0_connectors.png)<br/>
Dit zijn de wat oudere types connectoren. Je hebt vier type connectoren. Hier staan er twee afgebeeld. Hier staan type A en type B connectoren. Dan heb je ook drie verschillende USB versies. Je hebt 1.0, 2.0 en 3.0. Steeds met meer bites over het USB protocol. De twee type USB verschillen niet echt. Het gene wat echt verschilt is de snelheid. Je hebt natuurlijk de bekende type A. Van muizen tot usb-sticks. Je hebt type B dat wordt gebruikt voor bijvoorbeeld printers. Type C dat wordt nu steeds meer gebruikt in apparaten. Je hebt ook de lightning connector. Wat door apple veel wordt gebruikt. [Wiki-USB](#wiki-USB)

Thunderbolt 1 en 2 maken gebruik van dezelfde stekker als Mini Display Port(mDP), terwijl Thunderbolt 3 gebruikmaakt van usb-c. Het werd voor het eerst gebruikt in computers van Apple op 24 februari 2011



| USB type | Jaar  | Snelheid | Max charging power| maximum lenght of cable |
|---|---|---|---| --- |
| 1.0 | 1996 | 1.5Mbps | 2.5W  | 3 meter |
| 1.1 | 1998 | 1.5Mbps | 2.5W  | 3 meter |
| 2.0 | 2000 | 480Mbps | 15W | 5 meter |
| 3.1 | 2008 | 5Gbps | 15W | 3 meter |
| 3.1 (gen 2) | 2008 | 10Gbps | 15W | 3 meter |
| 3.2 (Generation 2, 2x2) | 2017 | 20Gbps | 100W | 1 meter |
| 4 | 2019 | 40Gbps | 240W | 2 meter |


De nieuwe standaard USB type is USB-C.

![](/Documentatie/Onderzoek/media/USB_Type-C_Receptacle_Pinout.png)<br/>

USB-C kan snel data versturen, tot wel 80 Gbit/s. Is in staat om apparaten tot 240 watt van stroom te voorzien. De nieuwe standaard van USB is USB-C dat komt door de regelgeving vanuit de Europese Unie. In hun regelgeving staat dat na 28 december 2024 elektrische apparaten USB-C moet hebben. Ze doen dat om afval tegen te gaan. En het makkelijk maakt voor consumenten zodat je maar één kabel nodig hebt om alles op te laden. Vanaf 28 april 2026 moeten laptops volgens de Europese Unie ook aan die regels voldoen.
[Eu-Regel-USB-C](#EU-rule)

---

### Hoe het werkt USB protocol?

Het USB-protocol is ontworpen als een universele, seriële bus-architectuur die zowel dataoverdracht als stroomvoorziening mogelijk maakt via één enkele kabel. Het gebruikt een ster topologie. Wanneer een apparaat wordt aangesloten, detecteert de host een nieuwe verbinding. Op dat moment meld het apparaat zijn identiteit, capaciteit en snelheidsmogelijkheden. Elk pakket wat over de kabel heen gaat, bevat niet alleen informatie maar ook foutcontrolegegevens. doordat de communicatie bit voor bit plaatsvindt, is het mogelijk om met een relatief eenvoudige bekabeling snelle snelheid over de kabel kan hebben. Een belangrijk gedeelte van het protocol is de ondersteuning van bidirectionele communicatie. De host verzend niet alleen opdrachten en data, maar stuurt ook responses en gegevens terug. Deze wisselwerking wordt mogelijk gemaakt door het gebruik van meerdere communicatie kanalen. In moderne versies zoals USB4 vind er ook een parallelle overdracht plaats alleen hier heb je soms meerdere lanes.
[An Introduction to Universal Serial Bus 2.0, P3,4,6](media/Infineon-AN57294_USB_101_An_Introduction_to_Universal_Serial_Bus_2.0-ApplicationNotes-v09_00-EN.pdf)

Host: 
Bij Intel chips wordt de Host the platform controller hub genoemd. Bij AMD chips zit die controller in de CPU in gebouwd. In het voorbeeld van intel. Heb je in de apparte chip, een USB controller en een usb root hub. De root hub is de hoofd plek voor de communicatie met USB apparaten. Je kan aan één root hub/usb host 127 apparaten verbinden. Je limiet met op je pc en laptop is de hoeveelheid poorten je hebt. Die kan je vergoten door usb hubs toe te voegen. [Hosts](#techspot)

Er is een leuke video, van Linus Tech Tips die dit onderzoek heeft uit gevoerd. Hij heeft het limiet getest aan hoeveel apparaten op één computer passen. [Video](#Linus-Tech-Tips-limit)

Naast data versturen speelt ook de hoeveelheid stroom er over de kabel een grote rol binnen de usb standaard. Op het moment de host een verbinding legt met het usb device onderhandelt de host over de hoeveelheid vermogen er over de kabel heen moet. Dit dynamische systeem zorgt ervoor dat apparaten altijd de juiste hoeveelheid energie ontvangen. Zo kan een low-power device op het zelfde usb poort als een laptop wat heel veel voltage vraagt.

Elk apparaat is krijgt een address bij de host. Dat wordt gebruikt voor data communicatie tussen de host en de USB device. Dat gaat door data pipes. Die gaan naar een buffer dat heet endpoints. Een endpoint slaat de data op en wacht tot dat de host zegt om het te verplaatsen. Een usb device kan meerde endpoints hebben. Zie dia.

Je hebt vier verschillende soorten gegevens overdracht. <br/>
[An Introduction to Universal Serial Bus 2.0, P3](media/Infineon-AN57294_USB_101_An_Introduction_to_Universal_Serial_Bus_2.0-ApplicationNotes-v09_00-EN.pdf)

Controle overdracht
Worden gebruikt om commando’s naar het apparaat te sturen, informatie op te vragen en het apparaat te configureren. Deze overdracht maakt gebruik van de controle pipe.

Interrupt overdracht
Worden gebruikt voor het verzenden van kleine hoeveelheden gegevens die in korte (burst) binnenkomen en waarvoor een gegarandeerde minimale vertraging vereist is. Dat gebruikt de data Pipe.

Bulk overdracht
Worden gebruikt voor grote hoeveelheden gegevensoverdracht die alle beschikbare USB-bandbreedte benutten, zonder garantie op snelheid of vertraging. Deze overdracht maakt gebruik van de data pipe.

Isochronous

---
### Hoe heeft de ontwikkeling van USB-protocollen zich door de jaren heen ontwikkeld?

USB staat voor Universal Serial Bus. Het is gemaakt voor het data en voeding overbracht naar elektronische apparaten. In 1994 kwamen zeven bedrijven bij elkaar om de eerste stap te maken naar USB. (Compaq, DEC, IBM, Intel, Microsoft, NEC en Nortel) De voorganger van USB is de RS-232 port(seriële poort) en de PS/2 poort. [PS/2](#Techquickie-PS/2) Als je toen perongelijk je muis in je toetsenboard port plaatste moest je je computer opnieuw opstarten. De PS/2 port deed geen identificatie. En op dit moment worden de SP/2 poorten nog steeds gebruikt en op moederboarden gezet.

In de eerste versies van USB werd het veel gebruikt voor toetsenborden en muizen voor computers. In 1996 kwam usb 1.0 uit. Een paar jaar later in 1998 kwam USB 1.1 op de markt dat heeft het bekender gemaakt. Windows had er toch veel reclame voor gemaakt met de quote "plug and play". Het kwam echt pas op gang toen apple er mee ging spelen. In augustus in 1998 kwam apple met de iMac G3. Die lekker verkocht werd 3.7 miljoen exemplaren verkocht bij juli 2000. Met de komst van USB 2.0 USB in 2000 groeide de datasnelheid, waardoor de standaard geschikt werd voor meerdere dingen zoals opslagmedia. Met USB 3.0 werd de snelheid nog sneller. Door de tijd heen is de snelheid grooter geworden en kan er meer stroom door de kabel heen. Het USB-protocol is niet meer weg te denken het zit in je telefoon, laptop, cameras en nog veel meer. De laatste standaard USB-C kan 240 watt aan en kan HDMI output geven. 

[History USB_Techtarget](#Techtarget)<br/>
[History USB-Wiki](#wiki-USB)

---

### Wat zijn de voor en nadelen van elk USB-protocol

#### USB 1.0
- Voordelen:
Eenvoudig ontwerp en lage productiekosten, wat het aantrekkelijk maakte voor eenvoudige toepassingen.
- Nadelen:
Zeer beperkte datasnelheden (1,5 Mbps tot 12 Mbps) en geringe stroomvoorzieningscapaciteit, waardoor het niet geschikt is voor moderne high-speed toepassingen.
#### USB 2.0
- Voordelen:
Brede compatibiliteit en een aanzienlijke verbetering in datasnelheid (480 Mbps) ten opzichte van USB 1.x.
- Nadelen:
Ondanks de hogere snelheid blijft de stroomvoorziening beperkt, waardoor het niet ideaal is voor apparaten die veel vermogen vereisen.
#### USB 3.x (3.2 en varianten)
- Voordelen:
Ondersteuning van datasnelheden tot 10 Gbps of meer, wat zorgt voor een snellere overdracht voor grote bestanden en multimedia-apparaten. Verbeterde stroomvoorziening, geschikt voor apparaten met een hoger stroomverbruik.
- Nadelen:
Hogere kosten en striktere kabelspecifieke eisen (kortere maximale kabellengtes) om optimale prestaties te garanderen.
#### USB 4
- Voordelen:
Uiterst hoge datasnelheden (tot 40 Gbps) en ondersteuning voor meerdere functies (data, video en stroom) via één enkele connector. Integratie van Thunderbolt 3-technologie voor veelzijdiger gebruik.
- Nadelen:
Vereist geavanceerde hardware en gecertificeerde kabels, wat kan leiden tot hogere kosten en compatibiliteitsproblemen met oudere systemen.
[Voor en nadeel](#same-sky)
[USB-types](#wiki-USB)

# Bronnen

<a id="wiki-USB">Wikipedia website (info)</a><br/>
De werking van USB <br/>
[USB Protocol](https://en.wikipedia.org/wiki/USB)

<a id="wiki-USB-C">Wikipedia website (info)</a><br/>
De werking van USB-C <br/>
[USB-C Protocol](https://en.wikipedia.org/wiki/USB-C)

<a id="wiki-USB-hardware">Wikipedia website (info)</a><br/>
Hardware USB protocl<br/>
[USB-Hardware](https://en.wikipedia.org/wiki/USB_hardware#Connectors)

<a id="Same-sky">Blog (info)</a><br/>
The History of USB standards</br>
[Same-sky](https://www.sameskydevices.com/blog/the-history-of-usb-standards-from-1-to-usb4)

<a id="Techtarget">Blog (info)</a><br/>
The History of USB</br>
[Techtarget](https://www.techtarget.com/WhatIs/feature/The-history-of-USB-What-you-need-to-know)

<a id="EU-rule">Law (info)</a><br/>
USB-C rule by EU</br>
[EU rule](https://commission.europa.eu/news/eu-common-charger-rules-power-all-your-devices-single-charger-2024-12-28_en)

<a id="Stack exchange">quote</a><br/>
Difference between USB root and Hub</br>
[quote](https://electronics.stackexchange.com/questions/380091/what-is-the-difference-between-usb-root-hub-and-usb-host-controller)

<a id="techspot">Blog (info)</a><br/>
How usb works</br>
[How does usb works](https://www.techspot.com/article/2081-how-usb-works/)

<a id="Techquickie-PS/2">video</a><br/>
Is PS/2 better?</br>
[Techquickie](https://www.youtube.com/watch?v=AWkvzycD5PE)

<a id="Linus-Tech-Tips-limit">video</a><br/>
How many usb can you plug in at once</br>
[Linus Tech Tips](https://www.youtube.com/watch?v=hiwaxlttWow)

<a id="ThioJoe">video</a><br/>
What is USB-C</br>
[ThioJoe](https://www.youtube.com/watch?v=mdwqZAkYWzQ)

<a id="Linus-Tech-Tips-USB4">video</a><br/>
USB4 is a Glorious Mess</br>
[Linus Tech Tips](https://www.youtube.com/watch?v=C6aCCp-Umcw)

<a id="Techquickie-USB4">video</a><br/>
There's ANOTHER Version of USB 4</br>
[Techquickie](https://www.youtube.com/watch?v=RH-pMWYAAXw)