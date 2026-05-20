import matplotlib.pyplot as plt
from tabulate import tabulate
import pandas as pd

# Metni kırmızı arka plan ve beyaz yazı rengiyle göstermek için
text = "\033[41m\033[37mTürkiye'ye gelen yabancı toplam ziyaretçi sayısının yıllara ve aylara göre dağılımı\033[0m\n\n"

# Metni yazdır
print(" "*15,text)

# Excel dosyasını yükle
file_path = 'io8.xlsx'
df = pd.read_excel(file_path, sheet_name='Sheet1')

# İlk satırı başlık yap, gereksiz satırları/sütunları temizle
df.columns = df.iloc[0]  # İlk satırı başlık olarak ayarla
df = df[1:]  # İlk satırı kaldır

# Boş sütunları kaldır
df = df.loc[:, ~df.columns.astype(str).str.contains('Unnamed')]

# Sütunları yeniden adlandır
df.columns = ['Ay/Month', '2019', '2020', '2021', '2022', '2023', '% Değişimi (2019)', '% Değişimi (2022)']

# Fazla boşlukları temizle
df.columns = df.columns.str.strip()
df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

# İndeksi sıfırla
df.reset_index(drop=True, inplace=True)

# Tablonun tamamını yazdır
print(tabulate(df, headers='keys', tablefmt='grid'))

# Excel dosyasını yükle
file_path = 'io9.xlsx'
df = pd.read_excel(file_path, sheet_name='Sheet1')

# İlk satırı başlık yap, gereksiz satırları/sütunları temizle
df.columns = df.iloc[0]  # İlk satırı başlık olarak ayarla
df = df[1:]  # İlk satırı kaldır

# Boş sütunları kaldır
df = df.loc[:, ~df.columns.astype(str).str.contains('Unnamed')]

# Sütunları yeniden adlandır
df.columns = ['Ay/Month', '2019', '2020', '2021', '2022', '2023']

# Fazla boşlukları temizle
df.columns = df.columns.str.strip()
df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

# Verileri sayısal formata çevir
for year in ['2019', '2020', '2021', '2022', '2023']:
    df[year] = pd.to_numeric(df[year], errors='coerce')

# Yığılı çubuk grafik (stacked bar chart) için veriyi hazırlıyoruz
df.set_index('Ay/Month')[['2019', '2020', '2021', '2022', '2023']].plot(kind='bar', stacked=True, figsize=(12, 6))

# Grafik detayları
plt.title('Türkiye\'ye Gelen Yabancı Ziyaretçi Sayısının Yıllara Göre Yığılı Dağılımı', fontsize=14)
plt.xlabel('Aylar', fontsize=12)
plt.ylabel('Ziyaretçi Sayısı', fontsize=12)
plt.xticks(rotation=45)
plt.legend(title='Yıllar', fontsize=10)
plt.tight_layout()
plt.show()

import pandas as pd
from tabulate import tabulate

print("\n")
dosya_yolu = 'io9.xlsx'
veri = pd.ExcelFile(dosya_yolu)
    
# İlk sayfayı okuma
df = veri.parse('Sheet1')

# Veri temizliği
# Gerekli olmayan ilk satırı atlama, sütunları yeniden adlandırma
df_temiz = pd.read_excel(dosya_yolu, sheet_name='Sheet1', skiprows=1)
df_temiz.columns = ['Ay', '2019', '2020', '2021', '2022', '2023']
df_temiz = df_temiz.drop(0)  # Gerekli olmayan satırı kaldırma

# Sayısal sütunları temizleme ve dönüştürme
df_temiz = df_temiz.replace('\.', '', regex=True)  # Noktaları kaldırma
for yil in ['2019', '2020', '2021', '2022', '2023']:
    df_temiz[yil] = pd.to_numeric(df_temiz[yil], errors='coerce')

# İstatistiksel ölçütleri hesaplama
istatistikler = []
for yil in ['2019', '2020', '2021', '2022', '2023']:
    sutun = df_temiz[yil].dropna()  # Eksik değerleri çıkar
    istatistikler.append([
        yil,
        sutun.mean(),
        sutun.median(),
        sutun.mode()[0] if not sutun.mode().empty else None,
        sutun.std(),
        sutun.var()
    ])

# Tabloyu yazdırma
print(tabulate(
    istatistikler,
    headers=['Yıl', 'Ortalama', 'Medyan', 'Mod', 'Standart Sapma', 'Varyans'],
    tablefmt='grid'
))
