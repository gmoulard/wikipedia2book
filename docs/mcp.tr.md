# Yapay zekâ asistanında Wikipedia2Book (MCP)

Claude veya MCP destekleyen başka bir asistan sayfaları bulabilir, kitabı düzenleyebilir ve size PDF bağlantısını verebilir. MCP (Model Context Protocol), bir yapay zekâ asistanının dış hizmetleri kullanmasını sağlayan açık bir standarttır.

## Bağlanma

Bu adresi asistanınıza verin. Hiçbir şey kurmanız gerekmez; hesap veya anahtar da gerekmez.

```
https://wikipedia2book.toolforge.org/mcp
```

- **Claude** (web, bilgisayar, telefon): ayarları açın, "Connectors" bölümüne gidin, özel bir bağlayıcı ekleyin ve adresi yapıştırın.
- **Claude Code**: şu komutu çalıştırın: `claude mcp add --transport http --scope user wikipedia2book https://wikipedia2book.toolforge.org/mcp`
- **Diğer asistanlar**: bu adresle, kimlik doğrulaması olmadan uzak bir MCP sunucusu ("Streamable HTTP" türü) ekleyin.

## İstek örnekleri

- "Karayipler'in yanardağları hakkında, her ada için bir bölüm olan A5 bir kitap yap."
- "Bu Vikipedi kitap sayfasından bir PDF yap: `https://fr.wikipedia.org/wiki/Livre:Animaux`."
- "Yanardağ maddesinin bağlantı verdiği sayfaları kitabıma ekle, sonra bana bağlantıyı yeniden ver."

## Bilmeniz gerekenler

- Asistan size bir bağlantı verir. PDF, bağlantıyı açtığınızda oluşturulur; büyük bir kitap için bu birkaç dakika sürebilir.
- Kapak ve son sayfa, ilk maddenin ilk iki görselini alır. Asistandan başka görseller isteyebilir veya hiç görsel olmamasını söyleyebilirsiniz. Eksik görsel sonraki maddelerden alınır.
- Bağlantı kitabın tamamını içerir: sayfalar, bölümler, metinler, kapak ve biçim. Sunucu hiçbir kopya saklamaz. Bağlantıya sahip olan herkes aynı kitabı oluşturabilir.
- Bir bağlantı, bölümleriyle birlikte yaklaşık 250 madde içerebilir. Uzun metinler bu sayıyı azaltır.
- Görsellerin ve belgelerin bir internet adresi olmalıdır. Bilgisayarınızdan dosya eklemek için [web sitesini](https://wikipedia2book.toolforge.org/app) kullanın.
- Web sitesinin sınırları burada da geçerlidir: bir PDF en fazla 300 madde içerir, daha büyük bir kitap ciltler hâlinde oluşturulur. [Gizlilik politikası](privacy.md) (İngilizce) geçerlidir.
