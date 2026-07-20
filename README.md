# Go Öğrenme Rehberi 🐹

Sıfırdan ileri seviyeye, Türkçe ve kapsamlı bir Go (Golang) öğrenme rehberi. Resmi [go.dev](https://go.dev/doc/) dökümantasyonundan derlenmiştir.

## İçerik

- 🟢 **Başlangıç:** değişkenler, tipler, koşullar, döngüler, fonksiyonlar, slice, map, struct, tip sistemi, rune/byte, iota
- 🟡 **Orta:** pointer, interface, error handling, goroutine, channel, mutex, embedding, JSON, test, new/make
- 🔴 **İleri:** context, generics, reflection, concurrency desenleri, sync paketi, HTTP, veritabanı
- 📦 **Standart kütüphaneler:** kategorize edilmiş tam referans + örnekler
- 🔧 **Fonksiyon ve döngülerin** farklı kullanımları (lambda karşılaştırması dahil)
- 🏗️ **Proje yapısı**, ⚠️ sık hatalar, 💡 deyimler, 🧰 popüler kütüphaneler

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `index.html` | Yayınlanmaya hazır web sitesi (tek dosya, her şey içinde) |
| `go-ogrenme-yol-haritasi.md` | Kaynak markdown (GitHub bunu da güzel gösterir) |
| `build_site.py` | Markdown'ı `index.html`'e dönüştüren script |

## GitHub Pages'te Yayınlama

1. Bu dosyaları bir GitHub deposuna (repository) yükle.
2. Depo ayarlarına git: **Settings → Pages**
3. **Source** kısmında **Deploy from a branch** seç.
4. Branch olarak `main` (veya `master`) ve klasör olarak `/ (root)` seç, **Save**'e bas.
5. Birkaç dakika sonra siten `https://<kullanıcı-adın>.github.io/<depo-adı>/` adresinde yayında olur.

> `index.html` ana sayfa olarak otomatik açılır — ekstra ayar gerekmez.

## Rehberi Güncelleme

İçeriği değiştirmek istersen `go-ogrenme-yol-haritasi.md` dosyasını düzenle, sonra siteyi yeniden oluştur:

```bash
python3 build_site.py
```

Bu, güncel `index.html`'i üretir.

## Özellikler

- 🌗 Açık/koyu tema (tercih hatırlanır)
- 📑 Otomatik içindekiler menüsü + okuma takibi
- 🎨 Go renk kimliği (gopher mavisi) ve kod renklendirme
- 📋 Kod bloklarında tek tıkla kopyalama
- 📱 Mobil uyumlu

---

Go ve Gopher logosu Google'a aittir. Bu rehber eğitim amaçlıdır.
