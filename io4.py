import pandas as pd
from bs4 import BeautifulSoup
import requests
from io import StringIO
from tabulate import tabulate  # Tabulate kütüphanesi
import matplotlib.pyplot as plt  # Grafik için

# URL'den tabloyu çekme
url = 'https://www.altid.org.tr/bilgi-hizmetleri/turkiyeye-gelen-yabanci-ziyaretci/'
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

# Tabloyu seçme ve işleme
table_html = str(soup.find_all('table')[0])  # İlk tabloyu seçiyoruz
df = pd.read_html(StringIO(table_html))[0]  # Tabloyu DataFrame'e dönüştürme

# Veri kontrolü ve düzenleme
df.columns = df.columns.astype(str)  # Başlıkların düzgün string olması
df = df.dropna(how="all")  # Tablodaki tamamen boş satırları temizleme

# Sayısal dönüşüm
for col in df.columns[1:]:  # İlk sütun (AY) hariç tüm sütunlar
    df[col] = pd.to_numeric(df[col], errors='coerce')  # Sayısal veri türüne dönüştürme

# Tabulate ile tablo oluşturma (orijinal formu koruyarak, indeksleri gizleme)
table = tabulate(df, headers="keys", tablefmt="grid", showindex=False)
print(table)

# Grafik için hazırlık
df.set_index(df.columns[0], inplace=True)  # İlk sütunu (AY) indeks yapma

# Grafik oluşturma (çizgi grafik)
df.plot(kind='line', marker='o', figsize=(10, 6))  # Çizgi grafik
plt.title("Yıllara Göre Ziyaretçi Sayıları", fontsize=16)
plt.xlabel("Ay", fontsize=12)
plt.ylabel("Ziyaretçi Sayısı", fontsize=12)
plt.legend(title="Yıllar", fontsize=10)
plt.grid(True, linestyle='--', alpha=0.6)
plt.tight_layout()

# Grafiği gösterme
plt.show()
