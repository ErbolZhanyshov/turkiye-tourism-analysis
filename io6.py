import pandas as pd
import matplotlib.pyplot as plt

# بيانات السياحة في تركيا من 1995 إلى 2021 (عدد السياح، الإيرادات، نسبة الناتج المحلي الإجمالي)
data_turizm = {
    "Yıl": [2021, 2020, 2019, 2018, 2017, 2016, 2015, 2014, 2013, 2012, 2011, 2010, 2009, 2008, 2007, 2006, 2005, 2004, 2003, 2002, 2001, 2000, 1999, 1998, 1997, 1996, 1995],
    "Turist Sayısı (milyon)": [29.93, 15.97, 51.75, 46.11, 37.97, 30.91, 41.11, 41.63, 39.86, 37.72, 36.77, 33.00, 31.76, 31.14, 27.22, 19.82, 20.27, 16.83, 13.34, 12.79, 10.78, 9.59, 6.89, 8.96, 9.04, 7.97, 7.08],
    "Gelirler (milyar $)": [27.90, 13.77, 41.42, 36.79, 31.99, 26.51, 35.65, 40.03, 37.98, 31.57, 30.30, 26.32, 26.33, 26.45, 21.66, 19.14, 20.76, 15.89, 13.20, 11.90, 10.07, 7.64, 5.20, 7.18, 7.00, 5.65, 4.96],
    "GSYİH Oranı (%)": [3.4, 1.9, 5.4, 4.7, 3.7, 3.0, 4.1, 4.3, 4.0, 3.6, 3.6, 3.4, 4.1, 3.4, 3.2, 3.4, 4.1, 3.9, 4.2, 5.0, 5.0, 2.8, 2.0, 2.6, 3.7, 3.1, 2.9]
}

# تحويل البيانات إلى DataFrame
df_turizm = pd.DataFrame(data_turizm)

# رسم بياني لعدد السياح في تركيا
plt.figure(figsize=(10, 6))
plt.plot(df_turizm["Yıl"], df_turizm["Turist Sayısı (milyon)"], marker='o', linestyle='-', color='blue')
plt.title("Türkiye'ye Gelen Turist Sayısı (1995-2021)")
plt.xlabel("Yıl")
plt.ylabel("Turist Sayısı (Milyon)")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# رسم بياني لإيرادات السياحة في تركيا
plt.figure(figsize=(10, 6))
plt.plot(df_turizm["Yıl"], df_turizm["Gelirler (milyar $)"], marker='o', linestyle='-', color='orange')
plt.title("Türkiye Turizm Gelirleri (1995-2021)")
plt.xlabel("Yıl")
plt.ylabel("Gelirler (Milyar $)")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# رسم بياني للنسبة المئوية للإيرادات من الناتج المحلي الإجمالي
plt.figure(figsize=(10, 6))
plt.plot(df_turizm["Yıl"], df_turizm["GSYİH Oranı (%)"], marker='o', linestyle='-', color='green')
plt.title("Türkiye Turizm Gelirlerinin GSYİH Oranı (1995-2021)")
plt.xlabel("Yıl")
plt.ylabel("GSYİ H Oranı (%)")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# بيانات السياحة من الدول
data_davranis = {
    "Ülke": ["Rusya", "Almanya", "Bulgaristan", "Birleşik Krallık", "İran", "Gürcistan", "Ukrayna", "Irak", "Hollanda", "Azerbaycan", "Polonya", "Fransa", "Yunanistan", "Romanya", "ABD"],
    "2015": [3649003, 5580792, 1821480, 2512139, 1700385, 1911832, 706551, 1094144, 1232487, 602488, 550779, 847259, 755414, 441097, 798787],
    "2016": [866256, 3890074, 1690766, 1711481, 1665160, 2206266, 1045043, 420831, 906336, 606223, 205701, 555151, 593150, 357473, 459493],
    "2017": [4715438, 3584653, 1852867, 1658715, 2501948, 2438730, 1284735, 896876, 799006, 765514, 296120, 578524, 623705, 423868, 329257],
    "2018": [5964631, 4512360, 2386885, 2254871, 2001744, 2069392, 1386934, 1172896, 1013642, 858506, 646365, 731379, 686891, 641484, 448327],
    "2019": [7017657, 5027472, 2713464, 2562064, 2102890, 1995254, 1547996, 1374896, 1117290, 901723, 880839, 875957, 836882, 763320, 578074]
}

# تحويل البيانات إلى DataFrame
df_davranis = pd.DataFrame(data_davranis)

# رسم بياني لدول السياحة
plt.figure(figsize=(12, 8))
for country in df_davranis["Ülke"]:
    plt.plot(df_davranis.columns[1:], df_davranis[df_davranis["Ülke"] == country].iloc[0, 1:], label=country)
plt.title("Türkiye'ye Gelen Turist Sayısı Ülkeler Bazında (2015-2019)")
plt.xlabel("Yıl")
plt.ylabel("Turist Sayısı")
plt.xticks(rotation=45)
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# بيانات 2003-2020
data_2003_2020 = {
    "Yıl": [2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022],
    "Ortalama Harcama ($)": [850, 843, 842, 803, 770, 820, 783, 755, 778, 795, 824, 828, 756, 705, 681, 647, 666, 762, 762, 900]
}

# تحويل البيانات إلى DataFrame
df_2003_2020 = pd.DataFrame(data_2003_2020)

# رسم بياني للسياح
plt.figure(figsize=(10, 6))
plt.plot(df_2003_2020["Yıl"], df_2003_2020["Ortalama Harcama ($)"], marker='o', linestyle='-', color='purple')
plt.title("Türkiye'ye Gelen Turistlerin Ortalama Harcaması (2003-2022)")
plt.xlabel("Yıl")
plt.ylabel("Ortalama Harcama ($)")
plt.grid(True)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
import matplotlib.pyplot as plt
import pandas as pd

# Data provided in the form of a dictionary
data = {
    "Yıl": [ 2008, 2008, 2008, 2008, 2009, 2009, 2009, 2009,2010, 2010, 2010, 2010, 2011, 2011, 2011, 2011, 2012, 2012, 2012, 2012,
            2013, 2013, 2013, 2013, 2014, 2014, 2014, 2014, 2015, 2015, 2015, 2015,
            2016, 2016, 2016, 2016, 2017, 2017, 2017, 2017, 2018, 2018, 2018, 2018,
            2019, 2019, 2019, 2019, 2020, 2020, 2020, 2020, 2021, 2021, 2021, 2021,
            2022, 2022, 2022, 2022],
    "Çeyrek": [1,2,3,4,1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4,
               1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4,
               1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4],
    "Toplam Sayı": [2615, 5334, 6317, 5736, 4301, 6490, 7229, 6827, 6051, 6840, 7416, 6885,
                    7563, 9407, 11079, 9907, 10412, 12360, 14286, 12460, 12502, 14402, 14169, 12025,
                    15256, 17578, 16019, 17768, 15847, 14701, 17813, 16986, 15866, 18688, 16138, 17206,
                    18618, 19942, 22472, 21977, 23164, 24958, 28735, 28231, 32367, 34188, 37813, 40352,
                    46534, 50688, 57194, 53357, 59860, 60962, 67639, 73001, 75458, 79173, 86352, 93788],
    "Turizm ve Kültürel Etkinlikler": [2347, 4492, 5193, 4721, 3724, 5315, 5826, 5562, 4967, 5564, 6033, 5521,
                                      5764, 7287, 8741, 7414, 8011, 9540, 11251, 9642, 9757, 11127, 10987, 9197,
                                      11988, 13844, 12465, 13747, 12398, 11335, 13800, 12954, 11986, 14263, 12193, 13031,
                                      14303, 15480, 17807, 17348, 18317, 20135, 23565, 22717, 26905, 28444, 31807, 34078,
                                      39884, 44071, 50883, 47521, 53686, 54791, 61169, 66697, 68847, 72773, 78349, 85315],
    "Aile ve Arkadaş Ziyareti": [267, 504, 566, 552, 574, 834, 1027, 1035, 1018, 1166, 1262, 1161,
                                1366, 1589, 1981, 1602, 1715, 1773, 1970, 1790, 1761, 2147, 2063, 1775,
                                2118, 2575, 2527, 2537, 2637, 2527, 2880, 2783, 2489, 2887, 2524, 2745,
                                2852, 3107, 3521, 3277, 3252, 3571, 4230, 3940, 4759, 4843, 4974, 5291,
                                5624, 6226, 6622, 6023, 6546, 6839, 7380, 7985, 8199, 8477, 8734, 9157],
    "Ticaret ve Ulaşım": [174, 338, 392, 324, 320, 493, 546, 527, 446, 484, 540, 507,
                          584, 716, 884, 703, 796, 980, 1101, 960, 981, 1212, 1137, 1013,
                          1243, 1495, 1404, 1378, 1515, 1427, 1701, 1602, 1517, 1802, 1546, 1694,
                          1793, 1933, 2191, 2029, 2149, 2312, 2707, 2467, 3025, 3112, 3565, 3795,
                          4269, 4549, 5161, 4742, 5279, 5528, 5981, 6532, 6664, 6957, 7307, 7759],
    "Eğitim": [56, 102, 124, 105, 116, 136, 144, 131, 134, 145, 168, 163,
               185, 232, 278, 239, 249, 285, 311, 279, 307, 329, 303, 272,
               328, 372, 349, 340, 372, 348, 389, 357, 317, 390, 336, 365,
               400, 424, 486, 459, 472, 508, 595, 572, 699, 709, 796, 856,
               957, 1039, 1189, 1094, 1246, 1302, 1410, 1533, 1602, 1717, 1836, 1998],
    "Çalışma": [72, 139, 161, 128, 145, 199, 210, 208, 157, 187, 204, 184,
                197, 256, 310, 252, 288, 320, 369, 302, 307, 358, 320, 285,
                341, 416, 384, 369, 398, 384, 436, 407, 364, 440, 373, 404,
                436, 472, 531, 496, 512, 561, 670, 616, 752, 776, 863, 923,
                1044, 1141, 1270, 1169, 1264, 1305, 1465, 1624, 1682, 1803, 1942, 2098]
}
# Convert the dictionary to a DataFrame
df = pd.DataFrame(data)

# Set up the plot grid (2 rows, 3 columns)
fig, axes = plt.subplots(2, 3, figsize=(15, 10))

# Plot each of the data columns
axes[0, 0].plot(df["Yıl"], df["Turizm ve Kültürel Etkinlikler"], label="Turizm ve Kültürel Etkinlikler", color="blue")
axes[0, 0].set_title("Turizm ve Kültürel Etkinlikler")
axes[0, 0].set_xlabel("Yıl")
axes[0, 0].set_ylabel("Değer")
axes[0, 0].legend()

axes[0, 1].plot(df["Yıl"], df["Aile ve Arkadaş Ziyareti"], label="Aile ve Arkadaş Ziyareti", color="green")
axes[0, 1].set_title("Aile ve Arkadaş Ziyareti")
axes[0, 1].set_xlabel("Yıl")
axes[0, 1].set_ylabel("Değer")
axes[0, 1].legend()

axes[0, 2].plot(df["Yıl"], df["Ticaret ve Ulaşım"], label="Ticaret ve Ulaşım", color="red")
axes[0, 2].set_title("Ticaret ve Ulaşım")
axes[0, 2].set_xlabel("Yıl")
axes[0, 2].set_ylabel("Değer")
axes[0, 2].legend()

axes[1, 0].plot(df["Yıl"], df["Eğitim"], label="Eğitim", color="purple")
axes[1, 0].set_title("Eğitim")
axes[1, 0].set_xlabel("Yıl")
axes[1, 0].set_ylabel("Değer")
axes[1, 0].legend()

axes[1, 1].plot(df["Yıl"], df["Çalışma"], label="Çalışma", color="orange")
axes[1, 1].set_title("Çalışma")
axes[1, 1].set_xlabel("Yıl")
axes[1, 1].set_ylabel("Değer")
axes[1, 1].legend()

# Hide the last subplot (bottom-right) since we only have 5 datasets
axes[1, 2].axis('off')

# Adjust layout for better spacing
plt.tight_layout()
plt.show()


# البيانات
years = [
    1969, 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988,
    1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008,
    2009, 2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022
]

export_values = [
    537.0, 588.0, 677.0, 835.0, 1317.1, 1532.2, 1401.1, 1960.0, 1753.0, 2288.0, 2261.2, 2910.1, 4702.9, 5746.0, 5727.8, 7133.6,
    7958.0, 7456.7, 10190.0, 11662.0, 11624.7, 12959.3, 13593.5, 14714.6, 15345.1, 18105.9, 21637.0, 23225.5, 26261.1, 26974.0,
    26587.2, 27774.9, 31334.2, 36059.1, 47252.8, 63167.0, 73476.4, 85534.7, 107271.8, 132027.2, 102142.6, 113883.2, 134906.9,
    152478.5, 161480.9, 166504.8, 150982.1, 149246.9, 164494.6, 177168.7, 180832.7, 169637.7, 225214.4, 254191.5
]

tourism_revenue = [
    36.6, 51.6, 62.9, 103.7, 171.5, 193.7, 200.9, 180.5, 204.9, 230.4, 280.7, 326.7, 381.3, 370.3, 411.1, 840.0, 1482.0, 1215.0,
    1721.1, 2355.3, 2556.5, 3225.0, 2654.0, 3639.0, 3959.0, 4321.0, 4957.0, 5962.1, 8088.5, 7808.9, 5203.0, 7636.0, 10450.7,
    12420.5, 13854.9, 17076.6, 20322.1, 18594.0, 20942.5, 25415.1, 25064.5, 24931.0, 28115.7, 29351.4, 33073.5, 35137.9, 32492.2,
    22839.4, 27044.5, 30545.9, 38930.4, 14817.2, 30173.5, 46284.9
]

# حساب النسب
tourism_export_ratio = [(tourism / export) * 100 for tourism, export in zip(tourism_revenue, export_values)]
tourism_import_ratio = [((tourism / import_) * 100) if import_ != 0 else 0 for tourism, import_ in zip(tourism_revenue, export_values)]

# رسم البيانات
fig, ax1 = plt.subplots(figsize=(10, 6))

ax1.set_title("Tourism Revenues to Exports and Tourism Expenditures to Imports Ratio (1969 - 2022)", fontsize=14)

# رسم النسبة الأولى (إيرادات السياحة إلى الصادرات)
ax1.plot(years, tourism_export_ratio, color='blue', label="Tourism Revenue to Exports Ratio (%)")
ax1.set_xlabel("Years")
ax1.set_ylabel("Tourism Revenue to Exports Ratio (%)", color='blue')
ax1.tick_params(axis='y', labelcolor='blue')

# إنشاء محور ثاني
ax2 = ax1.twinx()
ax2.plot(years, tourism_import_ratio, color='green', label="Tourism Expenditures to Imports Ratio (%)")
ax2.set_ylabel("Tourism Expenditures to Imports Ratio (%)", color='green')
ax2.tick_params(axis='y', labelcolor='green')

# إضافة الأساطير
fig.legend(loc="upper left", bbox_to_anchor=(0.1, 0.9))

plt.tight_layout()
plt.show()