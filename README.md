# Leave Request System

Bu projemde, Flask kullanarak  izin talep sistemi geliştirdim.  
Projemde personel izin talebi kolayca oluşturabilir ve yönetici bu talepleri  onaylayabilir veya reddedebilir.


## Projenin Amacı

Bu projemde amaç REST API mantığını öğrenmek ve frontend ile backend bağlantısını kurarak temel bir sistem geliştirmektir.  
Aynı zamanda gerçek hayattada olabilecek bir iş süreciyle ilgili talep/izin gibi bir süreci modellemeye çalıştım.


## Kullanılan Teknolojiler

- Python
- Flask
- Flask-CORS
- HTML
- JavaScript (fetch API)


## Özellikler

### Personel
 - İzin talep formunu doldurabilir ve talebini backend API ye gönderebilir.

### Yönetici Paneli
- Personellerin izin taleplerini listeleyip görüntülüyebilir.Aynı zamanda personelin talebini onaylayabilir/reddedebilir.


## API Endpointleri

- GET : Tüm izinleri getirir  
- POST : Yeni izin talebi oluşturur  
- PUT : Talep durumunu günceller  

## Hata Yönetimi

Formda eksik alan bırakıldığında yada form boş gönderilidiğinde HTML validasyonu devreye girerek kullanıcıyı lütfen burayı doldurunuz adlı uyarı verir .

## Proje Nasıl Çalıştırılır?

1. Projeyi indir:
```bash
https://github.com/azizeyuksek/leave-request-system.git


