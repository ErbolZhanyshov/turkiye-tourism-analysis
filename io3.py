import pandas as pd
import matplotlib.pyplot as plt
from tabulate import tabulate

# Metni kırmızı arka plan ve beyaz yazı rengiyle göstermek için
text = "\033[42m2019-2023 YILLARI ARASI DÖNEMİNDE  TOPLAM TURİZM GELİRİ KARŞILAŞTIRMASI (1000$)\033[0m"

# Metni yazdır
print("\n")
print(text)

# Excel dosyasını yükle
file_path = 'io12.xlsx'
df = pd.read_excel(file_path, sheet_name='Sheet1')

# İlk satırı başlık yap, gereksiz satırları/sütunları temizle
df.columns = df.iloc[0]  # İlk satırı başlık olarak ayarla
df = df[1:]  # İlk satırı kaldır

# Boş sütunları kaldır
df = df.loc[:, ~df.columns.astype(str).str.contains('Unnamed')]

# Sütunları yeniden adlandır
df.columns = ['2019', '2020', '2021', '2022', '2023']

# Fazla boşlukları temizle
df.columns = df.columns.str.strip()
df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

# İndeksi sıfırla
df.reset_index(drop=True, inplace=True)

# Tablonun tamamını yazdır
print(tabulate(df, headers='keys', tablefmt='grid'))

# Verileri grafik için hazırla
years = df.columns  # Yıllar
values = df.iloc[0]  # Veri satırını al

# Histogram grafiği oluşturma
plt.figure(figsize=(10, 6))

# Renk paleti
colors = ['#FF5733', '#33FF57', '#3357FF', '#FF33A6', '#FFC300']

# Her yılın verisini bir histogram olarak çizme
plt.bar(years, values, color=colors, edgecolor='black')

# Her çubuğun üstüne değer ekleme
for i, value in enumerate(values):
    plt.text(years[i], value + 50, f'{value}', ha='center', va='bottom', fontsize=10, color=colors[i])

# Başlık, etiketler ve renkleri düzenleme
plt.title('2019-2023 Yılları Arası Turizm Geliri Karşılaştırması (1000$)', fontsize=14, fontweight='bold', color='#2C3E50')
plt.xlabel('Yıl', fontsize=12, fontweight='bold')
plt.ylabel('Turizm Geliri (1000$)', fontsize=12, fontweight='bold')
plt.xticks(years, fontsize=10, rotation=45, color='#34495E')
plt.yticks(fontsize=10, color='#34495E')

# Grafik düzenlemeleri
plt.grid(True, linestyle='--', alpha=0.6)

# Grafiği göster
plt.tight_layout()  # Grafiğin düzenini optimize et
plt.show()
