# ☕ Kampüs Kafe Sistemi (Smart Coaster, Inventory & Analytics)

Kafeler için müşteri gizliliğini koruyan (kamerasız), akıllı bardak altlığı mantığına dayalı sipariş, otomatik stok takip ve veri analizi sistemi.

## 🎯 Projenin Amacı
Kafe işletmelerinde masa ve tüketim durumunu kamera kullanmadan (KVKK ve gizlilik odaklı) takip etmek, siparişlerle entegre otomatik stok yönetimi sağlamak ve satış verilerini analiz ederek işletme kararlarını desteklemektir.

## 📂 Proje Yapısı
* **`veritabani.sql`**: Ürünler (`Urunler`) ve akıllı altlıktan gelen sipariş hareketleri (`Masa_Siparisleri`) için ilişkisel veri tabanı şeması, kritik stok ve popülerlik analiz sorguları.
* **`uygulama.py`**: Akıllı bardak altlığı ağırlık sensörü simülasyonu, otomatik sipariş tetikleme, stok düşüm mekanizması ve gün sonu ciro/stok raporu modülü.
* **`analiz.py`**: `Pandas` kütüphanesi kullanılarak oluşturulan ürün bazlı satış performansı ve en yoğun masa analizi modülü.

## 🛠️ Kullanılan Teknolojiler
* **Programlama Dili & Kütüphaneler:** Python, Pandas
* **Veri Tabanı:** SQL (İlişkisel Veri Tabanı Tasarımı ve Sorgulama)
* **Versiyon Kontrolü:** Git & GitHub

## ⚙️ Temel Özellikler
* **Gizlilik Odaklı Takip:** Kamera yerine ağırlık sensörü verisi mantığıyla masa ve içecek tüketim durumu yönetimi.
* **Otomatik Stok ve Kritik Uyarı:** Sipariş kaydıyla birlikte stok miktarlarının güncellenmesi ve kritik seviyenin (`< 5`) altına düşen ürünler için anlık uyarı.
* **Veri Odaklı İşletme Raporları:** Gün sonu ciro özeti, en çok satılan ürün ve en yoğun masa tespiti.
