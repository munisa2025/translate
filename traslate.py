from deep_translator import GoogleTranslator
#Foydalanuvchidan ma`lumotlarni olish
til = input("Qaysi tildan tarjima qilinsin?(masalan: uz,en,ru):")
tarjima_tili =input("Qaysi tilga tarjima qilinsin?(masalan: uz,en,ru):")
matn = input("Tarjima qilinadigan matinni kiriting:")

tarjima = GoogleTranslator(source=til,target=tarjima_tili).translate(text=matn)
print("\nTarjima natijasi")
print("Asl matn:",matn)
print("Tarjima:",tarjima)