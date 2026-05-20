from bs4 import BeautifulSoup
import requests
import pandas as pd
from rich.console import Console
from rich.table import Table
import os

# Wikipedia sayfasının URL'si
url = 'https://tr.wikipedia.org/wiki/T%C3%BCrkiye%27de_turizm#%C4%B0statistikler'

# Sayfayı indir
page = requests.get(url)

# HTML içeriğini BeautifulSoup ile ayrıştır
soup = BeautifulSoup(page.content, 'html.parser')

# İlgili sınıflara sahip tabloları bul
table_classes = ['wikitable sortable jquery-tablesorter', 'wikitable']  # İstediğiniz tablo sınıfları
all_tables = []  # Tüm tabloları saklamak için bir liste

for table_class in table_classes:
    tables = soup.find_all('table', {'class': table_class})
    all_tables.extend(tables)  # Her sınıf için tabloları topluyoruz

if not all_tables:
    print("Hiçbir tablo bulunamadı!")
else:
    dataframes = []  # Tüm tabloları saklamak için bir liste
    console = Console()  # Rich Console

    for idx, table in enumerate(all_tables):
        # Her tablo için başlıkları al
        headers = [header.text.strip() for header in table.find_all('th')]

        if not headers:
            print(f"Tablo {idx + 1} için başlıklar bulunamadı!")
            continue

        # Her tablo için geçici bir DataFrame oluştur
        df = pd.DataFrame(columns=headers)

        # Tablo satırlarını al
        rows = table.find_all('tr')
        for row in rows[1:]:  # İlk satır başlıklar olduğu için atlanır
            cells = row.find_all('td')
            row_data = [cell.text.strip() for cell in cells]
            if row_data:
                df.loc[len(df)] = row_data

        # Tabloyu listeye ekle
        dataframes.append(df)

        # Rich ile tabloyu görsel olarak yazdır
        rich_table = Table(title=f"Tablo {idx + 1}")
        for header in headers:
            rich_table.add_column(header)

        for _, row in df.iterrows():
            rich_table.add_row(*[str(value) for value in row])

        console.print(rich_table)
        print("\n")

        # Tabloyu CSV dosyasına kaydet
        filename = f"turizm_tablosu_{idx + 1}.csv"
        df.to_csv(filename, index=False)
        print(f"Tablo {idx + 1} başarıyla '{filename}' dosyasına kaydedildi!")

# Excel dosyasının doğru yolunu belirtin
excel_path = r"C:\Users\zhany\OneDrive\Рабочий стол\Ist.Ols.proje\IO.proje\para_geliri_h.xlsx"

# Dosyanın var olup olmadığını kontrol et
if not os.path.exists(excel_path):
    print(f"Dosya bulunamadı: {excel_path}")
else:
    print(f"Dosya bulundu: {excel_path}")

    # Excel dosyasını yükleme
    excel_data = pd.ExcelFile(excel_path)

    # Dosyadaki tüm sayfa isimlerini yazdır
    print("Sayfa İsimleri:", excel_data.sheet_names)

    # Her sayfayı ayrı ayrı okuyup yazdırma
    for sheet_name in excel_data.sheet_names:
        print(f"Sayfa: {sheet_name}")

        # Sayfayı DataFrame olarak oku
        df = excel_data.parse(sheet_name=sheet_name)

        df = df.fillna('')  # Eksik değerleri boş string ile doldur

        # Rich ile tabloyu görsel olarak yazdır
        rich_table = Table(title=f"{sheet_name} Sayfası")
        for column in df.columns:
            rich_table.add_column(str(column))

        for _, row in df.iterrows():
            rich_table.add_row(*[str(value) for value in row])

        console.print(rich_table)
        print("\n")
            