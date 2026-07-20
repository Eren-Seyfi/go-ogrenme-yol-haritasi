# Go Öğrenme Yol Haritası

> Sıfırdan ileri seviyeye, adım adım Go programlama dili.
> Her konuyu sırayla takip et. Bir önceki konuyu anlamadan diğerine geçme.

---

## İçindekiler

- [Go Nedir, Neden Öğrenmeli](#go-nedir)
- [Kurulum](#kurulum)
- [🟢 BAŞLANGIÇ SEVİYESİ](#başlangıç-seviyesi)
- [🟡 ORTA SEVİYE](#orta-seviye)
- [🔴 İLERİ SEVİYE](#i̇leri-seviye)
- [📦 GO STANDART KÜTÜPHANELERİ](#standart-kutuphaneler)
- [🔧 FONKSİYON VE DÖNGÜLERİN FARKLI KULLANIMLARI](#farkli-kullanimlar)
- [🏗️ PROJE YAPISI VE EN İYİ PRATİKLER](#proje-yapisi)
- [⚠️ SIK YAPILAN HATALAR](#sik-hatalar)
- [💡 GO DEYİMLERİ VE İPUÇLARI](#deyimler)
- [🧰 POPÜLER ÜÇÜNCÜ PARTİ KÜTÜPHANELER](#kutuphaneler)
- [Pratik Yapma Önerileri](#pratik)

---

<a name="go-nedir"></a>
## Go Nedir, Neden Öğrenmeli?

Go (veya Golang), Google tarafından 2009'da geliştirilen bir programlama dilidir.

> 📌 **Güncel sürüm:** Go 1.26 (Şubat 2026'da yayınlandı). Go her altı ayda bir yeni ana sürüm çıkarır. Bir sürüm, kendinden iki sürüm sonrasına kadar desteklenir. Yeni özellikler için her zaman [resmi sürüm notlarını](https://go.dev/doc/devel/release) takip et.

**Güçlü yanları:**
- Çok hızlı (C'ye yakın hız)
- Öğrenmesi kolay, az sözdizimi var
- Eşzamanlılık (concurrency) için harika — aynı anda binlerce işi yönetebilir
- Tek dosyaya derlenir, kolay dağıtılır
- Backend, mikroservis, CLI araçları, DevOps için çok kullanılır

**Nerelerde kullanılır:**
- Web sunucuları ve API'ler
- Docker, Kubernetes gibi büyük araçlar Go ile yazıldı
- Yüksek trafikli sistemler

---

<a name="kurulum"></a>
## Kurulum

1. https://go.dev/dl adresinden işletim sistemine uygun sürümü indir
2. Kurulumu doğrula:

```bash
go version
```

3. İlk projeni oluştur:

```bash
mkdir merhaba && cd merhaba
go mod init merhaba
```

4. `main.go` dosyası oluştur:

```go
package main

import "fmt"

func main() {
    fmt.Println("Merhaba Dünya")
}
```

5. Çalıştır:

```bash
go run main.go
```

**Önemli komutlar:**
| Komut | Ne yapar |
|-------|----------|
| `go run main.go` | Kodu derleyip çalıştırır |
| `go build` | Çalıştırılabilir dosya oluşturur |
| `go mod init <isim>` | Yeni proje başlatır |
| `go mod tidy` | Bağımlılıkları düzenler |
| `go test` | Testleri çalıştırır |
| `go fmt` | Kodu otomatik biçimlendirir |

---

<a name="başlangıç-seviyesi"></a>
# 🟢 BAŞLANGIÇ SEVİYESİ

Bu seviyeyi bitirdiğinde temel programlar yazabileceksin.

## 1. Değişkenler ve Tipler

```go
package main

import "fmt"

func main() {
    // Uzun yol
    var isim string = "Ahmet"
    var yas int = 25
    var boy float64 = 1.80
    var ogrenciMi bool = true

    // Kısa yol (tipi Go kendisi anlar) — en çok bunu kullanırsın
    sehir := "Ankara"
    sicaklik := 23.5

    fmt.Println(isim, yas, boy, ogrenciMi, sehir, sicaklik)
}
```

**Temel tipler:**
- `int` — tam sayı (5, -3, 100)
- `float64` — ondalıklı sayı (3.14, 1.80)
- `string` — metin ("merhaba")
- `bool` — doğru/yanlış (true, false)

> ⚠️ `:=` sadece fonksiyon İÇİNDE kullanılır. Fonksiyon dışında `var` kullanmalısın.

## 2. Sabitler (Constants)

Değişmeyecek değerler için `const` kullanılır:

```go
const Pi = 3.14159
const SirketAdi = "FlowBot"
```

## 3. Operatörler

```go
a := 10
b := 3

fmt.Println(a + b)  // 13  toplama
fmt.Println(a - b)  // 7   çıkarma
fmt.Println(a * b)  // 30  çarpma
fmt.Println(a / b)  // 3   bölme (tam sayı!)
fmt.Println(a % b)  // 1   kalan (mod)

// Karşılaştırma
fmt.Println(a > b)   // true
fmt.Println(a == b)  // false
fmt.Println(a != b)  // true
```

## 4. Koşullar (if / else)

```go
yas := 18

if yas >= 18 {
    fmt.Println("Reşit")
} else if yas >= 13 {
    fmt.Println("Genç")
} else {
    fmt.Println("Çocuk")
}

// Go'ya özel: if içinde değişken tanımlama
if puan := 85; puan >= 50 {
    fmt.Println("Geçti, puan:", puan)
}
```

## 5. Döngüler (for)

Go'da SADECE `for` döngüsü var. `while` yok.

```go
// Klasik for
for i := 0; i < 5; i++ {
    fmt.Println(i)  // 0 1 2 3 4
}

// while gibi kullanım
sayac := 0
for sayac < 3 {
    fmt.Println(sayac)
    sayac++
}

// Sonsuz döngü
for {
    fmt.Println("sonsuza kadar")
    break  // çıkmak için break
}
```

## 6. Fonksiyonlar

```go
package main

import "fmt"

// Basit fonksiyon
func selamla(isim string) {
    fmt.Println("Merhaba", isim)
}

// Değer dönen fonksiyon
func topla(a int, b int) int {
    return a + b
}

// Birden fazla değer dönen fonksiyon (Go'ya özel!)
func bol(a int, b int) (int, int) {
    return a / b, a % b
}

func main() {
    selamla("Ayşe")

    sonuc := topla(5, 3)
    fmt.Println(sonuc)  // 8

    bolum, kalan := bol(17, 5)
    fmt.Println(bolum, kalan)  // 3 2
}
```

## 7. Slice (Dinamik Liste)

```go
// Boş slice
var sayilar []int

// Değerlerle başlat
meyveler := []string{"elma", "armut", "muz"}

// Eleman ekle
meyveler = append(meyveler, "kiraz")

// Elemana eriş
fmt.Println(meyveler[0])  // elma

// Uzunluk
fmt.Println(len(meyveler))  // 4

// Dilim al (1. ve 2. eleman)
fmt.Println(meyveler[1:3])  // [armut muz]
```

## 8. Map (Anahtar-Değer)

Sözlük gibi düşün — her anahtarın bir değeri var.

```go
fiyatlar := map[string]int{
    "elma":  10,
    "armut": 15,
    "muz":   20,
}

// Değere eriş
fmt.Println(fiyatlar["elma"])  // 10

// Yeni ekle / değiştir
fiyatlar["kiraz"] = 50

// Sil
delete(fiyatlar, "muz")

// Var mı kontrol et
fiyat, varMi := fiyatlar["elma"]
if varMi {
    fmt.Println("Elma fiyatı:", fiyat)
}
```

## 9. Döngü ile Gezinme (range)

```go
meyveler := []string{"elma", "armut", "muz"}

// indeks ve değer
for indeks, meyve := range meyveler {
    fmt.Println(indeks, meyve)
}

// sadece değer (indeksi _ ile yoksay)
for _, meyve := range meyveler {
    fmt.Println(meyve)
}

// Map üzerinde gezinme
fiyatlar := map[string]int{"elma": 10, "armut": 15}
for anahtar, deger := range fiyatlar {
    fmt.Println(anahtar, "->", deger)
}
```

## 10. Struct (Kendi Tipini Oluştur)

Birden fazla değeri bir arada tutmak için.

```go
package main

import "fmt"

// Kendi tipimizi tanımlıyoruz
type Kullanici struct {
    Ad   string
    Yas  int
    Email string
}

func main() {
    // Oluştur
    k := Kullanici{
        Ad:    "Ahmet",
        Yas:   25,
        Email: "ahmet@mail.com",
    }

    // Eriş
    fmt.Println(k.Ad)   // Ahmet
    fmt.Println(k.Yas)  // 25

    // Değiştir
    k.Yas = 26
}
```

## 11. Tip Sistemi Detaylı

Go'da sandığından çok daha fazla tip var. Çoğu zaman `int`, `string`, `float64`, `bool` yeter ama detayları bilmek önemli.

**Tam sayı tipleri:**
```go
var a int8  = 127           // -128 ile 127 arası
var b int16 = 32000         // daha geniş
var c int32 = 2000000000
var d int64 = 9000000000000 // çok geniş
var e int   = 42            // sistemin doğal boyutu (genelde int64)

// İşaretsiz (negatif olamaz, sadece pozitif)
var f uint8  = 255          // 0 ile 255 arası
var g uint   = 100
```

**Ondalık tipler:**
```go
var x float32 = 3.14    // daha az hassas, daha az yer
var y float64 = 3.14159 // daha hassas (varsayılan)
```

**Sıfır Değerleri (Zero Values):** Go'da bir değişkeni tanımlayıp değer vermezsen otomatik bir başlangıç değeri alır:

```go
var sayi int      // 0
var ondalik float64 // 0.0
var metin string  // "" (boş metin)
var dogruMu bool  // false
var p *int        // nil (boş işaretçi)

fmt.Println(sayi, ondalik, metin, dogruMu, p)  // 0 0  false <nil>
```

> 💡 Bu yüzden Go'da "tanımsız değişken" hatası olmaz, her şeyin bir başlangıç değeri vardır.

## 12. Tip Dönüşümü (Type Conversion)

Go farklı tipleri otomatik dönüştürmez, açıkça belirtmen gerekir:

```go
sayi := 10        // int
ondalik := 3.5    // float64

// HATA: farklı tipleri direkt toplayamazsın
// sonuc := sayi + ondalik  // derlenmez!

// Doğrusu: birini dönüştür
sonuc := float64(sayi) + ondalik
fmt.Println(sonuc)  // 13.5

// float -> int (ondalık kısmı atılır)
fmt.Println(int(3.9))  // 3

// int -> string DEĞİL! (strconv gerekir)
// fmt.Println(string(65))  // "A" verir, beklediğin "65" değil!
fmt.Println(strconv.Itoa(65))  // "65" doğrusu bu
```

## 13. rune ve byte (Karakterler)

Metinlerle çalışırken karşına çıkar.

- `byte` = 8 bitlik sayı, ASCII karakter için kullanılır
- `rune` = Unicode karakter (Türkçe ş, ç, ğ veya emoji için gerekli)

```go
metin := "Göl"

// byte olarak gezme (yanlış sonuç verir Türkçe harfte!)
fmt.Println(len(metin))  // 4 (ö 2 byte tutar, 3 değil)

// rune olarak gezme (doğru karakter sayısı)
for _, harf := range metin {
    fmt.Printf("%c ", harf)  // G ö l
}

// Karakter -> sayı
fmt.Println('A')        // 65 (rune değeri)
fmt.Printf("%c\n", 65)  // A

// string'i rune dizisine çevir
harfler := []rune("Göl")
fmt.Println(len(harfler))  // 3 (doğru karakter sayısı)
```

> ⚠️ Türkçe karakter içeren metinlerde `len()` yanıltıcıdır. Karakter saymak için `[]rune` kullan.

## 14. iota (Otomatik Sabit Üretme)

Sıralı sabitler üretmek için kullanılır. Çok pratiktir:

```go
const (
    Pazartesi = iota  // 0
    Sali              // 1
    Carsamba          // 2
    Persembe          // 3
    Cuma              // 4
)

fmt.Println(Pazartesi, Cuma)  // 0 4

// Bayt boyutları gibi şeyler için
const (
    _  = iota             // 0'ı atla
    KB = 1 << (10 * iota) // 1024
    MB                    // 1048576
    GB                    // 1073741824
)
```

## 15. Dizi (Array) ve Slice Farkı

Slice'ı öğrendin ama altında **array** (dizi) var. Farkları:

```go
// ARRAY: sabit boyutlu, boyut tipin parçası
var dizi [3]int = [3]int{1, 2, 3}
// dizi = append(dizi, 4)  // HATA! array büyüyemez

// SLICE: dinamik boyutlu (gerçek hayatta hep bunu kullanırsın)
slice := []int{1, 2, 3}
slice = append(slice, 4)  // çalışır

// make ile slice oluşturma (kapasite belirleme)
s := make([]int, 3, 10)  // uzunluk 3, kapasite 10
fmt.Println(len(s), cap(s))  // 3 10

// copy ile kopyalama
kaynak := []int{1, 2, 3}
hedef := make([]int, 3)
copy(hedef, kaynak)
fmt.Println(hedef)  // [1 2 3]

// 2 boyutlu slice (matris)
matris := [][]int{
    {1, 2, 3},
    {4, 5, 6},
}
fmt.Println(matris[1][2])  // 6
```

> 💡 Pratikte neredeyse her zaman slice kullanırsın. Array'i bilmen yeter, nadiren kullanırsın.

## 16. Çoklu Atama ve Değer Değiştirme

```go
// Aynı anda birden fazla değişken
a, b, c := 1, 2, 3

// Değer değiştirme (swap) — başka dilde geçici değişken gerekir, Go'da tek satır
x, y := 10, 20
x, y = y, x
fmt.Println(x, y)  // 20 10

// Kullanmadığın değeri _ ile yoksay
_, hata := strconv.Atoi("abc")
fmt.Println(hata)  // sadece hatayı al, sayıyı yoksay
```

> 📝 **Başlangıç seviyesi bitti!** Bu konularla artık küçük programlar yazabilirsin: hesap makinesi, basit liste yöneticisi, sayı tahmin oyunu gibi.

---

<a name="orta-seviye"></a>
# 🟡 ORTA SEVİYE

Bu seviyede gerçek uygulamalar yazmaya başlayacaksın.

## 1. Pointer (İşaretçi)

Pointer, bir değişkenin **bellek adresini** tutar. Değeri kopyalamak yerine, orijinaline erişmeni sağlar.

```go
package main

import "fmt"

func main() {
    x := 10

    p := &x        // p, x'in adresini tutar
    fmt.Println(p)  // adres: 0xc000...
    fmt.Println(*p) // 10  (*p = adresteki değer)

    *p = 20         // adresteki değeri değiştir
    fmt.Println(x)  // 20  (x de değişti!)
}
```

**Neden önemli?** Fonksiyona değer gönderirken kopya gönderilir. Orijinali değiştirmek istersen pointer kullanırsın:

```go
func ikiyeKatla(sayi *int) {
    *sayi = *sayi * 2
}

func main() {
    x := 5
    ikiyeKatla(&x)
    fmt.Println(x)  // 10
}
```

## 2. Struct Metodları

Struct'lara fonksiyon (metod) ekleyebilirsin.

```go
package main

import "fmt"

type Dikdortgen struct {
    En  float64
    Boy float64
}

// Dikdortgen'e bağlı metod
func (d Dikdortgen) Alan() float64 {
    return d.En * d.Boy
}

// Pointer alan metod (struct'ı değiştirebilir)
func (d *Dikdortgen) Buyut(kat float64) {
    d.En = d.En * kat
    d.Boy = d.Boy * kat
}

func main() {
    d := Dikdortgen{En: 5, Boy: 3}
    fmt.Println(d.Alan())  // 15

    d.Buyut(2)
    fmt.Println(d.Alan())  // 60
}
```

## 3. Interface (Arayüz)

Interface, "şu metodlara sahip olan her tip" demektir. Polimorfizmin temelidir.

```go
package main

import "fmt"

// Bu interface'i karşılayan her tip "Sekil" sayılır
type Sekil interface {
    Alan() float64
}

type Daire struct {
    Yaricap float64
}

func (d Daire) Alan() float64 {
    return 3.14 * d.Yaricap * d.Yaricap
}

type Kare struct {
    Kenar float64
}

func (k Kare) Alan() float64 {
    return k.Kenar * k.Kenar
}

// Sekil interface'i alan fonksiyon — hem Daire hem Kare çalışır
func alaniYazdir(s Sekil) {
    fmt.Println("Alan:", s.Alan())
}

func main() {
    alaniYazdir(Daire{Yaricap: 5})
    alaniYazdir(Kare{Kenar: 4})
}
```

## 4. Error Handling (Hata Yönetimi)

Go'da `try/catch` YOK. Bunun yerine fonksiyonlar hata döner ve sen kontrol edersin.

```go
package main

import (
    "errors"
    "fmt"
)

func bol(a, b int) (int, error) {
    if b == 0 {
        return 0, errors.New("sıfıra bölme yapılamaz")
    }
    return a / b, nil  // hata yoksa nil dön
}

func main() {
    sonuc, err := bol(10, 0)
    if err != nil {
        fmt.Println("Hata:", err)
        return
    }
    fmt.Println("Sonuç:", sonuc)
}
```

**Kural:** Hata dönen her fonksiyonda `if err != nil` kontrolü yap. Bu Go'da çok sık görülür.

## 5. Paketler ve Modüller

Kodunu birden fazla dosyaya ve pakete bölebilirsin.

```
proje/
├── go.mod
├── main.go
└── hesap/
    └── hesap.go
```

`hesap/hesap.go`:
```go
package hesap

// Büyük harfle başlayan dışarıdan erişilebilir (public)
func Topla(a, b int) int {
    return a + b
}

// küçük harfle başlayan sadece bu pakette kullanılır (private)
func carp(a, b int) int {
    return a * b
}
```

`main.go`:
```go
package main

import (
    "fmt"
    "proje/hesap"
)

func main() {
    fmt.Println(hesap.Topla(3, 5))  // 8
}
```

> 🔑 **Çok önemli kural:** Büyük harfle başlayan her şey (fonksiyon, değişken, struct alanı) DIŞARIDAN erişilebilir. Küçük harfle başlayan gizlidir.

### Paket Sistemi — Sık Karıştırılan Kritik Kurallar

Bu kurallar dokümantasyonda dağınık anlatılır ama pratikte en çok kafa karıştıran noktalar burada toplu:

**1. Paket, dosya değil, KLASÖR seviyesinde tanımlanır.**
Aynı klasördeki tüm `.go` dosyaları — kaç tane olursa olsun — aynı `package` adını taşımak ZORUNDADIR. Derleyici bunları tek bir birim gibi birleştirir, aralarında `import` gerekmez, birbirlerinin fonksiyonlarını doğrudan çağırabilirler.

```
proje/
├── main.go        → package main
└── config.go      → package main   ✅ aynı klasör, aynı paket, import gerekmez
```

Bir klasörde farklı paket adları karışırsa derleme anında durur:
```
found packages main (main.go) and onnx (config.go) in /proje
```
İstisna: sadece test dosyalarında (`_test.go`) paket adının sonuna `_test` eklenmesine izin verilir (örn. `package onnx_test`), bu kasıtlı bir ayrıcalıktır.

**2. `package main` özeldir — asla import edilemez.**
`main` paketi "programın giriş noktası" anlamına gelir. Başka bir paketten `import "proje/altklasor"` ile çağırmak istiyorsan, o altklasördeki dosyaların `package main` DEĞİL, klasör adına uygun bir isim (örn. `package hesap`) taşıması gerekir. `package main` yazarsan, o klasör kendi başına ayrı ve bağlantısız bir programa dönüşür, dışarıdan erişilemez.

**3. `internal/` klasörü Go'ya özel bir kural tetikler.**
Adında `internal` geçen bir klasörün içindeki paketler, SADECE o `internal` klasörünün üstündeki modül içinden import edilebilir. Başka bir proje senin kodunu `go get` ile çekse bile `internal/` içindeki paketlere erişemez — derleyici engeller. Bu, "bu kod dışa açık bir API değil, sadece kendi projemin iç kullanımı" demenin standart yoludur:
```
proje/
├── go.mod              (module proje)
├── main.go
└── internal/
    └── yardimci/
        └── araclar.go   → package yardimci
```
```go
import "proje/internal/yardimci"  // sadece proje/ modülü içinden çalışır
```

**4. Export edilen (büyük harfli) fonksiyon adı, dosya adıyla değil paket adıyla çağrılır.**
`internal/onnx/locate.go` içinde `func FindLibrary()` tanımlarsan, `main.go`'dan `onnx.FindLibrary()` diye çağırırsın — dosya adı (`locate.go`) hiç önemli değil, sadece paket adı (`onnx`) önemli.

**Tüm kuralları tek bir gerçek proje ağacında görelim:**

```
yuz-tespiti/
├── go.mod                    (module yuz-tespiti)
├── main.go                   → package main
├── config.go                 → package main   ✅ main.go ile AYNI klasör → AYNI paket adı,
│                                                  import gerekmeden birbirlerini görürler
└── internal/
    └── onnx/
        ├── locate.go          → package onnx
        └── validate.go        → package onnx  ✅ locate.go ile AYNI klasör → AYNI paket adı
```

Buradaki mantık:
- `main.go` ve `config.go` **aynı klasörde** olduğu için ikisi de `package main` — `config.go` içindeki bir fonksiyonu `main.go`'dan çağırmak için import YAZMAZSIN, direkt kullanırsın.
- `locate.go` ve `validate.go` **aynı klasörde** (`internal/onnx/`) olduğu için ikisi de `package onnx` — birbirlerini de import etmeden görürler.
- Ama `main.go`, `internal/onnx/` klasöründeki bir fonksiyonu kullanmak isterse **farklı klasör** olduğu için mutlaka import etmesi gerekir:
```go
import "yuz-tespiti/internal/onnx"

func main() {
    yol, _ := onnx.FindLibrary()  // paket adıyla çağrılır: onnx.FonksiyonAdi()
}
```

> 🔑 **Kısa formül:** Aynı klasör → aynı paket adı → import YOK. Farklı klasör → farklı paket adı → import ZORUNLU, çağırırken paket adı önek olarak yazılır (`onnx.FindLibrary()`).

### Büyük/Küçük Harf Duyarlılığı — Klasör, Dosya ve Import Yolları

Bu konu Linux'ta çalışırken fark edilmez ama başka bir işletim sistemine geçince (veya CI/sunucuya deploy edince) sessizce patlayan bir tuzak.

**1. Import yolları harf büyüklüğüne birebir duyarlıdır.**
Go, import yolunu bir metin (string) olarak alır ve dosya sistemindeki klasör adıyla **birebir eşleştirmeye** çalışır:
```go
import "yuz-tespiti/internal/Onnx"   // klasör gerçekte "onnx" ise bu YANLIŞ
import "yuz-tespiti/internal/onnx"   // doğrusu bu
```
Klasör adı `onnx` iken import'ta `Onnx` veya `ONNX` yazarsan, Linux ve modern macOS'ta (varsayılan olarak case-sensitive dosya sistemleri) bu **derleme hatası** verir: `package Onnx is not in std`.

**2. Ama Windows ve varsayılan macOS dosya sistemi harf büyüklüğüne duyarlı DEĞİL — bu tehlikeli bir tuzak kurar.**
Windows'ta (NTFS) ve macOS'un varsayılan APFS biçiminde `onnx` ve `Onnx` **aynı klasör** kabul edilir — yani yanlış yazılmış import bile orada çalışabilir! Sorun şu ki:
- Kodun kendi bilgisayarında (Windows/macOS) sorunsuz derlenir
- Aynı kodu Linux sunucuya deploy ettiğinde veya bir Linux tabanlı CI/CD sisteminde (GitHub Actions gibi) derlemeye çalıştığında **aniden patlar** — çünkü Linux'ta `onnx` ≠ `Onnx`

Bu, "benim bilgisayarımda çalışıyordu" hatalarının klasik bir sebebidir.

**3. Paket adı (`package X`) küçük harf yazma geleneği zorunlu değil ama şiddetle tavsiye edilir.**
`package Onnx` şeklinde büyük harfle başlatmak Go dilinde **yasak değildir**, derlenir. Ama Go'nun resmi stil rehberi (`go vet`, `golint`) ve tüm topluluk kesinlikle küçük harfle başlatmayı bekler — büyük harfli paket adları hem tuhaf durur hem de yukarıdaki Windows/Linux tutarsızlığını tetikleme riskini artırır.

> 🔑 **Pratik kural:** Klasör adlarını, dosya adlarını ve `package` isimlerini HER ZAMAN küçük harfle yaz (örn. `onnx`, `yuz_tanima`, `internal`). Import ederken de yazdığın harfleri birebir aynı büyüklükte kullan. Geliştirmeyi Linux/macOS'ta yapıyorsan bu hatayı büyük ihtimalle hiç görmezsin — asıl risk, Windows'ta geliştirip Linux sunucuya deploy ettiğin an ortaya çıkar.

### İşletim Sistemine Göre Farklı Kod Çalıştırma

Bir programı Linux, Windows ve macOS'ta çalıştırıp farklı dosya yolları/uzantılar kullanman gerektiğinde (örneğin bir `.so`/`.dll`/`.dylib` dosyasını bulmak), `runtime.GOOS` ile dallanma yaparsın:

```go
package main

import (
    "fmt"
    "runtime"
)

func main() {
    switch runtime.GOOS {
    case "linux":
        fmt.Println("Linux'tayız")
    case "darwin":
        fmt.Println("macOS'tayız")
    case "windows":
        fmt.Println("Windows'tayız")
    }
}
```

Sistemde bir dosyanın kesin yolunu bilmiyorsan (kurulum konumu dağıtıma göre değişebiliyorsa), `filepath.Glob` ile olası konumları dener, ilk bulduğunu kullanırsın:
```go
matches, err := filepath.Glob("/usr/lib/libornek.so*")
if err == nil && len(matches) > 0 {
    yol := matches[0]
}
```
Buna ek olarak bir ortam değişkeniyle (`os.Getenv("ORNEK_YOL")`) manuel override imkanı bırakmak, production ortamlarında (Docker, farklı sunucu dağıtımları) en sağlam çözümdür — otomatik bulma başarısız olursa kullanıcı yolu elle belirtebilir.

> 💡 **İleri seviye alternatif:** Go'nun derleme zamanında dosya seçmesini istersen (çalışma zamanında `if` yerine), dosya adının sonuna `_linux.go`, `_windows.go`, `_darwin.go` eklemek yeterlidir — Go derleyicisi bu dosyaları otomatik olarak sadece ilgili işletim sisteminde derlemeye dahil eder. Bu, "build constraint" (derleme kısıtı) olarak bilinir ve büyük projelerde `runtime.GOOS switch`'ten daha temiz kabul edilir.

## 6. Goroutine (Eşzamanlılık)

Goroutine, aynı anda çalışan hafif bir iş parçacığıdır. `go` kelimesiyle başlatılır.

```go
package main

import (
    "fmt"
    "time"
)

func selamla(isim string) {
    fmt.Println("Merhaba", isim)
}

func main() {
    go selamla("Ahmet")  // ayrı goroutine'de çalışır
    go selamla("Ayşe")

    time.Sleep(time.Second)  // goroutine'lerin bitmesini bekle
    fmt.Println("Bitti")
}
```

> ⚠️ Sorun: `main` fonksiyonu bitince program kapanır, goroutine'ler yarıda kalabilir. Bunu çözmek için `WaitGroup` kullanılır (aşağıda).

## 7. WaitGroup (Goroutine Bekleme)

```go
package main

import (
    "fmt"
    "sync"
)

func main() {
    var wg sync.WaitGroup

    wg.Add(2)  // 2 goroutine bekleyeceğiz

    go func() {
        defer wg.Done()  // bittiğinde haber ver
        fmt.Println("1. iş bitti")
    }()

    go func() {
        defer wg.Done()
        fmt.Println("2. iş bitti")
    }()

    wg.Wait()  // hepsi bitene kadar bekle
    fmt.Println("Tümü tamamlandı")
}
```

**Mantığı:**
- `wg.Add(2)` → "2 işçi bekleyeceğim"
- `wg.Done()` → "ben bitirdim"
- `wg.Wait()` → "hepsi bitene kadar burada bekle"

## 8. Mutex (Veri Koruması)

Birden fazla goroutine aynı değişkene yazarsa veri bozulur. `Mutex` bunu engeller.

```go
package main

import (
    "fmt"
    "sync"
)

func main() {
    var (
        sayac int
        mu    sync.Mutex
        wg    sync.WaitGroup
    )

    for i := 0; i < 1000; i++ {
        wg.Add(1)
        go func() {
            defer wg.Done()
            mu.Lock()    // kilitle
            sayac++      // sadece bir goroutine erişebilir
            mu.Unlock()  // kilidi aç
        }()
    }

    wg.Wait()
    fmt.Println(sayac)  // 1000 (Mutex olmazsa rastgele bir sayı çıkardı)
}
```

**Mantığı:** Kasaya sadece bir kişi girsin. `Lock()` kapıyı kilitler, `Unlock()` açar.

## 9. Channel (Goroutine'ler Arası İletişim)

Goroutine'ler birbirine veri göndermek için channel kullanır.

```go
package main

import "fmt"

func main() {
    // string taşıyan bir kanal
    kanal := make(chan string)

    go func() {
        kanal <- "merhaba"  // kanala veri gönder
    }()

    mesaj := <-kanal  // kanaldan veri al
    fmt.Println(mesaj)  // merhaba
}
```

Channel ile birden fazla sonuç toplama:

```go
func main() {
    kanal := make(chan int)

    go func() {
        for i := 1; i <= 3; i++ {
            kanal <- i
        }
        close(kanal)  // bitince kapat
    }()

    for sayi := range kanal {
        fmt.Println(sayi)  // 1 2 3
    }
}
```

## 10. JSON ile Çalışma

Web uygulamalarında çok kullanılır.

```go
package main

import (
    "encoding/json"
    "fmt"
)

type Kullanici struct {
    Ad   string `json:"ad"`
    Yas  int    `json:"yas"`
}

func main() {
    // Struct -> JSON
    k := Kullanici{Ad: "Ahmet", Yas: 25}
    jsonVeri, _ := json.Marshal(k)
    fmt.Println(string(jsonVeri))  // {"ad":"Ahmet","yas":25}

    // JSON -> Struct
    veri := `{"ad":"Ayşe","yas":30}`
    var k2 Kullanici
    json.Unmarshal([]byte(veri), &k2)
    fmt.Println(k2.Ad, k2.Yas)  // Ayşe 30
}
```

## 11. Test Yazma

Go'da test yazmak çok kolay. Dosya adı `_test.go` ile biter.

`hesap.go`:
```go
package hesap

func Topla(a, b int) int {
    return a + b
}
```

`hesap_test.go`:
```go
package hesap

import "testing"

func TestTopla(t *testing.T) {
    sonuc := Topla(2, 3)
    if sonuc != 5 {
        t.Errorf("5 bekleniyordu, %d geldi", sonuc)
    }
}
```

Çalıştır:
```bash
go test
```

## 12. Embedding (Kompozisyon — Kalıtım Benzeri)

Go'da klasik kalıtım (inheritance) yoktur. Bunun yerine bir struct'ı başka bir struct'ın içine gömerek (embedding) özelliklerini devralırsın.

```go
package main

import "fmt"

type Hayvan struct {
    Ad string
}

func (h Hayvan) Ses() {
    fmt.Println(h.Ad, "ses çıkardı")
}

// Kopek, Hayvan'ı içine gömüyor
type Kopek struct {
    Hayvan  // gömülü struct (alan adı yok!)
    Cins string
}

func main() {
    k := Kopek{
        Hayvan: Hayvan{Ad: "Karabaş"},
        Cins:   "Kangal",
    }

    // Hayvan'ın metodlarını ve alanlarını direkt kullanabilir
    fmt.Println(k.Ad)   // Karabaş (Hayvan'dan geldi)
    k.Ses()             // Karabaş ses çıkardı
    fmt.Println(k.Cins) // Kangal
}
```

> 💡 "Inheritance yerine composition" Go'nun temel felsefelerinden biridir.

## 13. Interface Derinlemesine

### Boş Interface (interface{} / any)

Her tipi kabul eden interface. Go 1.18'den sonra `any` olarak da yazılır:

```go
func herseyiYazdir(deger any) {  // any = interface{}
    fmt.Println(deger)
}

func main() {
    herseyiYazdir(42)
    herseyiYazdir("metin")
    herseyiYazdir(true)
}
```

### Type Assertion (Tip Doğrulama)

Bir interface'in içindeki gerçek tipi çıkarmak için:

```go
var deger any = "merhaba"

// Güvenli yol (ok ile kontrol)
metin, ok := deger.(string)
if ok {
    fmt.Println("Bu bir metin:", metin)
}

// Yanlış tip denersen
sayi, ok := deger.(int)
fmt.Println(sayi, ok)  // 0 false
```

### Stringer Interface (Özel Yazdırma)

`String()` metodu eklersen, struct'ın nasıl yazdırılacağını kontrol edersin:

```go
type Para struct {
    Miktar int
    Birim  string
}

// Bu metod sayesinde fmt.Println özel çıktı verir
func (p Para) String() string {
    return fmt.Sprintf("%d %s", p.Miktar, p.Birim)
}

func main() {
    p := Para{Miktar: 100, Birim: "TL"}
    fmt.Println(p)  // 100 TL (varsayılan {100 TL} yerine)
}
```

## 14. Özel Hata Tipleri

`error` aslında bir interface'tir. Kendi hata tiplerini oluşturabilirsin:

```go
package main

import "fmt"

// error interface'i sadece şunu ister: Error() string metodu
type ValidationError struct {
    Alan  string
    Mesaj string
}

func (e *ValidationError) Error() string {
    return fmt.Sprintf("%s alanı geçersiz: %s", e.Alan, e.Mesaj)
}

func kullaniciDogrula(yas int) error {
    if yas < 0 {
        return &ValidationError{Alan: "yas", Mesaj: "negatif olamaz"}
    }
    return nil
}

func main() {
    err := kullaniciDogrula(-5)
    if err != nil {
        fmt.Println(err)  // yas alanı geçersiz: negatif olamaz
    }
}
```

## 15. init Fonksiyonu

`init`, programın başında otomatik çalışan özel bir fonksiyondur. Yapılandırma (config) için kullanılır:

```go
package main

import "fmt"

var ayarlar map[string]string

// main'den ÖNCE otomatik çalışır
func init() {
    ayarlar = map[string]string{
        "dil":  "tr",
        "tema": "koyu",
    }
    fmt.Println("Ayarlar yüklendi")
}

func main() {
    fmt.Println("Program başladı")
    fmt.Println(ayarlar["dil"])
}
// Çıktı:
// Ayarlar yüklendi
// Program başladı
// tr
```

## 16. Channel Derinlemesine

### Buffered Channel (Tamponlu Kanal)

Normal channel her gönderimde alıcı bekler. Tamponlu channel ise belirli sayıda veriyi alıcı olmadan tutabilir:

```go
// Tamponsuz: gönderince hemen alıcı lazım
kanal := make(chan int)

// Tamponlu: 3 veri biriktirebilir
tampon := make(chan int, 3)
tampon <- 1
tampon <- 2
tampon <- 3
// tampon <- 4  // bu noktada bloklar, çünkü tampon dolu

fmt.Println(<-tampon)  // 1
fmt.Println(<-tampon)  // 2
```

### Yönlü Channel (Sadece Gönder / Sadece Al)

Fonksiyonlarda kanalın yönünü kısıtlayabilirsin:

```go
// Sadece gönderebilir (chan<-)
func gonder(kanal chan<- int, deger int) {
    kanal <- deger
}

// Sadece alabilir (<-chan)
func al(kanal <-chan int) int {
    return <-kanal
}
```

### Deadlock'tan Kaçınma

```go
// HATA: Bu deadlock yapar — kimse almıyor
// kanal := make(chan int)
// kanal <- 1  // sonsuza kadar bekler, program çöker

// DOĞRU: ayrı goroutine'de gönder
kanal := make(chan int)
go func() {
    kanal <- 1
}()
fmt.Println(<-kanal)  // 1
```

> ⚠️ "fatal error: all goroutines are asleep - deadlock!" hatası alırsan, bir kanala veri gönderdin ama kimse almıyor demektir.

## 17. new ve make Farkı

Go'da bellek ayırmanın iki yolu vardır ve aralarındaki fark önemlidir (resmi Effective Go'dan):

```go
// new(T): T tipinde sıfırlanmış bellek ayırır, ADRES (*T) döner
p := new(int)    // *int, *p == 0
*p = 42
fmt.Println(*p)  // 42

// make(T): SADECE slice, map ve channel için kullanılır
// Bunları başlatır ve KULLANIMA HAZIR değer döner (adres değil)
s := make([]int, 5)        // 5 elemanlı slice
m := make(map[string]int)  // boş map
c := make(chan int)        // channel
```

| | `new` | `make` |
|---|-------|--------|
| Ne için | Her tip | Sadece slice, map, channel |
| Ne döner | Pointer (`*T`) | Değerin kendisi (`T`) |
| Başlatma | Sıfırlar | Kullanıma hazırlar |

> 💡 Pratikte `make`'i slice/map/channel için sık kullanırsın. `new`'i nadiren kullanırsın, çünkü `&T{}` yazımı daha yaygındır.

## 18. Composite Literal (Bileşik Değer Oluşturma)

Struct, slice ve map'leri tek satırda oluşturmanın temiz yolu:

```go
type Nokta struct {
    X, Y int
}

// Struct — alan isimleriyle (önerilen)
n1 := Nokta{X: 1, Y: 2}

// Struct — sıralı (tüm alanlar olmalı)
n2 := Nokta{3, 4}

// Pointer olarak oluşturma (& ile)
n3 := &Nokta{X: 5, Y: 6}  // *Nokta döner

// Boş struct = sıfır değerli
n4 := Nokta{}  // {0, 0}

// Slice
sayilar := []int{1, 2, 3}

// Map
yaslar := map[string]int{"Ahmet": 25, "Ayşe": 30}

// İç içe
type Kisi struct {
    Ad     string
    Adres  Nokta
}
k := Kisi{Ad: "Ali", Adres: Nokta{X: 10, Y: 20}}
```

## 19. "comma ok" Deyimi

Go'da bir işlemin başarılı olup olmadığını ikinci bir değerle anlama kalıbı. Üç yerde karşına çıkar:

```go
// 1. Map'te anahtar var mı?
m := map[string]int{"a": 1}
deger, varMi := m["a"]
fmt.Println(deger, varMi)  // 1 true

// 2. Type assertion başarılı mı?
var i interface{} = "metin"
s, ok := i.(string)
fmt.Println(s, ok)  // metin true

// 3. Channel açık mı?
ch := make(chan int, 1)
ch <- 5
close(ch)
v, acik := <-ch
fmt.Println(v, acik)  // 5 true (kapalıysa false)
```

> 📝 **Orta seviye bitti!** Artık API'ler, CLI araçları, eşzamanlı programlar yazabilirsin. Bu seviye Go'nun en güçlü olduğu yer.

---

<a name="i̇leri-seviye"></a>
# 🔴 İLERİ SEVİYE

Profesyonel, üretime hazır kod yazma seviyesi.

## 1. Context (İşlem Yönetimi)

`context`, işlemleri iptal etme, zaman aşımı koyma ve değer taşıma için kullanılır. Web sunucularında ve veritabanı çağrılarında kritiktir.

```go
package main

import (
    "context"
    "fmt"
    "time"
)

func main() {
    // 2 saniye sonra otomatik iptal olacak context
    ctx, cancel := context.WithTimeout(context.Background(), 2*time.Second)
    defer cancel()

    select {
    case <-time.After(3 * time.Second):
        fmt.Println("İş bitti")
    case <-ctx.Done():
        fmt.Println("İptal edildi:", ctx.Err())  // bu çalışır (2sn < 3sn)
    }
}
```

**Kullanım alanları:**
- HTTP isteğini belirli sürede iptal etme
- Veritabanı sorgusuna zaman aşımı koyma
- Kullanıcı isteği iptal ettiğinde tüm alt işlemleri durdurma

## 2. Generics (Jenerik Tipler)

Go 1.18'den beri var. Aynı kodu farklı tipler için yazmadan kullanmanı sağlar.

```go
package main

import "fmt"

// T herhangi bir tip olabilir
func Ilk[T any](slice []T) T {
    return slice[0]
}

// Sadece sayısal tipler
type Sayisal interface {
    int | float64
}

func Topla[T Sayisal](slice []T) T {
    var toplam T
    for _, v := range slice {
        toplam += v
    }
    return toplam
}

func main() {
    fmt.Println(Ilk([]string{"a", "b"}))  // a
    fmt.Println(Ilk([]int{1, 2, 3}))      // 1

    fmt.Println(Topla([]int{1, 2, 3}))         // 6
    fmt.Println(Topla([]float64{1.5, 2.5}))    // 4
}
```

## 3. İleri Concurrency Desenleri

### Worker Pool (İşçi Havuzu)

Sınırlı sayıda işçiyle çok sayıda işi yönetme:

```go
package main

import (
    "fmt"
    "sync"
)

func isci(id int, isler <-chan int, sonuclar chan<- int, wg *sync.WaitGroup) {
    defer wg.Done()
    for is := range isler {
        sonuclar <- is * 2  // işi yap
    }
}

func main() {
    isler := make(chan int, 100)
    sonuclar := make(chan int, 100)
    var wg sync.WaitGroup

    // 3 işçi başlat
    for i := 1; i <= 3; i++ {
        wg.Add(1)
        go isci(i, isler, sonuclar, &wg)
    }

    // 9 iş gönder
    for j := 1; j <= 9; j++ {
        isler <- j
    }
    close(isler)

    wg.Wait()
    close(sonuclar)

    for sonuc := range sonuclar {
        fmt.Println(sonuc)
    }
}
```

### Select ile Çoklu Kanal Yönetimi

```go
select {
case msg := <-kanal1:
    fmt.Println("kanal1:", msg)
case msg := <-kanal2:
    fmt.Println("kanal2:", msg)
default:
    fmt.Println("hiçbir kanal hazır değil")
}
```

## 4. Defer, Panic ve Recover

```go
package main

import "fmt"

func guvenliCalistir() {
    // recover, panic'i yakalar — try/catch'e en yakın şey
    defer func() {
        if r := recover(); r != nil {
            fmt.Println("Kurtarıldı:", r)
        }
    }()

    panic("bir şeyler ters gitti!")
}

func main() {
    guvenliCalistir()
    fmt.Println("Program devam ediyor")  // bu çalışır
}
```

- `defer` → fonksiyon biterken çalışır (dosya kapatma, kilit açma için ideal)
- `panic` → programı çökertir
- `recover` → panic'i yakalayıp programı kurtarır

## 5. HTTP Sunucusu (Web)

Go'nun standart kütüphanesiyle web sunucusu:

```go
package main

import (
    "encoding/json"
    "net/http"
)

type Yanit struct {
    Mesaj string `json:"mesaj"`
}

func merhabaHandler(w http.ResponseWriter, r *http.Request) {
    yanit := Yanit{Mesaj: "Merhaba API"}
    w.Header().Set("Content-Type", "application/json")
    json.NewEncoder(w).Encode(yanit)
}

func main() {
    http.HandleFunc("/merhaba", merhabaHandler)
    http.ListenAndServe(":8080", nil)
}
```

Tarayıcıda `localhost:8080/merhaba` adresine git.

> 💡 Gerçek projelerde genelde **Gin** veya **Echo** gibi framework'ler kullanılır. Standart kütüphaneyi öğrendikten sonra Gin'e geçebilirsin.

## 6. Veritabanı (PostgreSQL örneği)

```go
package main

import (
    "database/sql"
    "fmt"

    _ "github.com/lib/pq"  // PostgreSQL sürücüsü
)

func main() {
    db, err := sql.Open("postgres", "postgres://kullanici:sifre@localhost/veritabani?sslmode=disable")
    if err != nil {
        panic(err)
    }
    defer db.Close()

    // Sorgu
    var isim string
    err = db.QueryRow("SELECT ad FROM kullanicilar WHERE id = $1", 1).Scan(&isim)
    if err != nil {
        panic(err)
    }
    fmt.Println(isim)
}
```

## 7. Performans ve Profiling

```bash
# Benchmark testi yaz ve çalıştır
go test -bench=.

# CPU profili
go test -cpuprofile=cpu.prof

# Race condition tespiti (çok önemli!)
go run -race main.go
```

Benchmark örneği:
```go
func BenchmarkTopla(b *testing.B) {
    for i := 0; i < b.N; i++ {
        Topla(2, 3)
    }
}
```

## 8. sync Paketi Derinlemesine

`Mutex` ve `WaitGroup` dışında çok faydalı araçlar var.

### sync.RWMutex (Okuma/Yazma Kilidi)

Normal Mutex okumayı da kilitler. RWMutex ise birçok okuyucuya aynı anda izin verir, sadece yazarken kilitler. Çok okunan az yazılan veriler için hızlıdır:

```go
var (
    veri = make(map[string]int)
    mu   sync.RWMutex
)

func oku(anahtar string) int {
    mu.RLock()         // okuma kilidi (birçok goroutine aynı anda okuyabilir)
    defer mu.RUnlock()
    return veri[anahtar]
}

func yaz(anahtar string, deger int) {
    mu.Lock()          // yazma kilidi (tek goroutine)
    defer mu.Unlock()
    veri[anahtar] = deger
}
```

### sync.Once (Sadece Bir Kez Çalıştır)

Bir kodun, kaç kez çağrılırsa çağrılsın yalnızca bir kez çalışmasını garanti eder. Singleton (tekil nesne) için ideal:

```go
var (
    baglanti *sql.DB
    once     sync.Once
)

func getBaglanti() *sql.DB {
    once.Do(func() {
        // Bu blok ne kadar çağrılırsa çağrılsın bir kez çalışır
        fmt.Println("Veritabanı bağlantısı kuruluyor")
        // baglanti = ...
    })
    return baglanti
}
```

### atomic (Kilitsiz Sayaç)

Basit sayı işlemleri için Mutex'ten daha hızlıdır:

```go
import "sync/atomic"

var sayac int64

func artir() {
    atomic.AddInt64(&sayac, 1)  // güvenli artırma, kilit yok
}

func oku() int64 {
    return atomic.LoadInt64(&sayac)
}
```

## 9. İleri Concurrency Desenleri

### Pipeline (Boru Hattı)

Veriyi aşamalardan geçirme — her aşama bir goroutine:

```go
package main

import "fmt"

// 1. Aşama: sayı üret
func uret(sayilar ...int) <-chan int {
    out := make(chan int)
    go func() {
        for _, s := range sayilar {
            out <- s
        }
        close(out)
    }()
    return out
}

// 2. Aşama: karesini al
func kareAl(in <-chan int) <-chan int {
    out := make(chan int)
    go func() {
        for s := range in {
            out <- s * s
        }
        close(out)
    }()
    return out
}

func main() {
    // uret -> kareAl şeklinde zincir
    for sonuc := range kareAl(uret(2, 3, 4)) {
        fmt.Println(sonuc)  // 4 9 16
    }
}
```

### Fan-out / Fan-in

Bir işi birçok goroutine'e dağıt (fan-out), sonuçları tek kanalda topla (fan-in). Önceki "Worker Pool" örneği bunun bir uygulamasıdır.

### Semaphore (Eşzamanlılık Sınırlama)

Aynı anda en fazla N goroutine çalışmasını sağlamak için tamponlu kanal kullanılır:

```go
func main() {
    // Aynı anda en fazla 3 işlem
    semaphore := make(chan struct{}, 3)
    var wg sync.WaitGroup

    for i := 0; i < 10; i++ {
        wg.Add(1)
        go func(id int) {
            defer wg.Done()
            semaphore <- struct{}{}        // yer kapla (dolu ise bekle)
            defer func() { <-semaphore }() // yeri boşalt

            fmt.Println("İşlem", id, "çalışıyor")
        }(i)
    }
    wg.Wait()
}
```

## 10. Reflection (Yansıma)

Çalışma zamanında bir değişkenin tipini ve yapısını inceleme. Güçlü ama yavaştır — JSON kütüphaneleri, ORM'ler bunu kullanır. Günlük kodda nadiren gerekir.

```go
package main

import (
    "fmt"
    "reflect"
)

type Kullanici struct {
    Ad  string
    Yas int
}

func main() {
    k := Kullanici{Ad: "Ahmet", Yas: 25}

    t := reflect.TypeOf(k)   // tip bilgisi
    v := reflect.ValueOf(k)  // değer bilgisi

    fmt.Println("Tip:", t.Name())  // Kullanici

    // Tüm alanları gez
    for i := 0; i < t.NumField(); i++ {
        alan := t.Field(i)
        deger := v.Field(i)
        fmt.Printf("%s = %v\n", alan.Name, deger)
    }
    // Ad = Ahmet
    // Yas = 25
}
```

> ⚠️ Reflection'ı sadece gerçekten gerektiğinde kullan. Yavaştır ve kodu okunmaz yapar.

## 11. Test Yazma Derinlemesine

Temel testi gördün. Profesyonel test teknikleri:

### Tablo Bazlı Testler (Table-Driven Tests)

Go'da en yaygın test deseni — bir tabloda tüm senaryoları test edersin:

```go
func TestTopla(t *testing.T) {
    testler := []struct {
        ad       string
        a, b     int
        beklenen int
    }{
        {"pozitif sayılar", 2, 3, 5},
        {"negatif sayı", -1, 5, 4},
        {"sıfırlar", 0, 0, 0},
    }

    for _, tt := range testler {
        t.Run(tt.ad, func(t *testing.T) {
            sonuc := Topla(tt.a, tt.b)
            if sonuc != tt.beklenen {
                t.Errorf("%d bekleniyordu, %d geldi", tt.beklenen, sonuc)
            }
        })
    }
}
```

### Faydalı Test Komutları

```bash
go test                    # testleri çalıştır
go test -v                 # detaylı çıktı
go test -run TestTopla     # sadece belirli testi çalıştır
go test -cover             # kod kapsama oranı (% kaçı test edildi)
go test -race              # race condition kontrolü
go test -bench=.           # benchmark'ları çalıştır
```

## 12. İleri Konular (Kendin Keşfet)

Bu seviyeyi de bitirdiysen şunları araştır:

- **Functional options pattern** — esnek yapılandırma deseni
- **Dependency injection** — bağımlılık yönetimi
- **Clean architecture / hexagonal** — katmanlı proje mimarisi
- **gRPC ve Protocol Buffers** — yüksek performanslı servis iletişimi
- **sync.Pool** — nesne yeniden kullanımıyla bellek optimizasyonu
- **sync.Cond** — koşul değişkenleri
- **Build tags** — koşullu derleme
- **CGO** — C koduyla entegrasyon
- **pprof** — detaylı performans analizi
- **Fuzzing** — otomatik test girdisi üretme (`go test -fuzz`)

---

<a name="standart-kutuphaneler"></a>
# 📦 GO STANDART KÜTÜPHANELERİ

Go, kurulumla birlikte gelen zengin bir standart kütüphaneye sahiptir. Hiçbir şey indirmeden çoğu işi yapabilirsin. Aşağıda en çok kullanılanlar ve ne işe yaradıkları var.

## Hızlı Bakış Tablosu

| Kütüphane | Ne işe yarar |
|-----------|--------------|
| `fmt` | Ekrana yazdırma, metin biçimlendirme |
| `strings` | Metin işlemleri (arama, değiştirme, bölme) |
| `strconv` | Tip dönüşümü (string ↔ sayı) |
| `math` | Matematiksel işlemler |
| `math/rand` | Rastgele sayı üretme |
| `time` | Tarih, saat, süre işlemleri |
| `os` | Dosya, ortam değişkeni, komut satırı |
| `bufio` | Verimli okuma/yazma (satır satır okuma) |
| `io` | Veri akışı (stream) işlemleri |
| `sort` | Sıralama |
| `errors` | Hata oluşturma ve yönetme |
| `encoding/json` | JSON dönüştürme |
| `net/http` | Web sunucusu ve HTTP istekleri |
| `regexp` | Düzenli ifadeler (regex) |
| `sync` | Eşzamanlılık araçları (Mutex, WaitGroup) |
| `context` | İşlem iptali ve zaman aşımı |
| `slices` | Slice yardımcıları (Go 1.21+) |
| `maps` | Map yardımcıları (Go 1.21+) |

### Tüm Standart Kütüphane (Kategorize)

Go'nun standart kütüphanesi çok geniştir. İşte resmi `pkg.go.dev/std` listesinden kategorilere ayrılmış tam görünüm — çoğu işi harici kütüphane olmadan yapabilirsin:

**Metin ve Veri İşleme**
| Paket | Açıklama |
|-------|----------|
| `strings` | Metin işlemleri |
| `strconv` | String ↔ sayı dönüşümü |
| `bytes` | Byte dilimleri (slice) işlemleri |
| `unicode` | Unicode karakter işlemleri |
| `unicode/utf8` | UTF-8 kodlama/çözme |
| `regexp` | Düzenli ifadeler |
| `text/template` | Metin şablonları |
| `html/template` | HTML şablonları (XSS güvenli) |

**Veri Formatları (Encoding)**
| Paket | Açıklama |
|-------|----------|
| `encoding/json` | JSON |
| `encoding/xml` | XML |
| `encoding/csv` | CSV |
| `encoding/base64` | Base64 |
| `encoding/hex` | Hexadecimal |

**Giriş/Çıkış (I/O) ve Dosya**
| Paket | Açıklama |
|-------|----------|
| `io` | Temel I/O arayüzleri (Reader, Writer) |
| `bufio` | Tamponlu (verimli) I/O |
| `os` | İşletim sistemi, dosya, ortam |
| `path/filepath` | Dosya yolu işlemleri |
| `embed` | Dosyaları binary'ye gömme |

**Ağ ve Web**
| Paket | Açıklama |
|-------|----------|
| `net/http` | HTTP sunucu ve istemci |
| `net` | TCP/UDP ağ işlemleri |
| `net/url` | URL ayrıştırma |
| `net/rpc` | Uzak prosedür çağrısı |

**Eşzamanlılık ve Zaman**
| Paket | Açıklama |
|-------|----------|
| `sync` | Mutex, WaitGroup, Once |
| `sync/atomic` | Kilitsiz atomik işlemler |
| `context` | İptal ve zaman aşımı |
| `time` | Tarih, saat, süre |

**Matematik ve Sıralama**
| Paket | Açıklama |
|-------|----------|
| `math` | Matematiksel fonksiyonlar |
| `math/rand` | Rastgele sayılar |
| `math/big` | Büyük sayılar (sınırsız basamak) |
| `sort` | Sıralama |
| `cmp` | Değer karşılaştırma (Go 1.21+) |

**Güvenlik (Crypto)**
| Paket | Açıklama |
|-------|----------|
| `crypto/sha256` | SHA-256 özet |
| `crypto/md5` | MD5 özet |
| `crypto/aes` | AES şifreleme |
| `crypto/rand` | Güvenli rastgele sayı |
| `crypto/tls` | TLS/SSL |

**Geliştirme ve Test**
| Paket | Açıklama |
|-------|----------|
| `testing` | Test ve benchmark |
| `fmt` | Biçimlendirme ve yazdırma |
| `log` | Loglama |
| `errors` | Hata yönetimi |
| `reflect` | Çalışma zamanı yansıması |
| `flag` | Komut satırı bayrakları |

> 💡 Herhangi bir paketin tam dökümantasyonu için: `https://pkg.go.dev/<paket-adı>` adresine git. Örneğin `https://pkg.go.dev/strings`. Ayrıca terminalde `go doc strings` yazarak da bakabilirsin.

---

## 1. `fmt` — Yazdırma ve Biçimlendirme

```go
import "fmt"

func main() {
    isim := "Ahmet"
    yas := 25

    // Temel yazdırma
    fmt.Println("Merhaba", isim)        // Merhaba Ahmet
    fmt.Print("yan yana ")              // satır atlamaz
    fmt.Print("yazar\n")

    // Biçimlendirilmiş yazdırma (Printf)
    fmt.Printf("%s %d yaşında\n", isim, yas)  // Ahmet 25 yaşında

    // Metni değişkene yazdırma (Sprintf)
    mesaj := fmt.Sprintf("%s-%d", isim, yas)
    fmt.Println(mesaj)  // Ahmet-25
}
```

**En sık kullanılan biçim kodları:**
| Kod | Anlamı | Örnek |
|-----|--------|-------|
| `%s` | string | "metin" |
| `%d` | tam sayı | 42 |
| `%f` | ondalık | 3.14 |
| `%.2f` | 2 basamak ondalık | 3.14 |
| `%t` | bool | true |
| `%v` | herhangi bir değer | otomatik |
| `%+v` | struct (alan isimleriyle) | {Ad:Ahmet} |
| `%T` | değişkenin tipi | int |

---

## 2. `strings` — Metin İşlemleri

```go
import (
    "fmt"
    "strings"
)

func main() {
    metin := "Merhaba Dünya"

    fmt.Println(strings.ToUpper(metin))           // MERHABA DÜNYA
    fmt.Println(strings.ToLower(metin))           // merhaba dünya
    fmt.Println(strings.Contains(metin, "Dünya")) // true
    fmt.Println(strings.Replace(metin, "a", "A", -1)) // MerhAbA DünyA
    fmt.Println(strings.Split("a,b,c", ","))      // [a b c]
    fmt.Println(strings.Join([]string{"a", "b"}, "-")) // a-b
    fmt.Println(strings.TrimSpace("  boşluk  "))  // boşluk
    fmt.Println(strings.HasPrefix(metin, "Mer"))  // true
    fmt.Println(strings.HasSuffix(metin, "ya"))   // true
    fmt.Println(strings.Index(metin, "D"))        // 8 (konumu)
    fmt.Println(strings.Count(metin, "a"))        // 3
    fmt.Println(strings.Repeat("ab", 3))          // ababab
}
```

---

## 3. `strconv` — Tip Dönüşümü

String ile sayı arasında dönüşüm yapar. Çok sık kullanılır.

```go
import (
    "fmt"
    "strconv"
)

func main() {
    // String -> int
    sayi, err := strconv.Atoi("42")
    if err != nil {
        fmt.Println("Geçersiz sayı")
    }
    fmt.Println(sayi + 8)  // 50

    // int -> String
    metin := strconv.Itoa(100)
    fmt.Println(metin + "!")  // 100!

    // String -> float
    ondalik, _ := strconv.ParseFloat("3.14", 64)
    fmt.Println(ondalik)  // 3.14

    // String -> bool
    deger, _ := strconv.ParseBool("true")
    fmt.Println(deger)  // true
}
```

---

## 4. `math` ve `math/rand` — Matematik ve Rastgelelik

```go
import (
    "fmt"
    "math"
    "math/rand"
)

func main() {
    fmt.Println(math.Sqrt(16))      // 4    karekök
    fmt.Println(math.Pow(2, 10))    // 1024 üs alma
    fmt.Println(math.Abs(-5))       // 5    mutlak değer
    fmt.Println(math.Max(3, 7))     // 7    büyük olan
    fmt.Println(math.Min(3, 7))     // 3    küçük olan
    fmt.Println(math.Round(3.6))    // 4    yuvarlama
    fmt.Println(math.Floor(3.9))    // 3    aşağı yuvarla
    fmt.Println(math.Ceil(3.1))     // 4    yukarı yuvarla
    fmt.Println(math.Pi)            // 3.14159...

    // Rastgele sayı
    fmt.Println(rand.Intn(100))     // 0-99 arası rastgele
    fmt.Println(rand.Float64())     // 0-1 arası rastgele ondalık
}
```

---

## 5. `time` — Tarih ve Saat

```go
import (
    "fmt"
    "time"
)

func main() {
    // Şu an
    simdi := time.Now()
    fmt.Println(simdi)                       // tam tarih-saat
    fmt.Println(simdi.Year(), simdi.Month()) // 2026 June
    fmt.Println(simdi.Hour(), simdi.Minute())

    // Biçimlendirme (Go'nun özel referans tarihi: 2006-01-02 15:04:05)
    fmt.Println(simdi.Format("2006-01-02"))       // 2026-06-18
    fmt.Println(simdi.Format("15:04:05"))         // 14:30:00
    fmt.Println(simdi.Format("02/01/2006 15:04")) // 18/06/2026 14:30

    // Süre işlemleri
    yarin := simdi.Add(24 * time.Hour)
    fmt.Println(yarin.Format("2006-01-02"))

    // Bekleme
    time.Sleep(2 * time.Second)  // 2 saniye bekle

    // Süre ölçme
    baslangic := time.Now()
    // ... bir iş ...
    sure := time.Since(baslangic)
    fmt.Println("Geçen süre:", sure)
}
```

> ⚠️ Go'da tarih biçimlendirme için her zaman `2006-01-02 15:04:05` referans tarihi kullanılır. Bu garip görünür ama Go'nun standardıdır.

---

## 6. `os` — İşletim Sistemi

```go
import (
    "fmt"
    "os"
)

func main() {
    // Komut satırı argümanları
    fmt.Println(os.Args)  // [program adı arg1 arg2 ...]

    // Ortam değişkeni oku
    yol := os.Getenv("PATH")
    fmt.Println(yol)

    // Ortam değişkeni ayarla
    os.Setenv("API_KEY", "12345")

    // Dosya oluştur ve yaz
    dosya, _ := os.Create("test.txt")
    dosya.WriteString("Merhaba dosya")
    dosya.Close()

    // Dosya oku
    icerik, _ := os.ReadFile("test.txt")
    fmt.Println(string(icerik))  // Merhaba dosya

    // Dosya sil
    os.Remove("test.txt")

    // Programdan çık
    // os.Exit(1)  // 1 = hata kodu
}
```

---

## 7. `bufio` — Verimli Okuma (Kullanıcı Girdisi)

Terminalden kullanıcı girdisi almak için en çok kullanılan yöntem:

```go
import (
    "bufio"
    "fmt"
    "os"
    "strings"
)

func main() {
    okuyucu := bufio.NewReader(os.Stdin)

    fmt.Print("Adınız: ")
    isim, _ := okuyucu.ReadString('\n')  // Enter'a kadar oku
    isim = strings.TrimSpace(isim)        // satır sonu boşluğunu temizle

    fmt.Println("Merhaba", isim)
}
```

---

## 8. `sort` — Sıralama

```go
import (
    "fmt"
    "sort"
)

func main() {
    sayilar := []int{5, 2, 8, 1, 9}
    sort.Ints(sayilar)
    fmt.Println(sayilar)  // [1 2 5 8 9]

    isimler := []string{"Zeynep", "Ahmet", "Bora"}
    sort.Strings(isimler)
    fmt.Println(isimler)  // [Ahmet Bora Zeynep]

    // Özel sıralama (büyükten küçüğe)
    sort.Slice(sayilar, func(i, j int) bool {
        return sayilar[i] > sayilar[j]
    })
    fmt.Println(sayilar)  // [9 8 5 2 1]
}
```

---

## 9. `errors` — Hata Yönetimi

```go
import (
    "errors"
    "fmt"
)

// Önceden tanımlı hata
var ErrBulunamadi = errors.New("kayıt bulunamadı")

func kullaniciGetir(id int) error {
    if id <= 0 {
        // Hata sarmalama (wrapping)
        return fmt.Errorf("geçersiz id %d: %w", id, ErrBulunamadi)
    }
    return nil
}

func main() {
    err := kullaniciGetir(-1)
    if err != nil {
        fmt.Println(err)
        // Belirli bir hata mı kontrol et
        if errors.Is(err, ErrBulunamadi) {
            fmt.Println("Bulunamadı hatası tespit edildi")
        }
    }
}
```

---

## 10. `regexp` — Düzenli İfadeler (Regex)

```go
import (
    "fmt"
    "regexp"
)

func main() {
    // E-posta geçerli mi?
    desen := regexp.MustCompile(`^[a-z0-9.]+@[a-z]+\.[a-z]+$`)
    fmt.Println(desen.MatchString("test@mail.com")) // true
    fmt.Println(desen.MatchString("gecersiz"))      // false

    // Metinden sayıları çek
    sayiDeseni := regexp.MustCompile(`\d+`)
    sonuc := sayiDeseni.FindAllString("abc 123 def 456", -1)
    fmt.Println(sonuc)  // [123 456]

    // Değiştirme
    temiz := sayiDeseni.ReplaceAllString("a1b2c3", "*")
    fmt.Println(temiz)  // a*b*c*
}
```

---

## 11. `slices` ve `maps` — Yardımcılar (Go 1.21+)

Yeni Go sürümleriyle gelen pratik araçlar:

```go
import (
    "fmt"
    "slices"
)

func main() {
    sayilar := []int{3, 1, 4, 1, 5}

    fmt.Println(slices.Contains(sayilar, 4))  // true  içeriyor mu
    fmt.Println(slices.Index(sayilar, 4))     // 2     konumu
    fmt.Println(slices.Max(sayilar))          // 5
    fmt.Println(slices.Min(sayilar))          // 1

    slices.Sort(sayilar)
    fmt.Println(sayilar)  // [1 1 3 4 5]

    fmt.Println(slices.Reverse)  // ters çevirme de var
}
```

---

<a name="farkli-kullanimlar"></a>
# 🔧 FONKSİYON VE DÖNGÜLERİN FARKLI KULLANIMLARI

Temel kullanımı öğrendin. Şimdi bu yapıların Go'ya özel ve ileri kullanım yollarına bakalım.

## FONKSİYONLAR

### 1. İsimli Dönüş Değerleri (Named Returns)

Dönüş değerlerine baştan isim verebilirsin:

```go
func bol(a, b int) (bolum int, kalan int) {
    bolum = a / b
    kalan = a % b
    return  // değişkenleri otomatik döner
}

func main() {
    b, k := bol(17, 5)
    fmt.Println(b, k)  // 3 2
}
```

### 2. Değişken Sayıda Argüman (Variadic)

Kaç tane argüman geleceğini bilmiyorsan `...` kullan:

```go
func topla(sayilar ...int) int {
    toplam := 0
    for _, s := range sayilar {
        toplam += s
    }
    return toplam
}

func main() {
    fmt.Println(topla(1, 2, 3))        // 6
    fmt.Println(topla(1, 2, 3, 4, 5))  // 15
    fmt.Println(topla())               // 0

    // Slice'ı argüman olarak geç
    dizi := []int{10, 20, 30}
    fmt.Println(topla(dizi...))  // 60
}
```

### 3. Fonksiyonu Değişkene Atama (First-class Functions)

Go'da fonksiyonlar da bir değerdir, değişkene atanabilir:

```go
func main() {
    // Fonksiyonu değişkene ata
    carp := func(a, b int) int {
        return a * b
    }
    fmt.Println(carp(4, 5))  // 20

    // Fonksiyonu başka fonksiyona parametre olarak geç
    islem := func(a, b int, f func(int, int) int) int {
        return f(a, b)
    }
    fmt.Println(islem(3, 4, carp))  // 12
}
```

### 4. Closure (Kapanış)

Bir fonksiyon, dışındaki değişkenleri "hatırlayabilir":

```go
func sayacOlustur() func() int {
    sayac := 0
    return func() int {
        sayac++
        return sayac
    }
}

func main() {
    say := sayacOlustur()
    fmt.Println(say())  // 1
    fmt.Println(say())  // 2
    fmt.Println(say())  // 3  (sayac değerini hatırlıyor!)
}
```

### 5. Defer ile Ertelenmiş Çalıştırma

`defer`, fonksiyon biterken çalışır. Dosya kapatma, kilit açma için ideal:

```go
func dosyaIsle() {
    fmt.Println("1. dosya açıldı")
    defer fmt.Println("3. dosya kapatıldı (en son çalışır)")
    fmt.Println("2. dosya işleniyor")
}
// Çıktı:
// 1. dosya açıldı
// 2. dosya işleniyor
// 3. dosya kapatıldı (en son çalışır)
```

> 💡 Birden fazla `defer` varsa ters sırada çalışır (son tanımlanan ilk çalışır).

### 6. Anonim Fonksiyon (Hemen Çalıştırma)

```go
func main() {
    // Tanımla ve hemen çalıştır
    sonuc := func(a, b int) int {
        return a + b
    }(3, 5)  // sondaki (3, 5) hemen çağırır

    fmt.Println(sonuc)  // 8
}
```

### 7. Lambda / Arrow Function Var mı?

Go'da JavaScript'teki `=>` veya Python'daki `lambda` gibi **kısa bir sözdizimi yoktur.** Go'nun tasarım felsefesi "tek ve net bir yol olsun" olduğu için bu eklenmemiştir. Bunun yerine her yerde aynı **anonim fonksiyon** yapısı kullanılır.

Diğer dillerden gelenler için karşılaştırma:

```text
JavaScript:  const topla = (a, b) => a + b;
Python:      topla = lambda a, b: a + b
Go:          topla := func(a, b int) int { return a + b }
```

Yani Go'da lambda'nın karşılığı **`func(...) {...}`** ifadesidir. Pratikte en çok şu yerlerde lambda gibi kullanılır:

```go
import (
    "fmt"
    "sort"
)

func main() {
    sayilar := []int{5, 2, 8, 1}

    // Sıralamada anlık fonksiyon (JS'de (a,b) => b-a gibi)
    sort.Slice(sayilar, func(i, j int) bool {
        return sayilar[i] > sayilar[j]
    })
    fmt.Println(sayilar)  // [8 5 2 1]

    // map/filter gibi işlemler — Go'da yerleşik map/filter yok,
    // anonim fonksiyonla kendin yazarsın
    ikiyleCarp := func(x int) int { return x * 2 }
    sonuc := []int{}
    for _, s := range sayilar {
        sonuc = append(sonuc, ikiyleCarp(s))
    }
    fmt.Println(sonuc)  // [16 10 4 2]
}
```

> 💡 **Özet:** Go'da lambda/arrow yoktur ama `func(){}` aynı işi görür. Sadece daha uzun yazılır. JavaScript/Python'dan alışkınsan başta uzun gelir, sonra alışırsın.

---

## KOŞULLAR (if / switch)

### 1. if İçinde Değişken Tanımlama

```go
func main() {
    // Değişken sadece if bloğunda geçerli
    if puan := 75; puan >= 50 {
        fmt.Println("Geçti:", puan)
    }
    // puan burada artık erişilemez
}
```

### 2. switch — if/else Zincirine Alternatif

Çok sayıda koşul varsa `switch` daha temizdir:

```go
func main() {
    gun := 3

    switch gun {
    case 1:
        fmt.Println("Pazartesi")
    case 2:
        fmt.Println("Salı")
    case 3:
        fmt.Println("Çarşamba")
    default:
        fmt.Println("Diğer gün")
    }
}
```

### 3. switch — Koşullu (Değişken Olmadan)

```go
func main() {
    puan := 85

    switch {
    case puan >= 90:
        fmt.Println("A")
    case puan >= 80:
        fmt.Println("B")  // bu çalışır
    case puan >= 70:
        fmt.Println("C")
    default:
        fmt.Println("F")
    }
}
```

### 4. switch — Birden Fazla Değer

```go
func main() {
    harf := "e"

    switch harf {
    case "a", "e", "i", "o", "u":
        fmt.Println("Sesli harf")
    default:
        fmt.Println("Sessiz harf")
    }
}
```

### 5. switch — Tip Kontrolü (Type Switch)

Bir interface'in gerçek tipini öğrenmek için:

```go
func tipYazdir(deger interface{}) {
    switch v := deger.(type) {
    case int:
        fmt.Println("Tam sayı:", v)
    case string:
        fmt.Println("Metin:", v)
    case bool:
        fmt.Println("Boolean:", v)
    default:
        fmt.Println("Bilinmeyen tip")
    }
}

func main() {
    tipYazdir(42)       // Tam sayı: 42
    tipYazdir("merhaba") // Metin: merhaba
    tipYazdir(true)     // Boolean: true
}
```

---

## DÖNGÜLER (for'un tüm halleri)

Go'da `while`, `do-while`, `foreach` ayrı ayrı yoktur — hepsi `for` ile yapılır.

### 1. Klasik for

```go
for i := 0; i < 5; i++ {
    fmt.Println(i)  // 0 1 2 3 4
}
```

### 2. while Gibi Kullanım

Go'da `while` yok, koşullu `for` kullanılır:

```go
sayac := 0
for sayac < 5 {  // "while sayac < 5" gibi
    fmt.Println(sayac)
    sayac++
}
```

### 3. Sonsuz Döngü (do-while benzeri)

```go
sayi := 0
for {  // sonsuz döngü
    sayi++
    fmt.Println(sayi)
    if sayi >= 3 {
        break  // koşul sağlanınca çık
    }
}
```

### 4. range ile Gezinme (foreach)

```go
// Slice üzerinde
meyveler := []string{"elma", "armut", "muz"}
for indeks, meyve := range meyveler {
    fmt.Println(indeks, meyve)
}

// Map üzerinde
fiyatlar := map[string]int{"elma": 10, "muz": 20}
for anahtar, deger := range fiyatlar {
    fmt.Println(anahtar, deger)
}

// String üzerinde (harf harf)
for indeks, harf := range "abc" {
    fmt.Printf("%d: %c\n", indeks, harf)
}

// Sadece sayıyı kullan (Go 1.22+)
for i := range 5 {
    fmt.Println(i)  // 0 1 2 3 4
}
```

### 5. continue ve break

```go
for i := 0; i < 10; i++ {
    if i%2 == 0 {
        continue  // çift sayıları atla, döngünün başına dön
    }
    if i > 7 {
        break     // 7'den büyükse döngüyü tamamen bitir
    }
    fmt.Println(i)  // 1 3 5 7
}
```

### 6. Etiketli Döngü (İç İçe Döngüden Çıkma)

İç içe döngüde en dıştakinden çıkmak için etiket kullanılır:

```go
disDongu:
    for i := 0; i < 3; i++ {
        for j := 0; j < 3; j++ {
            if i*j > 2 {
                break disDongu  // en dış döngüden çık
            }
            fmt.Println(i, j)
        }
    }
```

---

## Özet: Hangi Durumda Ne Kullanılır?

| İhtiyaç | Kullanım |
|---------|----------|
| Belirli sayıda tekrar | `for i := 0; i < n; i++` |
| Koşul sağlanana kadar (while) | `for kosul {}` |
| Sonsuz döngü | `for {}` |
| Liste/map gezme (foreach) | `for k, v := range x` |
| 2-3 koşul | `if / else if / else` |
| Çok sayıda koşul | `switch` |
| Tip kontrolü | `switch v := x.(type)` |
| Argüman sayısı belirsiz | `func f(args ...int)` |
| Fonksiyon parametre olarak | `func(a, b int) int` tipi |
| Kaynak temizleme | `defer` |

---

<a name="proje-yapisi"></a>
# 🏗️ PROJE YAPISI VE EN İYİ PRATİKLER

Tek dosyalık programlardan gerçek projelere geçerken yapıyı doğru kurmak önemli.

## Standart Proje Yapısı

Orta/büyük bir Go projesi genelde şöyle organize edilir:

```text
projem/
├── go.mod                 # modül tanımı ve bağımlılıklar
├── go.sum                 # bağımlılık kilitleme
├── main.go                # giriş noktası
├── cmd/                   # çalıştırılabilir uygulamalar
│   └── server/
│       └── main.go
├── internal/              # sadece bu projeye özel kod (dışarıdan import edilemez)
│   ├── handler/           # HTTP handler'ları
│   ├── service/           # iş mantığı
│   ├── repository/        # veritabanı erişimi
│   └── model/             # veri yapıları
├── pkg/                   # dışarıdan da kullanılabilir kod
├── config/                # yapılandırma
└── test/                  # test yardımcıları
```

> 🔑 `internal/` klasörü özeldir: içindeki kod sadece o proje tarafından import edilebilir. Gizli tutmak istediğin kodu buraya koy.

## Katmanlı Mimari (Layered Architecture)

İyi bir backend genelde 3 katmana ayrılır:

```text
Handler  →  Service  →  Repository  →  Veritabanı
(HTTP)      (iş mantığı)  (veri erişimi)
```

- **Handler:** HTTP isteğini alır, doğrular, Service'i çağırır
- **Service:** İş mantığını içerir (asıl kurallar burada)
- **Repository:** Veritabanı sorgularını yapar

Bu ayrım kodu test edilebilir ve değiştirilebilir kılar.

## İsimlendirme Kuralları

Go'nun katı isimlendirme gelenekleri var:

```go
// Değişken/fonksiyon: camelCase
var kullaniciSayisi int
func hesaplaToplam() {}

// Dışa açık (public): BüyükHarfle başla
func KullaniciOlustur() {}
type Kullanici struct {}

// Gizli (private): küçükHarfle başla
func dogrula() {}

// Sabitler: camelCase veya PascalCase (ALL_CAPS DEĞİL!)
const maxDeneme = 3
const VarsayilanPort = 8080

// Kısaltmalar tam büyük/küçük: HTTP, URL, ID, API
var userID int        // userId DEĞİL
func parseURL() {}    // parseUrl DEĞİL
```

**Effective Go'dan resmi isimlendirme kuralları:**

- **Paket isimleri:** Kısa, tek kelime, küçük harf olmalı (`bytes`, `http`, `json`). Alt çizgi veya karışık harf kullanma. Paket adı, klasör adıyla aynı olur.
- **Getter'larda `Get` kullanma:** `owner` alanının getter'ı `Owner()` olmalı, `GetOwner()` değil. Setter ise `SetOwner()` olur.
- **Tek metodlu interface'lere `-er` eki:** `Reader`, `Writer`, `Formatter` gibi. Türkçe projede de bu İngilizce gelenek korunur.
- **Tekrarı önle:** `bufio` paketindeki okuyucu `bufio.Reader`'dır, `bufio.BufReader` değil. Çünkü zaten `bufio.` ön eki var.

### gofmt — Otomatik Biçimlendirme

Go'nun en sevilen özelliklerinden biri: kod biçimlendirme tartışması yoktur, makine halleder. `gofmt` (veya `go fmt`) kodunu standart stile sokar:

```bash
go fmt ./...   # tüm projeyi biçimlendir
```

VS Code'da Go eklentisi kaydederken otomatik çalıştırır. Girinti için sekme (tab) kullanılır, satır uzunluğu sınırı yoktur, struct alanları otomatik hizalanır. **Asla manuel hizalama yapma, gofmt'e bırak.**

> 💡 Tüm standart kütüphane kodu gofmt ile biçimlendirilmiştir. Senin kodun da öyle olmalı ki başka Go geliştiricileri rahat okusun.

### Noktalı Virgül Kuralı (Önemli Tuzak)

Go'da satır sonlarına noktalı virgül koymazsın — derleyici otomatik ekler. Ama bunun bir yan etkisi var: **açılış süslü parantezini bir alt satıra koyamazsın:**

```go
// DOĞRU
if x > 0 {
    return y
}

// HATA! Derleyici "{" öncesine ; ekler, kod bozulur
if x > 0
{
    return y
}
```

Bu yüzden Go'da `{` her zaman ifadeyle aynı satırda olur. Bu bir stil tercihi değil, dilin kuralıdır.

## Bağımlılık Yönetimi (Go Modules)

```bash
# Yeni proje başlat
go mod init github.com/kullanici/projem

# Paket ekle
go get github.com/gin-gonic/gin

# Belirli sürüm
go get github.com/gin-gonic/gin@v1.9.0

# Kullanılmayanları temizle, eksikleri ekle
go mod tidy

# Bağımlılıkları indir
go mod download

# Bağımlılıkları yerel klasöre kopyala
go mod vendor
```

---

<a name="sik-hatalar"></a>
# ⚠️ SIK YAPILAN HATALAR (GOTCHAS)

Yeni başlayanların en çok takıldığı tuzaklar.

## 1. Döngü Değişkeni ve Goroutine (Go 1.22 öncesi)

```go
// TUZAK (Go 1.22 öncesi): hep son değer yazdırılır
for i := 0; i < 3; i++ {
    go func() {
        fmt.Println(i)  // beklenmedik: 3 3 3
    }()
}

// ÇÖZÜM 1: değişkeni parametre olarak geç
for i := 0; i < 3; i++ {
    go func(n int) {
        fmt.Println(n)  // 0 1 2
    }(i)
}

// ÇÖZÜM 2: döngü içinde kopya oluştur
for i := 0; i < 3; i++ {
    i := i  // yerel kopya
    go func() {
        fmt.Println(i)
    }()
}
```

> 💡 Go 1.22'den sonra bu otomatik düzeltildi, ama eski kodlarda hâlâ görürsün.

## 2. nil Map'e Yazma

```go
// HATA: nil map'e yazılamaz, panic verir
var m map[string]int
// m["a"] = 1  // panic: assignment to entry in nil map

// DOĞRU: make ile başlat
m = make(map[string]int)
m["a"] = 1  // çalışır
```

## 3. Slice Kopyalama Yanılgısı

```go
// Slice'lar referans gibi davranır
orijinal := []int{1, 2, 3}
kopya := orijinal       // gerçek kopya DEĞİL!
kopya[0] = 99
fmt.Println(orijinal)   // [99 2 3] — orijinal de değişti!

// DOĞRU kopya:
gercekKopya := make([]int, len(orijinal))
copy(gercekKopya, orijinal)
```

## 4. defer ve Döngü

```go
// TUZAK: defer'ler döngü değil FONKSİYON bitince çalışır
func dosyalariIsle(dosyalar []string) {
    for _, d := range dosyalar {
        f, _ := os.Open(d)
        defer f.Close()  // tüm dosyalar fonksiyon SONUNDA kapanır!
        // ... binlerce dosya varsa hepsi açık kalır
    }
}

// DOĞRU: ayrı fonksiyona al
func dosyaIsle(yol string) {
    f, _ := os.Open(yol)
    defer f.Close()  // bu fonksiyon bitince hemen kapanır
    // ...
}
```

## 5. Hata Görmezden Gelme

```go
// KÖTÜ: hatayı yoksaymak
deger, _ := strconv.Atoi("abc")  // hata yutuldu, deger = 0

// İYİ: her zaman kontrol et
deger, err := strconv.Atoi("abc")
if err != nil {
    // hatayı işle
}
```

## 6. Pointer Receiver Karışıklığı

```go
type Sayac struct {
    deger int
}

// Value receiver: kopya üzerinde çalışır, orijinali DEĞİŞTİRMEZ
func (s Sayac) ArtirYanlis() {
    s.deger++  // sadece kopya değişir
}

// Pointer receiver: orijinali değiştirir
func (s *Sayac) Artir() {
    s.deger++  // orijinal değişir
}
```

> 💡 Kural: struct'ı değiştirecek metodlarda her zaman pointer receiver (`*`) kullan.

## 7. Aynı Klasörde Farklı Paket Adı Kullanma

```go
// dosya: proje/main.go
package main

// dosya: proje/yardimci.go  (AYNI klasörde!)
package yardimci   // ❌ HATA: main.go ile çakışıyor
```

```
found packages main (main.go) and yardimci (yardimci.go) in /proje
```

**Görsel karşılaştırma — yanlış ve doğru:**

```
❌ YANLIŞ                          ✅ DOĞRU
proje/                             proje/
├── main.go   → package main       ├── main.go        → package main
└── yardimci.go → package yardimci └── internal/
    (aynı klasör, farklı paket         └── yardimci/
     adı → DERLEME HATASI)                └── araclar.go → package yardimci
                                        (farklı klasör, farklı paket adı → SORUNSUZ,
                                         ama artık import ETMEK gerekiyor)
```

> 💡 Kural: aynı klasördeki TÜM `.go` dosyaları aynı `package` adını taşımak zorunda (test dosyaları hariç). Paylaşılabilir kod için ayrı bir alt klasör aç (örn. `internal/yardimci/`), oraya farklı bir paket adı ver.

## 8. `main` Paketini Import Etmeye Çalışmak

```go
// altklasor/araclar.go
package main   // ❌ burada "main" olamaz, dışarıdan import edilemez

func Yardimci() {}
```

```go
// main.go
import "proje/altklasor"
altklasor.Yardimci()   // derleme hatası: main paketleri import edilemez
```

**Görsel karşılaştırma — yanlış ve doğru:**

```
❌ YANLIŞ                              ✅ DOĞRU
proje/                                 proje/
├── main.go       → package main       ├── main.go       → package main
└── altklasor/                         └── altklasor/
    └── araclar.go → package main          └── araclar.go → package altklasor
        (main paketi import edilemez,          (artık import "proje/altklasor"
         proje/altklasor'dan çağrılamaz)        ile çağrılabilir: altklasor.Yardimci())
```

> 💡 Kural: `package main` sadece programın giriş noktasında (genelde tek bir `main.go`'da) kullanılır. Başka bir yerden çağrılacak kod, klasör adına uygun bir paket adı taşımalı (örn. `package araclar`).

## 9. Import Yolunda Yanlış Harf Büyüklüğü (Windows/macOS'ta Fark Edilmez!)

```go
// Gerçek klasör: internal/onnx/  (küçük harf)

import "yuz-tespiti/internal/Onnx"   // ❌ büyük "O" ile yazılmış
```

```
Windows / macOS (APFS):  sessizce ÇALIŞIR (dosya sistemi harf duyarsız)
Linux (sunucu, CI/CD):   package Onnx is not in std  ❌ DERLEME HATASI
```

> 💡 Kural: Windows veya macOS'ta geliştirip Linux sunucuya deploy ediyorsan bu tuzağa özellikle dikkat et — kendi bilgisayarında hiç hata görmeden, sunucuda aniden derleme patlayabilir. Klasör/dosya adlarını ve import yollarını her zaman küçük harf ve birebir aynı şekilde yaz.

---

<a name="deyimler"></a>
# 💡 GO DEYİMLERİ VE İPUÇLARI (IDIOMS)

Deneyimli Go geliştiricilerinin kullandığı yaygın kalıplar.

## Erken Dönüş (Early Return)

İç içe if'ler yerine erken dön, kod daha okunur olur:

```go
// KÖTÜ: iç içe
func islem(x int) error {
    if x > 0 {
        if x < 100 {
            // asıl iş
            return nil
        } else {
            return errors.New("çok büyük")
        }
    } else {
        return errors.New("pozitif olmalı")
    }
}

// İYİ: erken dönüş
func islemIyi(x int) error {
    if x <= 0 {
        return errors.New("pozitif olmalı")
    }
    if x >= 100 {
        return errors.New("çok büyük")
    }
    // asıl iş — artık temiz
    return nil
}
```

## Boş Struct ile Set (Küme)

Go'da `set` tipi yok. Boş struct'la map kullanılır (hafıza dostu):

```go
// Değer önemli değil, sadece anahtar var mı önemli
set := make(map[string]struct{})
set["elma"] = struct{}{}
set["armut"] = struct{}{}

if _, varMi := set["elma"]; varMi {
    fmt.Println("elma var")
}
```

## Yapılandırma için Functional Options

Çok parametreli yapıcılar için temiz bir desen:

```go
type Sunucu struct {
    port    int
    timeout int
}

type Secenek func(*Sunucu)

func Port(p int) Secenek {
    return func(s *Sunucu) { s.port = p }
}

func Timeout(t int) Secenek {
    return func(s *Sunucu) { s.timeout = t }
}

func YeniSunucu(secenekler ...Secenek) *Sunucu {
    s := &Sunucu{port: 8080, timeout: 30}  // varsayılanlar
    for _, secenek := range secenekler {
        secenek(s)
    }
    return s
}

func main() {
    // Sadece istediğin ayarı ver
    s := YeniSunucu(Port(3000), Timeout(60))
    fmt.Println(s.port, s.timeout)  // 3000 60
}
```

## Hata Sarmalama (Error Wrapping)

Hatanın nereden geldiğini kaybetmeden katman katman bilgi ekle:

```go
func katman1() error {
    return errors.New("temel hata")
}

func katman2() error {
    if err := katman1(); err != nil {
        return fmt.Errorf("katman2 başarısız: %w", err)  // %w sarar
    }
    return nil
}

func main() {
    err := katman2()
    fmt.Println(err)  // katman2 başarısız: temel hata
}
```

## context'i İlk Parametre Yap

Go geleneğinde `context.Context` her zaman ilk parametredir:

```go
func veriGetir(ctx context.Context, id int) error {
    // ...
}
```

---

<a name="kutuphaneler"></a>
# 🧰 POPÜLER ÜÇÜNCÜ PARTİ KÜTÜPHANELER

Standart kütüphane güçlüdür ama bazı işler için topluluk kütüphaneleri kullanılır.

## Web Framework'leri

| Kütüphane | Açıklama |
|-----------|----------|
| **Gin** | En popüler, hızlı, basit web framework. API'ler için ideal. |
| **Echo** | Gin'e benzer, zengin özellikli alternatif. |
| **Fiber** | Express.js'e benzer sözdizimi, çok hızlı. |
| **Chi** | Hafif, standart kütüphaneye yakın router. |

### Gin Örneği

```go
package main

import "github.com/gin-gonic/gin"

func main() {
    r := gin.Default()

    r.GET("/merhaba", func(c *gin.Context) {
        c.JSON(200, gin.H{
            "mesaj": "Merhaba Dünya",
        })
    })

    r.GET("/kullanici/:id", func(c *gin.Context) {
        id := c.Param("id")
        c.JSON(200, gin.H{"id": id})
    })

    r.Run(":8080")
}
```

## Veritabanı

| Kütüphane | Açıklama |
|-----------|----------|
| **GORM** | En popüler ORM. Struct'larla veritabanı yönetimi. |
| **sqlx** | `database/sql` üzerine ince katman, daha pratik. |
| **pgx** | PostgreSQL için yüksek performanslı sürücü. |
| **sqlc** | SQL'den otomatik Go kodu üretir. |

### GORM Örneği

```go
import "gorm.io/gorm"

type Kullanici struct {
    ID   uint
    Ad   string
    Yas  int
}

// Tablo oluştur
db.AutoMigrate(&Kullanici{})

// Ekle
db.Create(&Kullanici{Ad: "Ahmet", Yas: 25})

// Bul
var k Kullanici
db.First(&k, 1)  // id=1 olanı getir

// Güncelle
db.Model(&k).Update("Yas", 26)

// Sil
db.Delete(&k)
```

## Diğer Faydalı Kütüphaneler

| Kütüphane | Ne işe yarar |
|-----------|--------------|
| **cobra** | CLI uygulamaları (komut satırı araçları) |
| **viper** | Yapılandırma yönetimi (env, yaml, json) |
| **zap / zerolog** | Yüksek performanslı loglama |
| **testify** | Test yardımcıları (assert, mock) |
| **validator** | Struct doğrulama |
| **golang-migrate** | Veritabanı migration yönetimi |
| **godotenv** | .env dosyası okuma |

```bash
# Kütüphane ekleme örneği
go get github.com/gin-gonic/gin
go get gorm.io/gorm
go get github.com/spf13/cobra
```

---

<a name="pratik"></a>
## Pratik Yapma Önerileri

Sadece okumak yetmez, mutlaka kod yaz.

### Başlangıç projeleri
1. Hesap makinesi (terminal)
2. Sayı tahmin oyunu
3. Yapılacaklar listesi (to-do)
4. Birim çevirici (km → mil)

### Orta seviye projeleri
1. JSON dosyası okuyan/yazan not uygulaması
2. Basit REST API (kullanıcı ekle/listele)
3. Web scraper (siteden veri çekme)
4. Eşzamanlı dosya indirici

### İleri seviye projeleri
1. URL kısaltma servisi (veritabanlı)
2. Gerçek zamanlı sohbet uygulaması (WebSocket)
3. CLI aracı (örn. dosya organize edici)
4. Mikroservis (Gin + PostgreSQL + Redis)

### Faydalı kaynaklar

**Resmi Go Dökümantasyonu (en güvenilir kaynaklar):**
- **Go Dökümantasyon Ana Sayfası** — https://go.dev/doc/ (her şeyin başlangıç noktası)
- **A Tour of Go** — https://go.dev/tour (resmi interaktif eğitim, tarayıcıda kod çalıştır)
- **Go Tutorial'ları** — https://go.dev/doc/tutorial/ (adım adım resmi rehberler)
- **Effective Go** — https://go.dev/doc/effective_go (deyimsel ve temiz Go yazma sanatı)
- **Go Dil Spesifikasyonu** — https://go.dev/ref/spec (dilin resmi tanımı, en teknik kaynak)
- **Sürüm Notları** — https://go.dev/doc/devel/release (her sürümde ne değişti)
- **Standart Kütüphane** — https://pkg.go.dev/std (tüm paketlerin referansı)
- **Paket Arama** — https://pkg.go.dev (üçüncü parti paketler dahil her şey)

**Pratik öğrenme:**
- **Go by Example** — https://gobyexample.com (örneklerle öğrenme)
- **Exercism Go Track** — pratik egzersizler ve geri bildirim
- **Go Playground** — https://go.dev/play (kurulum olmadan tarayıcıda Go çalıştır)

> 💡 Bir konuyu derinlemesine öğrenmek istediğinde önce Effective Go'yu, teknik bir ayrıntı için dil spesifikasyonunu, bir paketin nasıl kullanıldığını öğrenmek için pkg.go.dev'i kullan.

---

## Öğrenme Sırası Özeti

```
🟢 BAŞLANGIÇ
   Değişkenler → Koşullar → Döngüler → Fonksiyonlar
   → Slice/Map → Struct
        ↓
🟡 ORTA
   Pointer → Metodlar → Interface → Error Handling
   → Paketler → Goroutine → WaitGroup → Mutex
   → Channel → JSON → Test
        ↓
🔴 İLERİ
   Context → Generics → Worker Pool → Panic/Recover
   → HTTP → Veritabanı → Performans → (gRPC, Reflection...)
```

**Tavsiye:** Her seviyeyi tamamen bitirmeden bir sonrakine geçme. Her konuyu okuduktan sonra kendi başına küçük bir örnek yaz. Anlamadığın yeri tekrar et.

İyi şanslar! 🚀
