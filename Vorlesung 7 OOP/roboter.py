class Roboter:
    def __init__(self, mein_name, init_health, angriffschaden):
        self.name = mein_name
        self.healthpoints = init_health
        self.angriffschaden = angriffschaden

    def __repr__(self):
        return f"Roboter(\"{self.name}\",{self.healthpoints},{self.angriffschaden})"

    def get_hit(self, hit):
        print(f"Aaaaah. {self.name} wurde getroffen mit {hit} Points.")
        self.healthpoints -= hit
        if self.healthpoints <= 0:
            print(f"{self.name} fällt um.")

    def greift_an(self, gegner: Roboter):
        gegner.get_hit(self.angriffschaden)

    def fight(self):
        print(f"{self} macht Tschak!")


r2d2 = Roboter("R2D2", 30, 10)
t2 = Roboter("T2", 100, 20)
print(r2d2)
print(t2)
r2d2.greift_an(t2)
t2.greift_an(r2d2)
t2.greift_an(r2d2)

