# -*- coding: utf-8 -*-
# Winterseiten: Igel im Winter, Überwinterung von Insekten.
# Jede Aussage stammt aus den unten genannten NABU-Seiten (abgerufen am 9. Dezember 2026). Nichts ergänzen, was dort nicht steht.

QUELLEN_STAND = "9. Dezember 2026"

N_IGEL = "https://www.nabu.de/umwelt-und-ressourcen/oekologisch-leben/balkon-und-garten/tiere/saeugetiere/00755.html"
N_IGEL_WINTER = "https://www.nabu.de/aktiv-werden/naturnah-gaertnern/tiere-im-garten/winterquartiere/unterschlupf-fuer-igel-im-winter"
N_IGEL_PORTRAET = "https://www.nabu.de/natur-und-artenwissen/saeugetiere/portraets-saeugetiere/der-igel-im-portraet"
N_INSEKTEN = "https://www.nabu.de/umwelt-und-ressourcen/oekologisch-leben/balkon-und-garten/tiere/insekten/25090.html"
N_QUARTIERE = "https://www.nabu.de/aktiv-werden/naturnah-gaertnern/tiere-im-garten/winterquartiere-im-garten"
N_WINTER = "https://www.nabu.de/umwelt-und-ressourcen/oekologisch-leben/balkon-und-garten/pflege/saisonal/winter/23324.html"

# Pro Seite: title, nav, navsub, desc, intro, kurz, sections, faq, species (Artseiten, die auf die Seite verweisen), more, sources.
# Abschnitt: (id, Überschrift, Einleitung, Art, Inhalt)
#   Art "cols":  Inhalt = [(Überschrift, [Punkte]), …]
#   Art "tips":  Inhalt = [(Titel, Text), …]
#   Art "table": Inhalt = (Kopf, [(Gruppe, Text, [Artschlüssel]), …])
WINTER = {
 "igel-im-winter": {
  "title": "Igel im Winter: wann helfen, wann nicht?",
  "nav": "Igel im Winter", "navsub": "Wann helfen, wann in Ruhe lassen",
  "desc": "Igel im Garten im Winter: wann ein Igel Hilfe braucht, wann du ihn in Ruhe lässt und wie du Winterquartier und Futter richtig anbietest. Mit Quellen.",
  "intro": "Ein Igel im Dezember sorgt oft für Unruhe: Schläft er nicht? Braucht er Futter? Gesunde Igel kommen im Winter allein zurecht. Hier steht, woran du die Ausnahmen erkennst und was dem Igel wirklich hilft.",
  "kurz": "Ein gesunder Igel braucht im Winter keine Hilfe. Anders ist es bei verletzten, kranken, auffallend unterernährten und mutterlosen Tieren. Im Zweifel klärst du mit einer Igelstation oder Tierarztpraxis, was zu tun ist, bevor du den Igel mitnimmst.",
  "sections": [
   ("hilfe", "Wann braucht ein Igel im Winter Hilfe?",
    "Im Winterschlaf verlieren Igel 20 bis 40 Prozent ihres Körpergewichts. Darum fressen sich vor allem Jungigel im Herbst Reserven an, manche sind dafür noch tagsüber unterwegs. Das allein ist kein Notfall.",
    "cols", [("Hilfe nötig", ["Verletzte und kranke Igel", "Auffallend unterernährte Tiere", "Mutterlose, noch unselbstständige Jungtiere",
                              "Jungigel unter dem Winterschlafgewicht, die bei Kälte oder Frost noch herumlaufen", "Igel, die bei Frost oder Schnee unterwegs sind"]),
             ("Meist keine Hilfe nötig", ["Späte Jungigel, die tagsüber Futter suchen, aber weder untergewichtig noch krank sind",
                                          "Gesunde Igel, die bei mildem Winterwetter kurz aufwachen und herumlaufen", "Igel im Winterschlaf: Sie sollen nicht gestört werden"])],
    "Eine feste Gewichtsgrenze in Gramm nennt der NABU auf seiner Igelseite nicht. Frag im Zweifel eine Igelstation oder Tierarztpraxis, ob dein Tier genug wiegt."),
   ("tun", "Was du für Igel im Winter tun kannst", "",
    "tips", [("Laub, Reisig und Totholz liegen lassen", "Laub-, Reisig- und Totholzhaufen, Holzstapel und Trockenmauern dienen Igeln als Unterschlupf."),
             ("Quartiere in Ruhe lassen", "Die meisten Igel schlafen ab Mitte November, bis März oder April, bei Schlechtwetter teils bis Mai. Einmal angelegte Unterschlupfe setzt du nicht mehr um."),
             ("Reisig nicht ungeprüft verbrennen", "Reisighaufen setzt du vor dem Verbrennen vorsichtig um, denn Igelnester können darin liegen."),
             ("Wenn Futter nötig ist: Katzenfutter", "Geeignet ist frisches Katzenfutter, feucht oder trocken, mit hohem Fleischanteil, dazu frisches Wasser. Hundefutter und Speisereste sind ungeeignet. Zufüttern im Garten hilft Jungigeln, die bei beginnender Kälte noch zu leicht sind, nicht."),
             ("Unterkühlter Igel", "Einen unterkühlten Igel wärmst du mit einer lauwarmen, in ein Handtuch gewickelten Wärmflasche. Danach klärst du mit einer Igelstation oder Tierarztpraxis, wie es weitergeht.")], ""),
  ],
  "faq": [("Wann hält der Igel Winterschlaf?", "Die meisten Igel schlafen ab Mitte November und bleiben bis März oder April im Quartier, bei Schlechtwetter teils bis Mai. Dabei sollten sie nicht gestört werden."),
          ("Ist es normal, dass ein Igel im Winter wach ist?", "Bei mildem Winterwetter wachen gesunde Igel zeitweise auf, das ist unproblematisch. Wirkt der Igel krank oder deutlich geschwächt, braucht er Hilfe."),
          ("Was darf ich einem Igel im Winter füttern?", "Wenn Futter nötig ist, nur frisches Katzenfutter mit hohem Fleischanteil und frisches Wasser. Hundefutter und Speisereste sind ungeeignet."),
          ("Wo überwintern Igel im Garten?", "In Laub-, Reisig- und Totholzhaufen, unter Holzstapeln und in Trockenmauern. Igel suchen ihr Winterquartier bei anhaltenden Bodentemperaturen um null Grad auf.")],
  "hinweis": "Kein Ersatz für den Rat einer Igelstation oder Tierarztpraxis.",
  "species": ["igel"],
  "more": [("arten/igel/", "Igel im Porträt", "Merkmale, Nahrung und Tipps für einen igelfreundlichen Garten."),
           ("ratgeber/insekten-ueberwintern/", "Insekten überwintern", "Wo Marienkäfer, Hummeln und Falter den Winter verbringen."),
           ("gartenjahr/november/", "Der Garten im November", "Wer jetzt im Garten unterwegs ist und was zu tun ist."),
           ("ratgeber/nuetzlinge/", "Nützlinge fördern", "Totholz, Laubhaufen und Igelhaus für Helfer im Garten.")],
  "sources": [("NABU: Igel im Garten – Unterschlupf für Winterschläfer", N_IGEL),
              ("NABU: Unterschlupf für Igel im Winter", N_IGEL_WINTER),
              ("NABU: Der Igel im Porträt", N_IGEL_PORTRAET)],
 },
 "insekten-ueberwintern": {
  "title": "Wo überwintern Insekten im Garten?",
  "nav": "Insekten im Winter", "navsub": "Winterquartiere und was du lassen solltest",
  "desc": "Wo Marienkäfer, Hummeln, Schmetterlinge und Wildbienen überwintern und wie du ihnen hilfst: Stängel, Laub und Reisig im Garten lassen. Mit Quellen.",
  "intro": "Wenn im Herbst alles verblüht, sind die Insekten nicht weg. Sie ruhen als Ei, Larve, Puppe oder erwachsenes Tier in Stängeln, Laub, Boden und Totholz. Wer zu gründlich aufräumt, nimmt ihnen das Winterquartier.",
  "kurz": "Abgeblühte Stauden, Laub und Reisig bleiben über den Winter im Garten. Die meisten Insekten überwintern nicht als erwachsenes Tier, sondern als Ei, Larve oder Puppe. Zurückgeschnitten wird erst im Frühjahr.",
  "sections": [
   ("wer", "Wer überwintert wie und wo?",
    "Die Angaben stammen aus den Hinweisen des NABU zum Überwintern von Insekten im Garten.",
    "table", (["Gruppe", "Wie und wo sie überwintert"], [
      ("Marienkäfer", "Erwachsen und schlafend in geschützten Hohlräumen, Mauerritzen oder Dachsparren. Im Garten graben sie sich in Laubhaufen ein und nutzen hohle Stängel.", ["siebenpunkt-marienkaefer", "asiatischer-marienkaefer"]),
      ("Florfliegen", "Erwachsen, meist in Häusern, auf Dachböden oder in Kellern. Im Garten nutzen sie Laub- oder Reisighaufen.", ["florfliege"]),
      ("Ohrwürmer", "Hohle Stängel und Blattachsen von Sonnenblumen und Disteln dienen als Winterquartier.", ["ohrwurm"]),
      ("Hummeln", "Nur die neuen Königinnen überwintern, erwachsen und starr in Ritzen, Totholz, Laub, Boden oder Mäusenestern. Die alten Königinnen und die Arbeiterinnen sterben im Herbst.", ["erdhummel", "steinhummel"]),
      ("Wildbienen", "Als erwachsene Biene oder als Puppe im Kokon, in Pflanzenstängeln, hohlen Ästen, Nisthilfen oder im Boden. Sie schlüpfen im zeitigen Frühjahr.", ["holzbiene", "rote-mauerbiene"]),
      ("Schmetterlinge", "Zitronenfalter, Tagpfauenauge und einige weitere Falter überwintern erwachsen. Der Zitronenfalter hängt an Efeu, Brombeere, Stechpalme oder in hohem Gras, andere Falter brauchen ein frostsicheres Versteck wie Dachstuhl, Geräteschuppen oder Keller. Bei anderen Arten überwintern Ei, Raupe oder Puppe, die Eier liegen oft an abgeblühten Stängeln.", ["zitronenfalter", "tagpfauenauge"]),
      ("Laufkäfer", "Als Larve oder erwachsener Käfer im Boden. Wichtig ist ein humusreicher Boden mit viel Bodenleben.", ["goldlaufkaefer"]),
    ]), ""),
   ("tun", "Was du im Herbst und Winter tun kannst", "",
    "tips", [("Stängel stehen lassen", "Abgeblühte Stauden und Gräser bleiben bis zum Frühjahr stehen. Hohle Stängel und Blattachsen helfen laut NABU wesentlich mehr Arten als die üblichen Insektenhotels."),
             ("Erst im Frühjahr schneiden", "Der NABU rät, Stauden und Gräser erst im Frühjahr zurückzuschneiden, wenn die neue Generation geschlüpft ist, und Wiesen erst im Juni zu mähen."),
             ("Laub liegen lassen", "Laubhaufen sind wichtige Zufluchtsorte für Insekten. Marienkäfer graben sich darin ein, Florfliegen nutzen Laub und Reisig."),
             ("Reisig und Totholz anbieten", "Ein Reisighaufen, besonders zusammen mit Laub, ist ein gutes Winterquartier. Auch ein Baumstumpf oder ein Stück Baumstamm, das im Garten verrotten darf, hilft."),
             ("Offenen Boden zulassen", "Offene Bodenstellen und Sandflächen helfen Arten, die im Boden überwintern, etwa manchen Wildbienen."),
             ("Gefundene Tiere nicht umsetzen", "Überwinternde Marienkäfer, Florfliegen und Falter belässt du möglichst am Fundort."),
             ("Ohne Gift und mit bedecktem Boden", "Der NABU rät, kein Gift zu verwenden und den Boden bedeckt zu halten, zum Beispiel mit Mulch oder Bodendeckern.")], ""),
  ],
  "faq": [("Wo überwintern Marienkäfer?", "Erwachsen und schlafend in geschützten Hohlräumen, Mauerritzen oder Dachsparren. Im Garten graben sie sich in Laubhaufen ein und nutzen hohle Stängel."),
          ("Überwintern Hummeln?", "Nur die neuen Königinnen überwintern, erwachsen und starr in Ritzen, Totholz, Laub, Boden oder Mäusenestern. Die alten Königinnen und Arbeiterinnen sterben im Herbst."),
          ("Wann schneide ich Stauden zurück?", "Erst im Frühjahr, wenn die neue Generation geschlüpft ist. Bis dahin dienen die Stängel als Winterquartier."),
          ("Hilft ein Insektenhotel beim Überwintern?", "Eine Insektennisthilfe nennt der NABU als guten Winterschlafplatz. Hohle Stängel und Blattachsen helfen aber wesentlich mehr Arten als die üblichen Insektenhotels.")],
  "species": ["siebenpunkt-marienkaefer", "asiatischer-marienkaefer", "florfliege", "erdhummel", "steinhummel", "zitronenfalter", "tagpfauenauge", "goldlaufkaefer", "ohrwurm"],
  "more": [("ratgeber/igel-im-winter/", "Igel im Winter", "Wann ein Igel Hilfe braucht und wann nicht."),
           ("gartenjahr/dezember/", "Der Garten im Dezember", "Wer jetzt unterwegs ist und was zu tun ist."),
           ("ratgeber/nuetzlinge/", "Nützlinge fördern", "Wildbienenhotel, Totholz und heimische Blumen."),
           ("insektensommer/", "Insektensommer", "Im Sommer Insekten zählen und dem NABU melden.")],
  "sources": [("NABU: Ruhepause für Sechsbeiner – So überwintern Insekten im Garten", N_INSEKTEN),
              ("NABU: Winterquartiere im Garten", N_QUARTIERE),
              ("NABU: Winter im Garten – Stängel als Insekten-Winterquartiere", N_WINTER)],
 },
}
