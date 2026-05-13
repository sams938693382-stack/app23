import string
import random

def parol_yarat(uzunlik=12):
    # Parol uchun ishlatiladigan belgilar to'plami
    belgilar = string.ascii_letters + string.digits + string.punctuation
    
    # Tasodifiy tanlab olish
    parol = ''.join(random.choice(belgilar) for i in range(uzunlik))
    
    return parol

print("--- 🛡️ Xavfsiz Parol Generatori ---")

try:
    uzunlik = int(input("Parol necha belgidan iborat bo'lsin? (masalan: 16): "))
    if uzunlik < 8:
        print("⚠️ Xavfsizlik uchun kamida 8 ta belgi tavsiya etiladi!")
    
    yangi_parol = parol_yarat(uzunlik)
    
    print("-" * 30)
    print(f"Sizning yangi parolingiz: \n👉 {yangi_parol} 👈")
    print("-" * 30)
    print("Nusxa olib, xavfsiz joyda saqlang!")

except ValueError:
    print("❌ Xato: Iltimos, faqat raqam kiriting.")