# DNS Protokolü ve Alan Adı Çözümleme Sürecinin Analizi

## 1. Proje Hakkında

Bu proje, DNS önbelleklemenin alan adı çözümleme süresi üzerindeki etkisini incelemektedir.

Araştırma sorusu:

**DNS önbellekleme, alan adı çözümleme gecikmesini ne ölçüde azaltır?**

Deneylerde Python DNS önbelleği, Windows DNS çözümleme süreci ve Wireshark kullanılmıştır.

## 2. Kullanılan Teknolojiler

- Python 3.15.2
- dnspython 2.9.2
- Windows 10
- Wireshark
- PyCharm
- LibreOffice Writer

## 3. Proje Dosyaları

### Python kodları
- `dns_experiment.py`: Python DNS önbellekleme deneyini gerçekleştirir.
- `windows_dns_cache_experiment.py`: Windows DNS çözümleme sürelerini ölçer.
- `dns_analysis.py`: Deney sonuçlarını analiz eder ve grafikler oluşturur.

### Veri dosyaları
- `dns_results.csv`: Python deney sonuçları.
- `windows_dns_results.csv`: Windows deney sonuçları.
- `dns_summary.csv`: Özet analiz sonuçları.

### Grafikler
- `python_dns_cache_graph.png`
- `windows_dns_lookup_graph.png`

### Ağ trafiği
- `DNS_Final_Experiment.pcapng`: Wireshark ile kaydedilen DNS trafik dosyası.

## 4. Kurulum

Python ortamında gerekli kütüphaneyi yüklemek için:

```bash
pip install dnspython
```

## 5. Deneyleri Çalıştırma

Proje klasöründe terminal açın.

Python DNS deneyini çalıştırın:

```bash
python dns_experiment.py
```

Windows DNS deneyini çalıştırın:

```bash
python windows_dns_cache_experiment.py
```

Sonuçları analiz etmek ve grafikleri oluşturmak için:

```bash
python dns_analysis.py
```

## 6. Wireshark Deneyi

DNS trafik kaydı Wireshark kullanılarak gerçekleştirilmiştir.

Uygulanan temel işlemler:

1. Aktif Wi-Fi ağ arayüzü seçilmiştir.
2. Paket yakalama başlatılmıştır.
3. Windows DNS önbelleği temizlenmiştir.
4. Üç alan adı için DNS sorguları gerçekleştirilmiştir.
5. Paket yakalama durdurulmuş ve dosya kaydedilmiştir.

Kullanılan komutlar:

```cmd
ipconfig /flushdns
nslookup example.com
nslookup wikipedia.org
nslookup google.com
```

Wireshark DNS filtreleri:

```text
dns
dns.flags.response == 0
dns.flags.response == 1
```

## 7. Deney Sonuçları

Python deneyinde ortalama gecikme:

- İlk sorgu: 3.471 ms
- Tekrarlanan sorgu: 0.057 ms
- Azalma: %98.36

Windows deneyinde ortalama gecikme:

- İlk sorgu: 6.172 ms
- Tekrarlanan sorgu: 0.591 ms
- Azalma: %90.42

Bu sonuçlar, tekrarlanan DNS çözümlemelerinde önbelleklemenin gecikmeyi önemli ölçüde azaltabildiğini göstermektedir.

## 8. Önemli Metodolojik Not

Python deneyinde her test için yeni bir DNS resolver ve boş önbellek oluşturulmuştur.

Windows deneyinde `ipconfig /flushdns` komutu Windows yerel DNS istemci önbelleğini temizlemek için kullanılmıştır. Ancak yönlendirici veya üst DNS sunucularındaki önbelleklerin temizlendiği varsayılmamıştır.

Wireshark trafik kaydı, süre ölçümü yapılan Python testlerinden ayrı gerçekleştirilmiştir. Bu nedenle paket kaydı, Python deneyindeki her önbellek isabetini doğrudan kanıtlamaz.

## 9. Sonuç

Deneyler, DNS önbelleklemenin alan adı çözümleme süresini azaltabildiğini göstermiştir. Elde edilen sonuçlar, kullanılan bilgisayar, ağ bağlantısı ve DNS çözümleme koşullarıyla sınırlıdır.

---

**Proje:** DNS Protokolü ve Alan Adı Çözümleme Sürecinin Analizi  
**Hazırlayan:** MARCEL UWAMUNGU
**Bölüm:** Bilgisayar Mühendisliği Veri haberleşmesi ve bilgisayar ağları 
**Üniversite:** İstanbul Esenyurt Üniversitesi