penz = float(input("add meg a pénz összegét(Ft): "))
kamat = float(input("add meg a kamatot (%): "))
ev = int(input("Évek száma: "))


megtakaritas = penz * (kamat / 100) * ev


print("ennyi a megtakarítás", megtakaritas)