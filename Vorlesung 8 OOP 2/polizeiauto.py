from auto import Auto

auto1 = Auto("BMW")
auto1.fahren(50)
print(auto1.get_kmstand())

class Polizeiauto(Auto):

    def __init__(self, name, funkkennung):
        # super().__init__(name) # ruft die Init-Methode der Elternklasse auf
        Auto.__init__(self, name) # ruft die Init-Methode der Elternklasse auf
        self.funkkennung = funkkennung

    def lalülala(self):
        print("Lalülala")

polizeitauto1 = Polizeiauto("SH 1007", funkkennung=1007867)
polizeitauto1.fahren(250)
print(polizeitauto1.get_kmstand())
polizeitauto1.lalülala()