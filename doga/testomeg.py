testtomeg=float(input("add neg a testömegedet(kg): "))
testmagassag=float(input("Tadd meg a magasságod(cm): "))

testmagassag2=testmagassag/100

bmi=testtomeg/(testmagassag2*testmagassag2)

print("ennyi a testtömeg indexed: ", round(bmi, 2),)
