import pandas as pd
from rich.console import Console
from rich.table import Table

# Excel dosyasının yolunu belirtin
file_path = "io14.xlsx"  # Dosyanızın adıyla değiştirin
 
text = "\033[41m\033[37mTÜRKİYE’YE GELEN YABANCI ZİYARETÇİLERİN MİLLİYETLERİNE GÖRE KARŞILAŞTIRMASI \033[0m"

# Metni yazdır
print(" "*15,text)

# Excel dosyasını okuyun
excel_data = pd.ExcelFile(file_path)

# Sayfaların adlarını listeleyin
sheet_names = excel_data.sheet_names

# İlk sayfayı DataFrame olarak yükleyin
df = pd.read_excel(file_path, sheet_name=sheet_names[0])

# Rich tablosunu oluşturun
console = Console()
table = Table(title="")

# Tablo sütunlarını ekleyin
for column in df.columns:
    table.add_column(str(column))

# Tablo satırlarını ekleyin
for _, row in df.iterrows():
    table.add_row(*[str(value) for value in row])

# Tabloyu yazdırın
console.print(table)

import pandas as pd
import matplotlib.pyplot as plt

# Excel dosyasını okuyun
file_path = 'io14.xlsx'  # Dosyanın adı veya tam yolu
data = pd.ExcelFile(file_path)

# Veriyi okuyup işleyelim
sheet1_data = data.parse('Sheet1')

# Sayısal değerlere dönüştür (Noktaları kaldırarak)
columns = sheet1_data.columns[1:]  # İlk sütun 'Milliyet', diğer sütunlar yıllar
for column in columns:
    sheet1_data[column] = sheet1_data[column].replace(r'[^\d]', '', regex=True).astype(float)

# Her yıl için pasta grafiği çizimi
for year in columns:
    plt.figure(figsize=(8, 8))
    plt.pie(
        sheet1_data[year],
        labels=sheet1_data['Milliyet'],
        autopct='%1.1f%%',
        startangle=90
    )
    plt.title(f"{year} Yılı Ziyaretçi Dağılımı")
    plt.axis('equal')  # Grafiği dairesel yapmak için
    plt.show()

