# Film Analizi – GitHub Copilot Kullanımı

## 1. Veri Setinin İncelenmesi

**Amaç:** Veri setinin genel yapısının ve değişkenlerinin belirlenmesi.

**Prompt:**

> Pandas kullanarak tmdb_5000_movies.csv dosyasını oku. İlk 5 satırı, veri setinin boyutunu, sütun isimlerini ve veri tiplerini ekrana yazdıran sade bir Python kodu yaz. Gereksiz yorum satırları ekleme.

---

## 2. Veri Kalitesinin İncelenmesi

**Amaç:** Eksik, tekrarlanan ve sıfır değerlerin tespit edilmesi, sayısal değişkenlerin temel istatistiklerinin incelenmesi.

**Prompt:**

> Mevcut Python koduna her sütundaki eksik veri sayısını, tekrar eden satır sayısını ve sayısal değişkenlerin betimsel istatistiklerini gösteren kodu ekle. Ayrıca budget, revenue ve runtime sütunlarındaki sıfır değerlerin sayısını hesapla. Henüz veri temizleme işlemi yapma.

---

## 3. Veri Ön İşleme Hazırlığı

**Amaç:** Analizde kullanılacak değişkenlerin seçilmesi ve geçerli film kayıtlarının sayısının belirlenmesi.

**Prompt:**

> Mevcut kodu koru. title, budget, revenue, runtime, popularity, vote_average ve vote_count sütunlarını içeren yeni bir DataFrame oluştur. Bütçesi, hasılatı ve süresi sıfırdan büyük olan, ayrıca bu üç sütunda eksik değeri bulunmayan film sayısını hesapla. Orijinal veri setini değiştirme. Basit Python kodu kullan ve gereksiz yorum satırları ekleme.

---

## 4. Veri Temizleme

**Amaç:** Analize uygun olmayan kayıtların çıkarılması ve veri kaybının belirlenmesi.

**Prompt:**

> Mevcut kodda oluşturulan kosul değişkenini kullanarak film_df veri setini filtrele. Filtreleme sonrasında indeksleri yeniden düzenle. Temizlenen veri setinin boyutunu, çıkarılan film sayısını, veri kaybı yüzdesini ve kalan eksik değer sayılarını ekrana yazdır. Orijinal veri setini değiştirme ve gereksiz yorum satırları ekleme.

---

## 5. Keşifsel Veri Analizi

**Amaç:** Temizlenen veri setinin betimsel istatistiklerinin ve değişkenler arasındaki ilişkilerin incelenmesi.

**Prompt:**

> Mevcut kodu koruyarak temizlenen film_df veri setindeki sayısal değişkenlerin ortalama, standart sapma, minimum, medyan ve maksimum değerlerini göster. Ayrıca sayısal değişkenler arasındaki Pearson korelasyon matrisini hesapla. Sonuçları iki ondalık basamakla göster. Sade Python kodu yaz ve gereksiz yorum satırları ekleme.

---

## 6. Veri Görselleştirme

**Amaç:** Değişkenlerin dağılımlarının ve aralarındaki ilişkilerin grafikler yardımıyla incelenmesi.

**Prompt:**

> Mevcut kodu koruyarak temizlenen film_df veri seti için matplotlib ve seaborn kullan. Bütçe ve hasılat arasındaki ilişkiyi gösteren bir saçılım grafiği, izleyici puanlarının dağılımını gösteren bir histogram ve sayısal değişkenlerin korelasyon matrisini gösteren bir ısı haritası oluştur. Grafik başlıkları ve eksen isimleri Türkçe olsun. Grafikleri ayrı ayrı göster. Sade Python kodu yaz.

---

## 7. Aykırı Değerlerin İncelenmesi

**Amaç:** Veri setindeki aykırı ve şüpheli değerlerin belirlenmesi.

**Prompt:**

> Mevcut Python koduna film_df veri setindeki aykırı ve şüpheli değerleri inceleyen kodu ekle. Bütçesi en düşük 10 filmi, hasılatı en yüksek 10 filmi, süresi en kısa 10 filmi ve oy sayısı sıfır olan filmleri ilgili sütunlarıyla birlikte listele. Bütçe, hasılat ve süre değişkenleri için IQR yöntemiyle aykırı değer sayılarını hesapla. Henüz herhangi bir veri silme işlemi yapma. Basit ve anlaşılır Python kodu kullan.

---

## 8. Veri Temizliğinin Tamamlanması

**Amaç:** İzleyici değerlendirmesi bulunmayan filmlerin veri setinden çıkarılması.

**Prompt:**

> Mevcut Python kodunda film_df veri setinden vote_count değeri sıfır olan filmleri çıkar. İndeksleri yeniden düzenle. Güncel veri setinin boyutunu ve çıkarılan film sayısını ekrana yazdır. IQR yöntemiyle belirlenen aykırı değerleri silme. Diğer değişkenlere müdahale etme.

---

## 9. Şüpheli Finansal Verilerin İncelenmesi

**Amaç:** Gerçekçi olmayan bütçe ve hasılat değerlerinin tespit edilmesi.

**Prompt:**

> Mevcut Python koduna film_df veri setinde bütçesi 100, 1000 ve 10000 doların altında olan film sayılarını ayrı ayrı hesaplayan kodu ekle. Aynı işlemi hasılat değişkeni için de yap. Ayrıca hasılatı en düşük 10 filmi başlık, bütçe ve hasılat bilgileriyle listele. Henüz herhangi bir veri silme veya değiştirme işlemi yapma. Basit ve anlaşılır Python kodu kullan.

---

## 10. Şüpheli Finansal Değerlerin Temizlenmesi

**Amaç:** Gerçekçi görünmeyen bütçe ve hasılat değerlerinin analiz üzerindeki etkisini azaltmak.

**Prompt:**

> Bütçesi veya hasılatı 1000 doların altında olan filmleri film_df veri setinden çıkar. Çıkarılan film sayısını ve güncel veri setinin boyutunu ekrana yazdır. Diğer aykırı değerlere müdahale etme. Mevcut kodun devamına eklenebilecek sade bir Python kodu yaz.

---

## 11. Hedef Değişkenin Oluşturulması

**Amaç:** Filmlerin finansal başarı durumuna göre iki sınıfa ayrılması ve sınıf dağılımının incelenmesi.

**Prompt:**

> film_df veri setine basarili isimli yeni bir sütun ekle. Hasılatı bütçesinden büyük olan filmlere 1, diğer filmlere 0 değerini ata. Her iki sınıftaki film sayılarını ve yüzdelik dağılımlarını ekrana yazdır. Mevcut kodun devamına eklenebilecek sade bir Python kodu yaz. Henüz makine öğrenmesi modeli oluşturma.

---

## 12. Eğitim ve Test Verilerinin Hazırlanması

**Amaç:** Bağımlı ve bağımsız değişkenlerin belirlenmesi ve veri setinin eğitim ve test gruplarına ayrılması.

**Prompt:**

> film_df veri setinde budget, runtime, popularity, vote_average ve vote_count sütunlarını bağımsız değişkenler (X), basarili sütununu bağımlı değişken (y) olarak belirle. Scikit-learn train_test_split fonksiyonuyla veriyi %80 eğitim ve %20 test olarak ayır. random_state=42 ve stratify=y kullan. Eğitim ve test verilerinin boyutlarını ve sınıf dağılımlarını ekrana yazdır. Henüz standardizasyon veya model eğitimi yapma. Mevcut kodun devamına eklenebilecek sade bir Python kodu yaz.

---

## 13. Karar Ağacı Modelinin Oluşturulması

**Amaç:** Karar ağacı algoritması ile filmlerin başarı durumunun sınıflandırılması ve model performansının değerlendirilmesi.

**Prompt:**

> Scikit-learn DecisionTreeClassifier kullanarak bir karar ağacı sınıflandırma modeli oluştur. criterion="gini", max_depth=5 ve random_state=42 parametrelerini kullan. Modeli X_egitim ve y_egitim ile eğit. X_test üzerinde tahmin yap. Eğitim ve test doğruluk oranlarını, classification_report ve confusion_matrix sonuçlarını ekrana yazdır. Standardizasyon uygulama. Mevcut kodun devamına eklenebilecek sade bir Python kodu yaz.

---

## 14. K-En Yakın Komşu (KNN) Modelinin Oluşturulması

**Amaç:** Verilerin standardize edilmesi, KNN modelinin eğitilmesi ve sınıflandırma performansının değerlendirilmesi.

**Prompt:**

> Mevcut Python koduna K-En Yakın Komşu (KNN) sınıflandırma modelini ekle. Daha önce oluşturulan eğitim ve test verilerini kullan. StandardScaler ile eğitim verisini standardize et ve aynı dönüşümü test verisine uygula. Komşu sayısını 5 olarak belirle. Eğitim ve test doğruluğunu, test verisinin sınıflandırma raporunu ve karışıklık matrisini ekrana yazdır. Karar ağacı modeline ait değişkenleri değiştirme. Sade ve anlaşılır Python kodu yaz.

---

## 15. Modellerin Performanslarının Karşılaştırılması

**Amaç:** Karar ağacı ve KNN algoritmalarının sınıflandırma performanslarının karşılaştırılması ve sonuçların görselleştirilmesi.

**Prompt:**

> Mevcut karar ağacı ve KNN modellerinin test sonuçlarını kullanarak accuracy, macro precision, macro recall ve macro F1-score değerlerini hesapla. Sonuçları bir pandas DataFrame tablosunda göster. Matplotlib kullanarak iki modelin performans metriklerini gruplandırılmış sütun grafiği ile karşılaştır. Grafik başlığı ve eksen isimleri Türkçe olsun. Modelleri yeniden eğitme ve mevcut değişkenleri değiştirme. Sade ve anlaşılır Python kodu yaz.

---

## 16. Kodun Son Düzenlemesi

**Amaç:** Kodun okunabilirliğinin artırılması ve grafiklerin kaydedilmesi.

**Prompt:**

> Mevcut film_analizi.py dosyasını incele. Kullanılan algoritmaları, model parametrelerini, veri temizleme kriterlerini ve bağımsız değişkenleri değiştirme. Kütüphane importlarını dosyanın başında topla ve tekrar eden importları kaldır. Veri inceleme işlemlerinin sırasını düzelt. Betimsel istatistikleri, korelasyon matrisini ve grafikleri tüm veri temizleme işlemleri tamamlandıktan sonra oluştur. Mevcut dört grafiğin PNG formatında kaydedilmesini sağla. Kod bölümlerini kısa Türkçe yorum satırlarıyla ayır. Yeni analiz, algoritma veya optimizasyon ekleme. Kodu sade ve anlaşılır tut.
