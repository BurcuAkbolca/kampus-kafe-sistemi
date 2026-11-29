 -- Ürünler Tablosu
CREATE TABLE Urunler (
    urun_id INT PRIMARY KEY,
    urun_adi VARCHAR(50),
    fiyat DECIMAL(10, 2),
    stok_miktari INT
);

-- Akıllı Bardak Altlığından Gelen Bildirimler ve Siparişler Tablosu
CREATE TABLE Masa_Siparisleri (
    siparis_id INT PRIMARY KEY,
    masa_no INT,
    urun_id INT,
    adet INT,
    bildirim_tipi VARCHAR(30),
    FOREIGN KEY (urun_id) REFERENCES Urunler(urun_id)
);

-- Örnek Ürünler
INSERT INTO Urunler VALUES (1, 'Filtre Kahve', 75.00, 50);
INSERT INTO Urunler VALUES (2, 'Latte', 95.00, 4);
INSERT INTO Urunler VALUES (3, 'Americano', 80.00, 30);

-- Örnek Masa Bildirimleri
INSERT INTO Masa_Siparisleri VALUES (101, 4, 2, 1, 'Icecek Yenileme');
INSERT INTO Masa_Siparisleri VALUES (102, 2, 1, 2, 'Yeni Siparis');

-- Kritik Stok (5'in altı) Kontrolü
SELECT urun_adi, stok_miktari FROM Urunler WHERE stok_miktari < 5;

-- 1. En çok sipariş edilen veya yenilenen içecekleri sıralama (Popülerlik Analizi)
SELECT urun_id, SUM(adet) AS toplam_satilan_adet 
FROM Masa_Siparisleri 
GROUP BY urun_id 
ORDER BY toplam_satilan_adet DESC;

-- 2. Toplam stok değerini hesaplama (Finansal Envanter Analizi)
SELECT urun_adi, (fiyat * stok_miktari) AS toplam_stok_degeri 
FROM Urunler;
