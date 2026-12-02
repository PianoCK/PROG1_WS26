class Auto:
    anzahl_autos = 0

    def __init__(self, name):
        self.name = name
        self._kmstand = 0
        Auto.anzahl_autos += 1

    def __del__(self):
        Auto.anzahl_autos -= 1

    def fahren(self, gefahrene_km):
        self._kmstand += gefahrene_km

    def get_kmstand(self):
        return self._kmstand

if __name__ == "__main__":
    auto1 = Auto("BMW")
    auto2 = Auto("BYD")
    print(Auto.anzahl_autos)
    auto1.fahren(50)

