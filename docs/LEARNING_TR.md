# Web Scraping Ogrenme Notlari

Bu notlar, projeyi adim adim nasil gelistirdigimizi anlatir. Calisan son surum kok klasordeki `main.py` dosyasidir.

## 1. Sayfayi getirme

`requests.get(url, timeout=30)` siteye HTTP GET istegi gonderir. `response.text` cevapta gelen HTML metnidir. `response.raise_for_status()` HTTP hata cevabinda programi durdurur. `200`, basarili bir HTTP durum kodudur.

## 2. HTML icinden bilgi bulma

`BeautifulSoup(response.text, "html.parser")` HTML'yi inceleyebilecegimiz bir yapiya donusturur.

| Secim | Anlami |
| --- | --- |
| `find_all("div", class_="quote")` | Sayfadaki butun soz kutulari |
| `quote.find("span", class_="text")` | O kutudaki soz |
| `quote.find("small", class_="author")` | O kutudaki yazar |
| `quote.find_all("a", class_="tag")` | O kutudaki konu etiketleri |

`find` ilk eslesmeyi, `find_all` butun eslesmeleri getirir. `get_text(strip=True)` HTML etiketleri yerine yaziyi alir ve basindaki/sonundaki bosluklari temizler.

## 3. Veriyi biriktirme

`data = []` bos liste olusturur. `data.append({...})` her sozun yazarini, metnini ve etiketlerini bir kayit olarak ekler.

`"Author"` tirnak icinde sabit bir alan adidir. `author` tirnaksiz yazildiginda yazar adini saklayan degiskendir.

## 4. Excel'e kaydetme

`pd.DataFrame(data)` kayitlari tabloya donusturur. `df.to_excel(..., index=False)` tabloyu Excel'e yazar. `index=False`, Pandas satir numaralarini ayri bir sutun olarak yazmaz.

## 5. Ikinci sayfaya gecme

Site adresinin sonunu `/page/2/` yaparak ikinci sayfanin verisini aldik. Tek sayfalik ilk denemelerde cikti adlari `quotes.xlsx` ve `quotes_page2.xlsx` idi. Son surum, butun sayfalari tek tabloda toplar.

## 6. Sayfalari otomatik gezme

`for page in range(1, 11)` dongusu 1'den 10'a kadar sayar. 11 dahil degildir.

`f"https://quotes.toscrape.com/page/{page}/"` ifadesi o turdaki sayiyi adrese koyar.

Dis dongu sayfalari, ic dongu o sayfanin sozlerini gezer. `data` dis donguden once acilir; boylece her sayfada sifirlanmaz. Excel/CSV kaydi donguler bittikten sonra bir kez yapilir. Girintiler hangi satirin hangi donguye ait oldugunu belirler.

## 7. Etiketler

Her etiketin metnini `tag_names` listesine ekledik. `", ".join(tag_names)` listeyi virgulle ayrilmis tek metin yapar. Ornegin `['love', 'life']`, `love, life` olur.

## 8. CSV ve kontrol

`to_csv(..., encoding="utf-8-sig", index=False)` CSV dosyasi olusturur. UTF-8 BOM, Excel'in karakter kodlamasini tanimasina yardimci olur.

`len(df)` toplam satir sayisidir. `df.duplicated(subset=['Quote']).sum()` ayni sozun ilkinden sonra gelen tekrarlarini sayar; kayit silmez.

## GitHub icin yapilan kucuk duzenlemeler

- Kod `main()` fonksiyonuna alindi. Dosya dogrudan calistirildiginda `if __name__ == "__main__":` satiri bu fonksiyonu baslatir.
- `Path(__file__).resolve().parent`, ciktilari Python dosyasinin yanina kaydeder. Terminalin baska bir klasorde olmasi dosyanin yerini degistirmez.
- Sayfalar arasina bir saniye ara ve beklenmeyen bos sayfa kontrolu eklendi.
- Gereksinimler, calistirma adimlari ve Ingilizce portfoy metni ayri dosyalara yazildi.

Bu surum konusmadaki son koddan yeniden olusturuldu. Bilgisayardaki onceki dosyalarin veya uretilmis Excel/CSV dosyalarinin birebir kopyasi degildir.
