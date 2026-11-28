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

masadan_bildirim_al(4, "Latte", 1, "İçecek Yenileme")
masadan_bildirim_al(2, "Filtre Kahve", 2, "Yeni Sipariş")
print(f"\nGün Sonu Toplam Ciro: {toplam_ciro} TL")
