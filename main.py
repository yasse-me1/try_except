# try:
#     a = int(input("a kirit (faqatm son bo'lsin: "))
#     b = int(input("b kirit (faqat son bo'lsin: )"))

#     print(a / b)
# except Exception as error:
#     print(error)

# # except ZeroDivisionError:
# #     print("0 ga bo'lish muumkin emas!")
# print("Salom")


# a = int(input("a kirit (faqatm son bo'lsin: "))
# b = int(input("b kirit (faqat son bo'lsin: )"))

# print(a / b)
# try:

#     mevalar = ["olma" , "anor", "banan" , "shaftoli"]
#     index1 = int(input("indexini kiriting: "))
#     print(mevalar[index1])
# except IndexError:
#     print("index xato")
# except ValueError:
#     print("Qiymat xato kiritilgan")
#HOMEWORK
# #1.Foydalanuvchidan son kiritishni so‘rab, noto‘g‘ri kiritilsa, dasturni to‘xtatmasdan davom etishini ta’minlash. 
# while  True:

#     try:
#         son = int(input("Sonni kiriting: "))
#         break
#     except Exception as error:
#         print("Xato!!!")
    
# #2.Ikki sonni bo‘lib natijani chiqarish, agar bo‘linuvchi 0 bo‘lsa, mos keluvchi xatolik xabarini chiqarish
# try:
#     a = int(input("a Sonni kiriting: "))
#     b = int(input("b sonni kiriting: "))
#     natija = a // b
# except ZeroDivisionError:
#     print("(xato) 0 kiritmang ")
# else:
#     print("natija" , natija)
# #3.Listdan indeks bo‘yicha qiymat olish va indeks diapazondan tashqarida bo‘lsa, xatolikni ushlash
# try:
#     list1 = [0,1,2,3,4,5,6,7,8,9]
#     index1 = list[3]
# except IndexError:
#     print("Index xato kiritildi")
# else:
#     print(index1)
# #4.Fayl ochish jarayonida xatolik yuzaga kelsa, foydalanuvchiga tushunarli xabar chiqarish.
# try:
#     fayl = open("malumot.txt", "r") 
#     matn = fayl.read()
#     print(matn)
#     fayl.close()
# except FileNotFoundError:
#     print("Bunday fayl yo'q")
# except FileExistsError:
#     print("Bunday fayl allaqachon bor!")
#5.O‘zgaruvchining turi mos kelmasa (TypeError), xatolikni ushlab, dasturni davom ettirish.\
while True:

    try:
        a = int(input("a ni kirit: "))
        b = (input("b ni kirit: "))
        natija = a // b
    except TypeError:
        print("Malumot turi to'g'ri emas!")
    else:
        print(natija)

