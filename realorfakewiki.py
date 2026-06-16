import random
#kategorien = {

#}

fake_titel = [
    "Mondbrillen-Theorie",
    "Käseplanet",
    "Gläserner Drache",
    "Schlafender Algorithmus",
    "Wolkenmaschine von Prag",
    "Digitale Bananenrepublik",
    "Unsichtbarer Leuchtturm",
    "Mechanisches Katzenorchester",
    "Regenbogenvulkan",
    "Taschenuniversum",
    "Kaffeekrieg von 1842",
    "Silberner Kartoffelorden",
    "Der wandernde Bildschirm",
    "Eiscreme-Revolution",
    "Schattenbibliothek von Hamburg",
    "Fliegender Kirchturm",
    "Roboterpinguin",
    "Zeitstaub-Experiment",
    "Magnetischer Regen",
    "Das lachende Telefon",
    "Der grüne Uhrmacher",
    "Papierkrieg von Lübeck",
    "Die singende Brücke",
    "Kupferner Regenbogen",
    "Wasserpost von Bremen",
    "Der leise Vulkan",
    "Schokoladenaufstand von 1912",
    "Elektrischer Maulwurf",
    "Die vergessene Ampel",
    "Kristallene Windmühle",
    "Der wandernde Leuchtturm",
    "Blaue Kartoffelkrise",
    "Sonnenhut-Experiment",
    "Die mechanische Schildkröte",
    "Goldener Schneebesen",
    "Das flüsternde Archiv",
    "Wolkenpost von Wien",
    "Der letzte Regenschirm",
    "Eiserner Pudding",
    "Die schwebende Bibliothek",
    "Königreich der Taschenuhren",
    "Der unsichtbare Bahnhof",
    "Limonadenkrieg von 1878",
    "Die gläserne Bäckerei",
    "Silberfisch-Orchester",
    "Magnetische Bohnen",
    "Der blaue Elefantenorden",
    "Schattenmarkt von Köln",
    "Die tanzende Laterne",
    "Künstlicher Nebel von Zürich",
    "Der rote Kompass",
    "Wolkensteuer",
    "Die sprechende Landkarte",
    "Eisernes Gänseblümchen",
    "Kartonrepublik",
    "Der vergessene Fahrstuhl",
    "Zitronenvertrag von 1904",
    "Die mechanische Wolke",
    "Unsichtbare Stadtmauer",
    "Der singende Globus",
    "Kaffeekönigreich",
    "Die goldene Telefonzelle",
    "Schattenbahn",
    "Der elektrische Frosch",
    "Wandernder Kirchturm von Mainz",
    "Die blaue Suppenkrise",
    "Silberne Drachenordnung",
    "Der schlafende Kompass",
    "Papierplanet",
    "Das letzte Katzenorakel",
    "Regenbogenmaschine von Dresden",
    "Der fliegende Briefkasten",
    "Zuckerschlacht von 1883",
    "Die unsichtbare Universität",
    "Kristallpost",
    "Der mechanische Bananenhändler",
    "Sonnenstaub-Theorie",
    "Die schwebende Straßenbahn",
    "Eiscremevertrag",
    "Der geheime Wolkenrat",
    "Kupfermond",
    "Die lachende Sternwarte",
    "Der wandernde Algorithmus",
    "Schokoladenrepublik",
    "Unsichtbarer Kartoffelmarkt",
    "Die gläserne Trompete",
    "Kaffeebahn von Hamburg",
    "Magnetischer Kirschbaum",
    "Der blaue Schattenorden",
    "Elektrische Pilzkrise",
    "Die silberne Teekanne",
    "Wolkenkrieg von 1765",
    "Der letzte Papierdrache",
    "Käseaufstand von Bern",
    "Die schlafende Maschine",
    "Roter Nebel von Leipzig",
    "Der sprechende Fahrplan",
    "Kristallene Bananeninsel",
    "Das wandernde Theater",
    "Unsichtbare Schachschule",
    "Der goldene Taschenrechner",
    "Mondpost von Prag",
    "Die blaue Marmeladenkrise",
    "Elektrisches Katzenparlament",
    "Der vergessene Tunnel",
    "Schattenleuchtturm",
    "Die singende Bibliothekarin",
    "Kupferner Kartoffelkrieg",
    "Der flüsternde Roboter",
    "Regensteuer von Wien",
    "Das gläserne Königreich",
    "Mechanischer Regenwurm",
    "Die letzte Wolkenfabrik",
    "Silberner Apfelorden",
    "Der unsichtbare Marktplatz",
    "Kaffeerevolution von 1921",
    "Die tanzende Windmühle",
    "Blaue Telefon-Theorie",
    "Der schlafende Bahnhof",
    "Zitronenkrieg von München",
    "Die goldene Nebelmaschine",
    "Kartonkrieg von 1849",
    "Der elektrische Leuchtturm",
    "Schattenuniversität von Bremen",
    "Die mechanische Melone",
    "Unsichtbarer Regenbogen",
    "Der singende Taschenatlas",
    "Kristallene Mondbrücke",
    "Wolkenrepublik",
    "Die fliegende Bananenpost",
    "Roter Kartoffelorden",
    "Der lachende Fahrstuhl",
    "Silberne Suppenmaschine",
    "Die vergessene Sternkarte",
    "Magnetischer Schneemann",
    "Käsekrieg von 1891",
    "Der gläserne Algorithmus",
    "Papierne Dampfmaschine",
    "Die blaue Schattenbibliothek",
    "Elektrische Zitronenkrise",
    "Der wandernde Bleistift",
    "Wolkenparlament",
    "Die unsichtbare Oper",
    "Kupferne Teekannenrevolution",
    "Der schwebende Marktplatz",
    "Kristalltelefon",
    "Die letzte Käsebrücke",
    "Magnetische Bibliothek",
    "Sonnenbrillenkrieg von 1933",
    "Der rote Roboterorden",
    "Fliegende Kartoffelbahn",
    "Die gläserne Republik",
    "Schattenmaschine von Nürnberg",
    "Der mechanische Regenbogen",
    "Eiscremeparlament",
    "Die singende Stadtmauer",
    "Unsichtbarer Uhrenturm",
    "Silberne Wolkensteuer",
    "Der letzte Schokoladenvertrag",
    "Papierdrache von Leipzig",
    "Die blaue Nebelbrücke",
    "Kaffeekompass",
    "Der elektrische Apfelbaum",
    "Wandernder Leuchtturm von Kiel",
    "Die mechanische Sternwarte",
    "Gläserner Kartoffelorden",
    "Der schlafende Briefkasten",
    "Regenbogenvertrag von 1815",
    "Schattenpost",
    "Die fliegende Universität",
    "Kupferne Wolkenfabrik",
    "Der lachende Globus",
    "Magnetischer Käsekuchen",
    "Die unsichtbare Eisenbahn",
    "Silberner Regenwurm",
    "Zitronenaufstand von 1862",
    "Der blaue Uhrenturm",
    "Kartonparlament",
    "Die singende Dampfmaschine",
    "Taschenplanet",
    "Der goldene Nebelorden",
    "Elektrische Marmelade",
    "Die wandernde Telefonzelle",
    "Wolkenarchiv von Salzburg",
    "Der mechanische Drache",
    "Unsichtbare Mondstation",
    "Die gläserne Kartoffel",
    "Schokoladenbahn",
    "Roter Schattenmarkt",
    "Der flüsternde Algorithmus",
    "Silberne Windmaschine",
    "Die letzte Bananeninsel",
    "Kupferkrieg von 1777",
    "Der schwebende Kompass",
    "Papierbibliothek von Zürich",
    "Magnetische Trompete",
    "Die blaue Käsekrise",
    "Roboterorden von Prag",
    "Der singende Leuchtturm",
    "Zeitstaub-Revolution"
]

reale_titel = [
"Katzenklavier",
"Bananenrepublik",
"Kartoffelkrieg",
"Wolpertinger",
"Schachtürke",
"Krieg der Ströme",
"Butterberg",
"Elefantenrunde",
"Spaghettibaum",
"Rattenkönig"
]

def spielregeln():
    print("""HIER SIND DIE SPIELREGELN:
    Du bekommst drei Wikipedia-Titel genannt
    Nur einer davon ist echt
    Wähle und tippe 1, 2 oder 3
    Jede richtige Antwort erhält einen Punkt
    Für Bestenliste tippe: beste 
    Um das Spiel zu beenden: exit
    Drücke [Enter] zum Starten!""")

antwortliste = []

def zufallstitel():
    print("WELCHER TITEL IST REAL?")
    wort1 = random.choice(reale_titel)
    wort2 = random.choice(fake_titel)
    wort3 = random.choice(fake_titel)
    richtige_antwort = wort1
    antwortliste.append(wort1)
    antwortliste.append(wort2)
    while wort2 == wort3:
        wort3 = random.choice(fake_titel)
    antwortliste.append(wort3)
    random.shuffle(antwortliste)
    print(f"1: {antwortliste[0]}, 2: {antwortliste[1]}, 3: {antwortliste[2]}")

    return antwortliste, richtige_antwort

#rangliste = {
#    "{name}" : {punktezaehler}
#}

#def rangliste():

rundenzaehler = 1
punktezaehler = 0

print(f"Willkommen zu FAKE OR REAL WIKI?!")
spielregeln()
eingabe = input("")

while rundenzaehler <= 10:
    antwortliste, richtige_antwort = zufallstitel()
    eingabe = input("Tippe 1, 2 oder 3: ")
    if eingabe == "exit":
        break

#    elif eingabe == ("beste"):
#        rangliste()

    elif eingabe == "regeln":
        spielregeln()

    if eingabe == "1":
        rundenzaehler += 1
        if antwortliste[0] == richtige_antwort:
            print("RICHTIG")
            punktezaehler +=1
            print(f"{punktezaehler} / 10")
        else:
            print("FALSCH")
            print(f"{punktezaehler} / 10")
    elif eingabe == "2":
        rundenzaehler += 1
        if antwortliste[1] == richtige_antwort:
            print("RICHTIG")
            punktezaehler +=1
            print(f"{punktezaehler} / 10")
        else:
            print("FALSCH")
            print(f"{punktezaehler} / 10")
    elif eingabe == "3":
        rundenzaehler += 1
        if antwortliste[2] == richtige_antwort:
            print("RICHTIG")
            punktezaehler +=1
            print(f"{punktezaehler} / 10")
        else:
            print("FALSCH")
            print(f"{punktezaehler} / 10")

name = input("Gib Deinen Namen ein um auf der Bestenliste zu stehen: ")
print("BESTENLISTE")