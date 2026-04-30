# son topish o'yini
# komputer son o'ylaydi biz topamiz
import random as r
random_son=r.randint(1,10)
taxmin=0
print("Keling o'ylagan sonni topish o'ynaymiz!")
son=int(input("1 dan 10 gacha son o'yladim,topa olasizmi?"))
while True:
    if son < random_son:
        print("Xato,men o'ylagan son bundan kattaroq")
        taxmin = taxmin + 1
        son = int(input("Yana urinip ko'ring: "))

    elif son > random_son:
        print("Xato,men o'ylagan son bundan kichikroq")
        taxmin = taxmin + 1
        son = int(input("Yana urinip ko'ring: "))

    elif son == random_son:
        print(f"TOPDINGIZ! {random_son} o'ylagan edim.{taxmin}ta taxmin bilan topdingiz. Tabriklayman!👍")
        taxmin=taxmin+1
        break


#
# son topish o'yini'
# endi biz son o'ylaymiz komputer topadi'

print("1 dan 10 gacha son o'ylang men topaman!")
input("O'ylagan bo'lsangiz Enter tugmasini bosing...")

past=1
yuqori=10
taxmin_k=0

while True:
    taxmin_k=taxmin_k+1
    random_son_f=r.randint(past,yuqori)

    print(f"Siz {random_son_f} sonini o'yladingiz.")
    javob = input("To'g'ri bo'lsa(T),men o'ylagan son bundan kichikroq(-),yoki kattaroq(+)")

    if javob== "+":
        past=random_son_f+1

    elif javob=="-":
        yuqori=random_son_f-1
    elif javob== "T":
        print(f"Men {taxmin_k} ta taxmin bilan topdim! 🎉")
        oynaymizmi=input("Yana o'ynaymizmi(Ha/Yoq)? ")
        if oynaymizmi== "Ha":
            continue
        elif oynaymizmi== "Yoq":
            break

print(f"Siz {taxmin} ta taxmin bilan topdingiz,Men {taxmin_k} ta taxmin bilan topdim.")
if taxmin > taxmin_k:
    print("Men yuttim 🎉")
elif taxmin_k > taxmin:
    print("Siz yuttingiz,tabriklayman  🎉")


