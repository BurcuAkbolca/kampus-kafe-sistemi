import pandas as pd

# Masalardan gelen sipariş verileri (veritabani.sql ve uygulama.py ile uyumlu)
veri = {
    "Masa_No":,
    "Urun": ["Filtre Kahve", "Latte", "Americano", "Latte", "Filtre Kahve", "Latte"],
    "Adet":,
    "Birim_Fiyat": [75, 95, 80, 95, 75, 95]
}

df = pd.DataFrame(veri)
df["Toplam_Tutar"] = df["Adet"] * df["Birim_Fiyat"]

# 1. Ürün Bazlı Satış Raporu
urun_ozet = df.groupby("Urun")[["Adet", "Toplam_Tutar"]].sum()
print("--- ÜRÜN BAZLI SATIŞ RAPORU ---")
print(urun_ozet)

# 2. En Çok Bildirim Gelen (En Yoğun) Masa
en_yogun_masa = df.groupby("Masa_No")["Adet"].sum().idxmax()
print(f"\nEn Çok Sipariş Veren Masa: Masa {en_yogun_masa}")
print(f"En Çok Satılan Ürün: {urun_ozet['Adet'].idxmax()}")
