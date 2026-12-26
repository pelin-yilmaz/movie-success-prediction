# Kütüphaneler
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
)

# Veriyi oku ve ilk incelemeyi yap
df = pd.read_csv("tmdb_5000_movies.csv")

print(df.head())
print("Veri setinin boyutu:", df.shape)
print("Sütun isimleri:", df.columns)
print("Veri tipleri:")
print(df.dtypes)

print("\nSütunlardaki eksik veri sayısı:")
print(df.isna().sum())

print("\nTekrar eden satır sayısı:")
print(df.duplicated().sum())

print("\nBelirtilen sütunlardaki sıfır değer sayısı:")
print(df[["budget", "revenue", "runtime"]].eq(0).sum())

# Temel veri temizleme
film_df = df[
    ["title", "budget", "revenue", "runtime", "popularity", "vote_average", "vote_count"]
].copy()

kosul = (
    film_df[["budget", "revenue", "runtime"]].notna().all(axis=1)
    & (film_df["budget"] > 0)
    & (film_df["revenue"] > 0)
    & (film_df["runtime"] > 0)
)

print("\nBütçesi, hasılatı ve süresi sıfırdan büyük ve eksik olmayan film sayısı:")
print(kosul.sum())

cikarilan_film_sayisi = len(film_df) - kosul.sum()
veri_kaybi_yuzdesi = cikarilan_film_sayisi / len(film_df) * 100
film_df = film_df.loc[kosul].reset_index(drop=True)

print("\nTemizlenen veri setinin boyutu:", film_df.shape)
print("Çıkarılan film sayısı:", cikarilan_film_sayisi)
print(f"Veri kaybı yüzdesi: %{veri_kaybi_yuzdesi:.2f}")
print("Kalan eksik değer sayıları:")
print(film_df.isna().sum())

oysuz_film_sayisi = (film_df["vote_count"] == 0).sum()
film_df = film_df.loc[film_df["vote_count"] > 0].reset_index(drop=True)

print("\nGüncel veri setinin boyutu:", film_df.shape)
print("Çıkarılan oysuz film sayısı:", oysuz_film_sayisi)

# Aykırı ve şüpheli değerleri incele
print("\nBütçesi en düşük 10 film:")
print(film_df.nsmallest(10, "budget")[["title", "budget"]])

print("\nHasılatı en yüksek 10 film:")
print(film_df.nlargest(10, "revenue")[["title", "revenue"]])

print("\nSüresi en kısa 10 film:")
print(film_df.nsmallest(10, "runtime")[["title", "runtime"]])


for sutun in ["budget", "revenue", "runtime"]:
    q1 = film_df[sutun].quantile(0.25)
    q3 = film_df[sutun].quantile(0.75)
    iqr = q3 - q1
    alt_sinir = q1 - 1.5 * iqr
    ust_sinir = q3 + 1.5 * iqr
    aykiri_sayisi = ((film_df[sutun] < alt_sinir) | (film_df[sutun] > ust_sinir)).sum()
    print(f"{sutun} sütunundaki IQR aykırı değer sayısı: {aykiri_sayisi}")

print("Bütçesi 100 doların altında olan film sayısı:",
      (film_df["budget"] < 100).sum())
print("Bütçesi 1.000 doların altında olan film sayısı:",
      (film_df["budget"] < 1000).sum())
print("Bütçesi 10.000 doların altında olan film sayısı:",
      (film_df["budget"] < 10000).sum())

print("Hasılatı 100 doların altında olan film sayısı:",
      (film_df["revenue"] < 100).sum())
print("Hasılatı 1.000 doların altında olan film sayısı:",
      (film_df["revenue"] < 1000).sum())
print("Hasılatı 10.000 doların altında olan film sayısı:",
      (film_df["revenue"] < 10000).sum())

print("\nHasılatı en düşük 10 film:")
print(film_df.nsmallest(10, "revenue")[["title", "budget", "revenue"]])

cikarilan_film_sayisi = (
    (film_df["budget"] < 1000) | (film_df["revenue"] < 1000)
).sum()
film_df = film_df.loc[
    (film_df["budget"] >= 1000) & (film_df["revenue"] >= 1000)
].reset_index(drop=True)

print("\nÇıkarılan film sayısı:", cikarilan_film_sayisi)
print("Güncel veri setinin boyutu:", film_df.shape)

# Temizlenmiş verinin betimsel istatistikleri ve korelasyonu
sayisal_df = film_df.select_dtypes(include="number")

print("\nSayısal değişkenlerin betimsel istatistikleri:")
print(film_df.describe())
print(sayisal_df.agg(["mean", "std", "min", "median", "max"]).round(2))

korelasyon = sayisal_df.corr(method="pearson")
print("\nPearson korelasyon matrisi:")
print(korelasyon.round(2))

# Temizlenmiş veri için grafikler
plt.figure(figsize=(8, 5))
sns.scatterplot(data=film_df, x="budget", y="revenue")
plt.title("Bütçe ve Hasılat İlişkisi")
plt.xlabel("Bütçe (USD)")
plt.ylabel("Hasılat (USD)")
plt.tight_layout()
plt.savefig("figures/butce_hasilat_sacilim.png", dpi=300)
plt.show()

plt.figure(figsize=(8, 5))
sns.histplot(data=film_df, x="vote_average", bins=20)
plt.title("İzleyici Puanlarının Dağılımı")
plt.xlabel("İzleyici Puanı")
plt.ylabel("Film Sayısı")
plt.tight_layout()
plt.savefig("figures/izleyici_puanlari_histogrami.png", dpi=300)
plt.show()

plt.figure(figsize=(9, 7))
sns.heatmap(korelasyon, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Sayısal Değişkenlerin Korelasyon Matrisi")
plt.tight_layout()
plt.savefig("figures/korelasyon_matrisi.png", dpi=300)
plt.show()

# Başarı sınıfını oluştur ve veriyi ayır
film_df["basarili"] = (film_df["revenue"] > film_df["budget"]).astype(int)

sinif_sayilari = film_df["basarili"].value_counts().reindex([0, 1], fill_value=0)
sinif_yuzdeleri = (
    film_df["basarili"].value_counts(normalize=True).reindex([0, 1], fill_value=0) * 100
)

print("Başarısız film sayısı:", sinif_sayilari[0])
print(f"Başarısız film yüzdesi: %{sinif_yuzdeleri[0]:.2f}")
print("Başarılı film sayısı:", sinif_sayilari[1])
print(f"Başarılı film yüzdesi: %{sinif_yuzdeleri[1]:.2f}")

X = film_df[["budget", "runtime", "popularity", "vote_average", "vote_count"]]
y = film_df["basarili"]

X_egitim, X_test, y_egitim, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print("Eğitim verisinin boyutu:", X_egitim.shape)
print("Test verisinin boyutu:", X_test.shape)

print("\nEğitim sınıf dağılımı:")
print(y_egitim.value_counts().sort_index())
print((y_egitim.value_counts(normalize=True).sort_index() * 100).round(2))

print("\nTest sınıf dağılımı:")
print(y_test.value_counts().sort_index())
print((y_test.value_counts(normalize=True).sort_index() * 100).round(2))

# Karar ağacını eğit ve değerlendir
karar_agaci = DecisionTreeClassifier(
    criterion="gini",
    max_depth=5,
    random_state=42
)
karar_agaci.fit(X_egitim, y_egitim)

y_egitim_tahmin_agac = karar_agaci.predict(X_egitim)
y_test_tahmin_agac = karar_agaci.predict(X_test)

print("\nKarar Ağacı Modeli")
print("Eğitim doğruluğu:", accuracy_score(y_egitim, y_egitim_tahmin_agac))
print("Test doğruluğu:", accuracy_score(y_test, y_test_tahmin_agac))
print("\nSınıflandırma raporu:")
print(classification_report(y_test, y_test_tahmin_agac))
print("Karışıklık matrisi:")
print(confusion_matrix(y_test, y_test_tahmin_agac))

# KNN modelini eğit ve değerlendir
olceklendirici = StandardScaler()
X_egitim_olcekli = olceklendirici.fit_transform(X_egitim)
X_test_olcekli = olceklendirici.transform(X_test)

knn_model = KNeighborsClassifier(n_neighbors=5)
knn_model.fit(X_egitim_olcekli, y_egitim)

y_egitim_knn = knn_model.predict(X_egitim_olcekli)
y_test_knn = knn_model.predict(X_test_olcekli)

print("\nKNN eğitim doğruluğu:", accuracy_score(y_egitim, y_egitim_knn))
print("KNN test doğruluğu:", accuracy_score(y_test, y_test_knn))
print("\nKNN sınıflandırma raporu (test verisi):")
print(classification_report(y_test, y_test_knn))
print("KNN karışıklık matrisi (test verisi):")
print(confusion_matrix(y_test, y_test_knn))

# Model performanslarını karşılaştır
sonuclar = pd.DataFrame(
    {
        "Accuracy": [
            accuracy_score(y_test, y_test_tahmin_agac),
            accuracy_score(y_test, y_test_knn)
        ],
        "Macro Precision": [
            precision_score(y_test, y_test_tahmin_agac, average="macro", zero_division=0),
            precision_score(y_test, y_test_knn, average="macro", zero_division=0)
        ],
        "Macro Recall": [
            recall_score(y_test, y_test_tahmin_agac, average="macro", zero_division=0),
            recall_score(y_test, y_test_knn, average="macro", zero_division=0)
        ],
        "Macro F1-score": [
            f1_score(y_test, y_test_tahmin_agac, average="macro", zero_division=0),
            f1_score(y_test, y_test_knn, average="macro", zero_division=0)
        ]
    },
    index=["Karar Ağacı", "KNN"]
)

print("\nModellerin Performans Karşılaştırması:")
print(sonuclar.round(3))

sonuclar.rename(columns={
    "Accuracy": "Doğruluk",
    "Macro Precision": "Macro Kesinlik",
    "Macro Recall": "Macro Duyarlılık",
    "Macro F1-score": "Macro F1 skoru"
}).plot(kind="bar", figsize=(10, 6))

plt.title("Karar Ağacı ve KNN Performans Karşılaştırması")
plt.xlabel("Model")
plt.ylabel("Performans metriği")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.legend(title="Metrikler")
plt.tight_layout()
plt.savefig("figures/model_performans_karsilastirmasi.png", dpi=300)
plt.show()
