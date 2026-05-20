import PyPDF2

# Dosyayı açma
dosya_yolu = "rapor.pdf"
with open(dosya_yolu, "rb") as dosya:
    pdf_reader = PyPDF2.PdfReader(dosya)

    # İlk sayfayı okuma
    sayfa = pdf_reader.pages[0]
    print(sayfa.extract_text())  # Sayfa metnini yazdırma
