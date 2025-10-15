import math


befogo1=float(input("az első befogó hossza(cm): "))
befogo2=float(input("a második befogó hossza(cm): "))


atfogo = math.sqrt(befogo1**2 + befogo2**2)


print("Az átfogó hossza: ", round(atfogo, 2), "cm")



