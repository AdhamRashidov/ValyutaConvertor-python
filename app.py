import requests

url = "https://cbu.uz/uz/arkhiv-kursov-valyut/json/"
print("Ma'lumotlar yuklanmoqda...")

response = requests.get(url)

try:
    data = response.json()
except requests.exceptions.JSONDecodeError:
    print("Xatolik: API hozirda JSON formatida javob qaytarmadi. Iltimos, keyinroq urunib ko'ring.")
    exit() 

usd_kurs = None

for valyuta in data:
    if valyuta['Ccy'] == 'USD':
        usd_kurs = float(valyuta['Rate'])
        break

if usd_kurs is None:
    print("Xatolik: Dollar kursi ma'lumotlar ichidan topilmadi.")
else:
    print(f"Bugungi Markaziy Bank USD kursi: {usd_kurs} so'm")
    
    uzs_miqdori = float(input("Qancha pulingiz bor (so'mda)? "))
    usd_miqdori = uzs_miqdori / usd_kurs
    
    print(f"Sizning pulingiz: {round(usd_miqdori, 2)} USD bo'ladi.")