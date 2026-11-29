menu = {
    "Filtre Kahve": {"fiyat": 75, "stok": 10},
    "Latte": {"fiyat": 95, "stok": 4},
    "Americano": {"fiyat": 80, "stok": 8}
}

toplam_ciro = 0

def masadan_bildirim_al(masa_no, urun, adet, istek_turu="İçecek Yenileme"):
    global toplam_ciro
    print(f"\nBİLDİRİM: Masa {masa_no} -> {istek_turu} ({adet} adet {urun})")
    
    if urun in menu:
        if menu[urun]["stok"] >= adet:
            menu[urun]["stok"] -= adet
            tutar = menu[urun]["fiyat"] * adet
            toplam_ciro += tutar
            print(f"Onaylandı! Tutar: {tutar} TL")
            
            if menu[urun]["stok"] < 5:
                print(f"UYARI: {urun} stoğu kritik seviyede! Kalan: {menu[urun]['stok']}")
        else:
            print(f"HATA: Yetersiz stok! Kalan {urun}: {menu[urun]['stok']}")
    else:
        print("HATA: Ürün menüde bulunamadı.")

def altlik_agirlik_kontrol(masa_no, urun, mevcut_gram, kritik_gram=120):
    print(f"\n[Sensör] Masa {masa_no} | {urun} mevcut ağırlık: {mevcut_gram} g")
    if mevcut_gram < kritik_gram:
        print(f"Bildirim tetiklendi: Masa {masa_no} bardağında içecek azaldı/bitti.")
        masadan_bildirim_al(masa_no, urun, 1, istek_turu="İçecek Yenileme")
    else:
        print(f"Durum normal: Masa {masa_no} bardağında yeterli içecek bulunuyor.")

# --- 1. Akıllı Bardak Altlığı Sensör Simülasyonları ---
altlik_agirlik_kontrol(4, "Latte", 95)
altlik_agirlik_kontrol(2, "Americano", 240)

# --- 2. Manuel / Uygulama İçi Sipariş Bildirimleri ---
masadan_bildirim_al(4, "Latte", 1, "İçecek Yenileme")
masadan_bildirim_al(2, "Filtre Kahve", 2, "Yeni Sipariş")

# --- 3. Gün Sonu Finansal ve Stok Özeti ---
print("\n" + "="*40)
print(f"Gün Sonu Toplam Ciro: {toplam_ciro} TL")
print("Güncel Kalan Stok Durumu:")
for urun_adi, bilgi in menu.items():
    print(f" - {urun_adi}: {bilgi['stok']} adet")
print("="*40)
