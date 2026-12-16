'''
Erstellen Sie eine Klassen-basierte Python-Programmierung für folgendes Szenario:
Ein Bürger kann sich in einer Stadt als Einwohner anmelden. Die neue Stadt übernimmt dabei
die Aufgabe, den Bürger von der vorherigen Stadt abzumelden und ihn bei sich zu
registrieren.
Dazu hat die Stadt eine öffentliche Methode einwohnerAnmelden() und eine nicht öffentliche
Methode einwohnerAbmelden(), d. h. nur die neue Stadt darf den Bürger abmelden, der
Bürger selber darf das nicht.
Tipp: Die neue Stadt ruft dann beim Anmelden die Methode getBewohnteStadt() des Bürgers
auf und meldet diesen dann davon ab.
Beispielcode:
'''

class Buerger:
    def __init__(self, name):
        self.name = name
        self._stadt = None

    def get_bewohnte_stadt(self):
        return self._stadt


class Stadt:
    def __init__(self, name):
        self.name = name
        self._buergerliste = []

    def __str__(self):
        buergerliste = "Bürger von " + self.name + ":\n"
        for buerger in self._buergerliste:
            buergerliste += buerger.name + "\n"
        return buergerliste

    def einwohner_anmelden(self, buerger: Buerger):
        self._buergerliste.append(buerger)
        bewohnte_stadt = buerger.get_bewohnte_stadt()
        if bewohnte_stadt != None:
            bewohnte_stadt._einwohner_abmelden(buerger)
        buerger._stadt = self

    def _einwohner_abmelden(self, buerger: Buerger):
        self._buergerliste.remove(buerger)
    

buerger1 = Buerger("Max Mueller")
buerger2 = Buerger("Bernd Walter")
buerger3 = Buerger("Sarah Maier")
buerger4 = Buerger("Kim Bauer")
stadt1 = Stadt("Kiel")
stadt2 = Stadt("Hamburg")
print("Die Bürger melden sich an...")
stadt1.einwohner_anmelden(buerger1)
stadt1.einwohner_anmelden(buerger2)
stadt2.einwohner_anmelden(buerger3)
stadt2.einwohner_anmelden(buerger4)
print(stadt1)
print(stadt2)
stadt2.einwohner_anmelden(buerger1)
print(stadt1)
print(stadt2)