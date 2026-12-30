# This file is part of Wikipedia2Book
# <https://github.com/gmoulard/wikipedia2book>.
# Copyright (c) 2026 Guillaume Moulard.
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, version 3.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

import base64
import binascii
import io
import math
import unicodedata
from datetime import date
from html import escape
from pathlib import Path
from typing import NamedTuple, get_args
from urllib.parse import quote

from PIL import Image, ImageOps

from app.models import SAFE_IMAGE_FORMATS, Article, BookChapter, BookImage, Project, Site, UploadedDocument

BookItem = Article | UploadedDocument


class ChapterGroup(NamedTuple):
    title: str
    items: list[BookItem]
    chapter: BookChapter | None = None
    number: str = ""

    @property
    def level(self) -> int:
        return self.number.count(".") + 1 if self.number else 1

_PAGE_SIZES = {
    "A0": (841, 1189), "A1": (594, 841), "A2": (420, 594),
    "A3": (297, 420), "A4": (210, 297), "A5": (148, 210),
    "A6": (105, 148), "Letter": (216, 279), "Legal": (216, 356),
}

# NE PAS ajouter de langue ici sans l'ajouter à SUPPORTED_LANGUAGES dans i18n.js (et inversement) : test_i18n.PdfLabelsTest.
PDF_LABELS = {
    "fr": {"volume": "Volume {index} sur {count}", "introduction": "Introduction", "toc": "Table des matières", "chapter": "Chapitre", "conclusion": "Conclusion", "license": "Licence", "no_chapter": "Sans chapitre", "edition": "Édition du {date}", "license_name": "Creative Commons Attribution – Partage dans les mêmes conditions 4.0 International (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.fr", "license_intro": "Les textes provenant de {sites} reproduits dans ce livre sont publiés sous licence {license} :", "license_terms": "Vous êtes libre de partager et d'adapter ce contenu, y compris à des fins commerciales, à condition de créditer les auteurs, d'indiquer la licence et si des modifications ont été apportées, et de diffuser toute adaptation sous la même licence.", "license_authors": "Les auteurs de chaque article sont crédités par le lien vers sa source, placé à la fin de l'article : il mène à la version reproduite, dont l'historique liste tous les contributeurs.", "license_media": "Les images et médias conservent leurs propres licences, indiquées dans chaque article.", "license_documents": "Les documents importés ({titles}) ne proviennent pas des projets Wikimédia et ne sont pas couverts par cette licence.", "license_unofficial": "Ce livre n'est pas une publication officielle de {sites} ni de la Wikimedia Foundation.", "license_wikisource": "Les textes provenant de Wikisource sont pour la plupart dans le domaine public ; les autres (traductions, éditions récentes) sont publiés sous la licence indiquée sur leur page Wikisource, en général CC BY-SA 4.0.", "license_wikinews": "Les articles provenant de Wikinews sont publiés sous la licence Creative Commons Attribution (CC BY), dans la version indiquée sur leur page Wikinews.", "toc_error": "erreur de génération", "error_page_heading": "Page non récupérée", "error_page_address": "Adresse", "error_page_reason": "Détail", "list_separator": ", ", "site_wikipedia": "Wikipédia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikilivres", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversité", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wiktionnaire", "site_wikinews": "Wikinews"},
    "en": {"volume": "Volume {index} of {count}", "introduction": "Introduction", "toc": "Table of contents", "chapter": "Chapter", "conclusion": "Conclusion", "license": "License", "no_chapter": "No chapter", "edition": "Edition of {date}", "license_name": "Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.en", "license_intro": "The texts from {sites} reproduced in this book are published under the {license} license:", "license_terms": "You are free to share and adapt this content, including for commercial purposes, provided that you credit the authors, indicate the license and whether changes were made, and distribute any adaptation under the same license.", "license_authors": "The authors of each article are credited by the link to its source at the end of the article: it leads to the reproduced version, whose history lists all contributors.", "license_media": "Images and media keep their own licenses, indicated in each article.", "license_documents": "The imported documents ({titles}) do not come from Wikimedia projects and are not covered by this license.", "license_unofficial": "This book is not an official publication of {sites} or of the Wikimedia Foundation.", "license_wikisource": "Texts from Wikisource are mostly in the public domain; the others (translations, recent editions) are published under the license shown on their Wikisource page, usually CC BY-SA 4.0.", "license_wikinews": "Articles from Wikinews are published under the Creative Commons Attribution (CC BY) license, in the version shown on their Wikinews page.", "toc_error": "generation error", "error_page_heading": "Page not retrieved", "error_page_address": "Address", "error_page_reason": "Details", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikibooks", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversity", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wiktionary", "site_wikinews": "Wikinews"},
    "es": {"volume": "Volumen {index} de {count}", "introduction": "Introducción", "toc": "Índice", "chapter": "Capítulo", "conclusion": "Conclusión", "license": "Licencia", "no_chapter": "Sin capítulo", "edition": "Edición del {date}", "license_name": "Creative Commons Atribución-CompartirIgual 4.0 Internacional (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.es", "license_intro": "Los textos procedentes de {sites} reproducidos en este libro se publican bajo la licencia {license}:", "license_terms": "Usted es libre de compartir y adaptar este contenido, incluso con fines comerciales, siempre que dé crédito a los autores, indique la licencia y si se han realizado cambios, y distribuya cualquier adaptación bajo la misma licencia.", "license_authors": "Los autores de cada artículo se acreditan mediante el enlace a su fuente, situado al final del artículo: lleva a la versión reproducida, cuyo historial enumera a todos los colaboradores.", "license_media": "Las imágenes y los archivos multimedia conservan sus propias licencias, indicadas en cada artículo.", "license_documents": "Los documentos importados ({titles}) no proceden de los proyectos Wikimedia y no están cubiertos por esta licencia.", "license_unofficial": "Este libro no es una publicación oficial de {sites} ni de la Fundación Wikimedia.", "license_wikisource": "Los textos procedentes de Wikisource están en su mayoría en el dominio público; los demás (traducciones, ediciones recientes) se publican bajo la licencia indicada en su página de Wikisource, generalmente CC BY-SA 4.0.", "license_wikinews": "Los artículos procedentes de Wikinoticias se publican bajo la licencia Creative Commons Atribución (CC BY), en la versión indicada en su página de Wikinoticias.", "toc_error": "error de generación", "error_page_heading": "Página no recuperada", "error_page_address": "Dirección", "error_page_reason": "Detalle", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikilibros", "site_wikivoyage": "Wikiviajes", "site_wikiversity": "Wikiversidad", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wikcionario", "site_wikinews": "Wikinoticias"},
    "pt": {"volume": "Volume {index} de {count}", "introduction": "Introdução", "toc": "Sumário", "chapter": "Capítulo", "conclusion": "Conclusão", "license": "Licença", "no_chapter": "Sem capítulo", "edition": "Edição de {date}", "license_name": "Creative Commons Atribuição-CompartilhaIgual 4.0 Internacional (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.pt", "license_intro": "Os textos provenientes de {sites} reproduzidos neste livro são publicados sob a licença {license}:", "license_terms": "Você é livre para compartilhar e adaptar este conteúdo, inclusive para fins comerciais, desde que dê crédito aos autores, indique a licença e se foram feitas alterações, e distribua qualquer adaptação sob a mesma licença.", "license_authors": "Os autores de cada artigo são creditados pelo link para a sua fonte, no final do artigo: ele leva à versão reproduzida, cujo histórico lista todos os colaboradores.", "license_media": "As imagens e mídias mantêm suas próprias licenças, indicadas em cada artigo.", "license_documents": "Os documentos importados ({titles}) não provêm dos projetos Wikimedia e não estão cobertos por esta licença.", "license_unofficial": "Este livro não é uma publicação oficial de {sites} nem da Fundação Wikimedia.", "license_wikisource": "Os textos provenientes do Wikisource estão, em sua maioria, em domínio público; os demais (traduções, edições recentes) são publicados sob a licença indicada em sua página do Wikisource, geralmente CC BY-SA 4.0.", "license_wikinews": "Os artigos provenientes do Wikinotícias são publicados sob a licença Creative Commons Atribuição (CC BY), na versão indicada em sua página do Wikinotícias.", "toc_error": "erro de geração", "error_page_heading": "Página não obtida", "error_page_address": "Endereço", "error_page_reason": "Detalhes", "list_separator": ", ", "site_wikipedia": "Wikipédia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikilivros", "site_wikivoyage": "Wikiviagem", "site_wikiversity": "Wikiversidade", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wikcionário", "site_wikinews": "Wikinotícias"},
    "it": {"volume": "Volume {index} di {count}", "introduction": "Introduzione", "toc": "Indice", "chapter": "Capitolo", "conclusion": "Conclusione", "license": "Licenza", "no_chapter": "Senza capitolo", "edition": "Edizione del {date}", "license_name": "Creative Commons Attribuzione - Condividi allo stesso modo 4.0 Internazionale (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.it", "license_intro": "I testi provenienti da {sites} riprodotti in questo libro sono pubblicati con licenza {license}:", "license_terms": "Sei libero di condividere e modificare questo contenuto, anche a fini commerciali, a condizione di citare gli autori, indicare la licenza e se sono state apportate modifiche, e distribuire ogni adattamento con la stessa licenza.", "license_authors": "Gli autori di ogni voce sono citati tramite il collegamento alla fonte, posto alla fine della voce: porta alla versione riprodotta, la cui cronologia elenca tutti i contributori.", "license_media": "Le immagini e i file multimediali mantengono le proprie licenze, indicate in ciascuna voce.", "license_documents": "I documenti importati ({titles}) non provengono dai progetti Wikimedia e non sono coperti da questa licenza.", "license_unofficial": "Questo libro non è una pubblicazione ufficiale di {sites} né della Wikimedia Foundation.", "license_wikisource": "I testi provenienti da Wikisource sono per lo più nel pubblico dominio; gli altri (traduzioni, edizioni recenti) sono pubblicati con la licenza indicata nella loro pagina di Wikisource, di solito CC BY-SA 4.0.", "license_wikinews": "Gli articoli provenienti da Wikinotizie sono pubblicati con licenza Creative Commons Attribuzione (CC BY), nella versione indicata nella loro pagina di Wikinotizie.", "toc_error": "errore di generazione", "error_page_heading": "Pagina non recuperata", "error_page_address": "Indirizzo", "error_page_reason": "Dettaglio", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikibooks", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversità", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wikizionario", "site_wikinews": "Wikinotizie"},
    "de": {"volume": "Band {index} von {count}", "introduction": "Einleitung", "toc": "Inhaltsverzeichnis", "chapter": "Kapitel", "conclusion": "Schlusswort", "license": "Lizenz", "no_chapter": "Ohne Kapitel", "edition": "Ausgabe vom {date}", "license_name": "Creative Commons Namensnennung – Weitergabe unter gleichen Bedingungen 4.0 International (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.de", "license_intro": "Die in diesem Buch wiedergegebenen Texte aus {sites} stehen unter der Lizenz {license}:", "license_terms": "Sie dürfen diese Inhalte teilen und bearbeiten, auch für kommerzielle Zwecke, sofern Sie die Autoren nennen, die Lizenz angeben, kenntlich machen, ob Änderungen vorgenommen wurden, und jede Bearbeitung unter derselben Lizenz weitergeben.", "license_authors": "Die Autoren jedes Artikels werden durch den Link zur Quelle am Ende des Artikels genannt: Er führt zur wiedergegebenen Version, deren Versionsgeschichte alle Beitragenden aufführt.", "license_media": "Bilder und Medien behalten ihre eigenen Lizenzen, die im jeweiligen Artikel angegeben sind.", "license_documents": "Die importierten Dokumente ({titles}) stammen nicht aus Wikimedia-Projekten und fallen nicht unter diese Lizenz.", "license_unofficial": "Dieses Buch ist keine offizielle Veröffentlichung von {sites} oder der Wikimedia Foundation.", "license_wikisource": "Die Texte aus Wikisource sind größtenteils gemeinfrei; die übrigen (Übersetzungen, neuere Ausgaben) stehen unter der auf ihrer Wikisource-Seite angegebenen Lizenz, meist CC BY-SA 4.0.", "license_wikinews": "Die Artikel aus Wikinews stehen unter der Lizenz Creative Commons Namensnennung (CC BY) in der auf ihrer Wikinews-Seite angegebenen Version.", "toc_error": "Fehler bei der Erzeugung", "error_page_heading": "Seite nicht abgerufen", "error_page_address": "Adresse", "error_page_reason": "Einzelheiten", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikibooks", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversity", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wiktionary", "site_wikinews": "Wikinews"},
    "nl": {"volume": "Deel {index} van {count}", "introduction": "Inleiding", "toc": "Inhoudsopgave", "chapter": "Hoofdstuk", "conclusion": "Conclusie", "license": "Licentie", "no_chapter": "Zonder hoofdstuk", "edition": "Editie van {date}", "license_name": "Creative Commons Naamsvermelding-GelijkDelen 4.0 Internationaal (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.nl", "license_intro": "De teksten uit {sites} in dit boek worden gepubliceerd onder de licentie {license}:", "license_terms": "U mag deze inhoud delen en bewerken, ook voor commerciële doeleinden, op voorwaarde dat u de auteurs vermeldt, de licentie aangeeft en vermeldt of er wijzigingen zijn aangebracht, en elke bewerking onder dezelfde licentie verspreidt.", "license_authors": "De auteurs van elk artikel worden vermeld via de link naar de bron aan het einde van het artikel: die leidt naar de overgenomen versie, waarvan de geschiedenis alle bijdragers vermeldt.", "license_media": "Afbeeldingen en media behouden hun eigen licenties, vermeld in elk artikel.", "license_documents": "De geïmporteerde documenten ({titles}) zijn niet afkomstig van Wikimedia-projecten en vallen niet onder deze licentie.", "license_unofficial": "Dit boek is geen officiële publicatie van {sites} of van de Wikimedia Foundation.", "license_wikisource": "Teksten van Wikisource zijn grotendeels in het publieke domein; de overige (vertalingen, recente edities) worden gepubliceerd onder de licentie die op hun Wikisource-pagina staat, meestal CC BY-SA 4.0.", "license_wikinews": "Artikelen van Wikinieuws worden gepubliceerd onder de licentie Creative Commons Naamsvermelding (CC BY), in de versie die op hun Wikinieuws-pagina staat.", "toc_error": "fout bij het genereren", "error_page_heading": "Pagina niet opgehaald", "error_page_address": "Adres", "error_page_reason": "Details", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikibooks", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversity", "site_wikiquote": "Wikiquote", "site_wiktionary": "WikiWoordenboek", "site_wikinews": "Wikinieuws"},
    "tr": {"volume": "Cilt {index} / {count}", "introduction": "Giriş", "toc": "İçindekiler", "chapter": "Bölüm", "conclusion": "Sonuç", "license": "Lisans", "no_chapter": "Bölümsüz", "edition": "{date} baskısı", "license_name": "Creative Commons Atıf-AynıLisanslaPaylaş 4.0 Uluslararası (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.tr", "license_intro": "Bu kitapta yer alan {sites} metinleri {license} lisansı altında yayımlanmaktadır:", "license_terms": "Yazarlara atıfta bulunmanız, lisansı ve değişiklik yapılıp yapılmadığını belirtmeniz ve her türlü uyarlamayı aynı lisansla dağıtmanız koşuluyla, bu içeriği ticari amaçlar dahil olmak üzere paylaşmakta ve uyarlamakta özgürsünüz.", "license_authors": "Her maddenin yazarları, maddenin sonundaki kaynak bağlantısıyla belirtilir: bu bağlantı, geçmişi tüm katkıda bulunanları listeleyen çoğaltılmış sürüme götürür.", "license_media": "Görseller ve medya dosyaları, her maddede belirtilen kendi lisanslarını korur.", "license_documents": "İçe aktarılan belgeler ({titles}) Wikimedia projelerinden gelmemektedir ve bu lisans kapsamında değildir.", "license_unofficial": "Bu kitap, {sites} ya da Wikimedia Vakfı tarafından yayımlanmış resmî bir yayın değildir.", "license_wikisource": "Vikikaynak'tan alınan metinlerin çoğu kamu malıdır; diğerleri (çeviriler, yeni baskılar) Vikikaynak sayfalarında belirtilen lisansla, genellikle CC BY-SA 4.0 ile yayımlanır.", "license_wikinews": "Vikihaber'den alınan haberler, Vikihaber sayfalarında belirtilen sürümüyle Creative Commons Atıf (CC BY) lisansı altında yayımlanır.", "toc_error": "oluşturma hatası", "error_page_heading": "Sayfa alınamadı", "error_page_address": "Adres", "error_page_reason": "Ayrıntılar", "list_separator": ", ", "site_wikipedia": "Vikipedi", "site_wikisource": "Vikikaynak", "site_wikibooks": "Vikikitap", "site_wikivoyage": "Vikigezgin", "site_wikiversity": "Vikiversite", "site_wikiquote": "Vikisöz", "site_wiktionary": "Vikisözlük", "site_wikinews": "Vikihaber"},
    "zh": {"volume": "第 {index} 册，共 {count} 册", "introduction": "引言", "toc": "目录", "chapter": "章", "conclusion": "结语", "license": "许可协议", "no_chapter": "未分章", "edition": "{date} 版", "license_name": "知识共享 署名-相同方式共享 4.0 国际 (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hans", "license_intro": "本书收录的来自{sites}的文本依据{license}许可协议发布：", "license_terms": "您可以自由地分享和改编本内容，包括用于商业目的，但须署名作者、注明许可协议并说明是否作了修改，且须以相同的许可协议发布任何改编作品。", "license_authors": "每个条目的作者通过条目末尾的来源链接署名：该链接指向所复制的版本，其历史记录列出了所有贡献者。", "license_media": "图像和媒体文件保留各自的许可协议，详见各条目。", "license_documents": "导入的文档（{titles}）并非来自维基媒体项目，不受本许可协议约束。", "license_unofficial": "本书并非{sites}或维基媒体基金会的官方出版物。", "license_wikisource": "来自维基文库的文本大多属于公有领域；其余文本（译文、近期版本）依据其维基文库页面所注明的许可协议发布，通常为 CC BY-SA 4.0。", "license_wikinews": "来自维基新闻的文章依据知识共享 署名 (CC BY) 许可协议发布，版本以其维基新闻页面所注明的为准。", "toc_error": "生成错误", "error_page_heading": "未能获取页面", "error_page_address": "网址", "error_page_reason": "详细信息", "list_separator": "、", "site_wikipedia": "维基百科", "site_wikisource": "维基文库", "site_wikibooks": "维基教科书", "site_wikivoyage": "维基导游", "site_wikiversity": "维基学院", "site_wikiquote": "维基语录", "site_wiktionary": "维基词典", "site_wikinews": "维基新闻"},
    "ja": {"volume": "第 {index} 巻（全 {count} 巻）", "introduction": "はじめに", "toc": "目次", "chapter": "章", "conclusion": "おわりに", "license": "ライセンス", "no_chapter": "章なし", "edition": "{date} 版", "license_name": "クリエイティブ・コモンズ 表示 - 継承 4.0 国際 (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.ja", "license_intro": "本書に収録された{sites}の本文は、{license} ライセンスの下で公開されています：", "license_terms": "著作者のクレジットを表示し、ライセンスを示し、変更の有無を明記し、改変したものを同じライセンスで頒布することを条件に、商用目的を含め、このコンテンツを自由に共有・改変できます。", "license_authors": "各記事の著者は、記事の末尾にある出典へのリンクによって表示されます。このリンクは複製された版に通じ、その履歴にすべての投稿者が記載されています。", "license_media": "画像やメディアには、各記事に記載されたそれぞれのライセンスが適用されます。", "license_documents": "インポートされた文書（{titles}）はウィキメディアのプロジェクトに由来するものではなく、このライセンスの対象外です。", "license_unofficial": "本書は{sites}またはウィキメディア財団の公式出版物ではありません。", "license_wikisource": "ウィキソースに由来するテキストの多くはパブリックドメインです。その他（翻訳、最近の版）は、各ウィキソースのページに記載されたライセンス（通常は CC BY-SA 4.0）の下で公開されています。", "license_wikinews": "ウィキニュースに由来する記事は、各ウィキニュースのページに記載された版のクリエイティブ・コモンズ 表示 (CC BY) ライセンスの下で公開されています。", "toc_error": "生成エラー", "error_page_heading": "ページを取得できませんでした", "error_page_address": "アドレス", "error_page_reason": "詳細", "list_separator": "、", "site_wikipedia": "ウィキペディア", "site_wikisource": "ウィキソース", "site_wikibooks": "ウィキブックス", "site_wikivoyage": "ウィキボヤージュ", "site_wikiversity": "ウィキバーシティ", "site_wikiquote": "ウィキクォート", "site_wiktionary": "ウィクショナリー", "site_wikinews": "ウィキニュース"},
    "ar": {"volume": "المجلد {index} من {count}", "introduction": "مقدمة", "toc": "جدول المحتويات", "chapter": "الفصل", "conclusion": "خاتمة", "license": "الترخيص", "no_chapter": "بدون فصل", "edition": "طبعة {date}", "license_name": "المشاع الإبداعي نسب المصنف - الترخيص بالمثل 4.0 دولي (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.ar", "license_intro": "النصوص المأخوذة من {sites} والواردة في هذا الكتاب منشورة بموجب ترخيص {license}:", "license_terms": "يحق لك مشاركة هذا المحتوى وتعديله، بما في ذلك للأغراض التجارية، بشرط نسبه إلى مؤلفيه، والإشارة إلى الترخيص وإلى ما إذا كانت قد أُجريت تعديلات، ونشر أي عمل معدَّل بموجب الترخيص نفسه.", "license_authors": "يُنسب كل مقال إلى مؤلفيه عبر رابط المصدر الموجود في نهاية المقال: يقود إلى النسخة المنقولة، التي يسرد سجلها جميع المساهمين.", "license_media": "تحتفظ الصور والوسائط بتراخيصها الخاصة المذكورة في كل مقالة.", "license_documents": "المستندات المستوردة ({titles}) ليست من مشاريع ويكيميديا ولا يشملها هذا الترخيص.", "license_unofficial": "هذا الكتاب ليس منشورًا رسميًا لـ{sites} ولا لمؤسسة ويكيميديا.", "license_wikisource": "معظم النصوص المأخوذة من ويكي مصدر في الملك العام؛ أما الباقي (الترجمات والطبعات الحديثة) فمنشور بموجب الترخيص المذكور في صفحته على ويكي مصدر، وهو عادةً CC BY-SA 4.0.", "license_wikinews": "المقالات المأخوذة من ويكي الأخبار منشورة بموجب ترخيص المشاع الإبداعي نسب المصنف (CC BY)، بالإصدار المذكور في صفحتها على ويكي الأخبار.", "toc_error": "خطأ في الإنشاء", "error_page_heading": "تعذّر جلب الصفحة", "error_page_address": "العنوان", "error_page_reason": "التفاصيل", "list_separator": "، ", "site_wikipedia": "ويكيبيديا", "site_wikisource": "ويكي مصدر", "site_wikibooks": "ويكي الكتب", "site_wikivoyage": "ويكي رحلات", "site_wikiversity": "ويكي الجامعة", "site_wikiquote": "ويكي الاقتباس", "site_wiktionary": "ويكاموس", "site_wikinews": "ويكي الأخبار"},
    "fa": {"volume": "جلد {index} از {count}", "introduction": "مقدمه", "toc": "فهرست مطالب", "chapter": "فصل", "conclusion": "نتیجه‌گیری", "license": "مجوز", "no_chapter": "بدون فصل", "edition": "ویرایش {date}", "license_name": "کریتیو کامنز اختصاص - اشتراک‌گذاری همانند 4.0 بین‌المللی (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.fa", "license_intro": "متن‌های برگرفته از {sites} که در این کتاب آمده است تحت مجوز {license} منتشر شده است:", "license_terms": "شما آزادید این محتوا را، حتی برای مقاصد تجاری، به اشتراک بگذارید و تغییر دهید، به شرط آنکه نام نویسندگان را ذکر کنید، مجوز را ذکر کنید و مشخص کنید که آیا تغییری داده شده است، و هر اثر اقتباسی را تحت همین مجوز منتشر کنید.", "license_authors": "نویسندگان هر مقاله با پیوند منبع در پایان مقاله معرفی می‌شوند: این پیوند به نسخهٔ بازنشرشده می‌رود که تاریخچهٔ آن همهٔ مشارکت‌کنندگان را فهرست می‌کند.", "license_media": "تصاویر و رسانه‌ها مجوزهای خاص خود را دارند که در هر مقاله ذکر شده است.", "license_documents": "اسناد واردشده ({titles}) از پروژه‌های ویکی‌مدیا نیستند و تحت پوشش این مجوز قرار نمی‌گیرند.", "license_unofficial": "این کتاب یک انتشار رسمی {sites} یا بنیاد ویکی‌مدیا نیست.", "license_wikisource": "بیشتر متن‌های برگرفته از ویکی‌نبشته در مالکیت عمومی هستند؛ بقیه (ترجمه‌ها، ویرایش‌های جدید) تحت مجوزی که در صفحه ویکی‌نبشته آن‌ها ذکر شده است، معمولاً CC BY-SA 4.0، منتشر شده‌اند.", "license_wikinews": "مقاله‌های برگرفته از ویکی‌خبر تحت مجوز کریتیو کامنز اختصاص (CC BY)، با نسخه‌ای که در صفحه ویکی‌خبر آن‌ها ذکر شده است، منتشر شده‌اند.", "toc_error": "خطا در تولید", "error_page_heading": "صفحه دریافت نشد", "error_page_address": "نشانی", "error_page_reason": "جزئیات", "list_separator": "، ", "site_wikipedia": "ویکی‌پدیا", "site_wikisource": "ویکی‌نبشته", "site_wikibooks": "ویکی‌کتاب", "site_wikivoyage": "ویکی‌سفر", "site_wikiversity": "ویکی‌دانشگاه", "site_wikiquote": "ویکی‌گفتاورد", "site_wiktionary": "ویکی‌واژه", "site_wikinews": "ویکی‌خبر"},
    "ru": {"volume": "Том {index} из {count}", "introduction": "Введение", "toc": "Содержание", "chapter": "Глава", "conclusion": "Заключение", "license": "Лицензия", "no_chapter": "Без главы", "edition": "Издание от {date}", "license_name": "Creative Commons «Атрибуция — С сохранением условий» 4.0 Международная (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.ru", "license_intro": "Тексты из {sites}, воспроизведённые в этой книге, опубликованы по лицензии {license}:", "license_terms": "Вы можете свободно распространять и изменять этот материал, в том числе в коммерческих целях, при условии, что вы указываете авторов, лицензию и наличие изменений, а также распространяете любую переработку на тех же условиях.", "license_authors": "Авторы каждой статьи указаны ссылкой на её источник в конце статьи: она ведёт к воспроизведённой версии, история которой перечисляет всех участников.", "license_media": "Изображения и медиафайлы сохраняют собственные лицензии, указанные в каждой статье.", "license_documents": "Импортированные документы ({titles}) не относятся к проектам Викимедиа и не подпадают под эту лицензию.", "license_unofficial": "Эта книга не является официальным изданием {sites} или Фонда Викимедиа.", "license_wikisource": "Тексты из Викитеки в большинстве своём находятся в общественном достоянии; остальные (переводы, современные издания) опубликованы по лицензии, указанной на их странице в Викитеке, обычно CC BY-SA 4.0.", "license_wikinews": "Статьи из Викиновостей опубликованы по лицензии Creative Commons «Атрибуция» (CC BY) в версии, указанной на их странице в Викиновостях.", "toc_error": "ошибка создания", "error_page_heading": "Страница не получена", "error_page_address": "Адрес", "error_page_reason": "Подробности", "list_separator": ", ", "site_wikipedia": "Википедия", "site_wikisource": "Викитека", "site_wikibooks": "Викиучебник", "site_wikivoyage": "Викигид", "site_wikiversity": "Викиверситет", "site_wikiquote": "Викицитатник", "site_wiktionary": "Викисловарь", "site_wikinews": "Викиновости"},
    "pl": {"volume": "Tom {index} z {count}", "introduction": "Wstęp", "toc": "Spis treści", "chapter": "Rozdział", "conclusion": "Zakończenie", "license": "Licencja", "no_chapter": "Bez rozdziału", "edition": "Wydanie z {date}", "license_name": "Creative Commons Uznanie autorstwa – Na tych samych warunkach 4.0 Międzynarodowe (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.pl", "license_intro": "Teksty pochodzące z {sites} zamieszczone w tej książce są publikowane na licencji {license}:", "license_terms": "Możesz swobodnie udostępniać i adaptować te treści, również w celach komercyjnych, pod warunkiem że podasz autorów, wskażesz licencję i zaznaczysz, czy wprowadzono zmiany, a każdą adaptację rozpowszechnisz na tej samej licencji.", "license_authors": "Autorzy każdego artykułu są wskazani przez odnośnik do jego źródła umieszczony na końcu artykułu: prowadzi on do odtworzonej wersji, której historia wymienia wszystkich autorów.", "license_media": "Obrazy i multimedia zachowują własne licencje, podane w każdym artykule.", "license_documents": "Zaimportowane dokumenty ({titles}) nie pochodzą z projektów Wikimedia i nie są objęte tą licencją.", "license_unofficial": "Ta książka nie jest oficjalną publikacją {sites} ani Wikimedia Foundation.", "license_wikisource": "Teksty z Wikiźródeł są w większości w domenie publicznej; pozostałe (tłumaczenia, nowsze wydania) są publikowane na licencji podanej na ich stronie w Wikiźródłach, zwykle CC BY-SA 4.0.", "license_wikinews": "Artykuły z Wikinews są publikowane na licencji Creative Commons Uznanie autorstwa (CC BY), w wersji podanej na ich stronie w Wikinews.", "toc_error": "błąd generowania", "error_page_heading": "Nie pobrano strony", "error_page_address": "Adres", "error_page_reason": "Szczegóły", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikiźródła", "site_wikibooks": "Wikibooks", "site_wikivoyage": "Wikipodróże", "site_wikiversity": "Wikiwersytet", "site_wikiquote": "Wikicytaty", "site_wiktionary": "Wikisłownik", "site_wikinews": "Wikinews"},
    "id": {"volume": "Jilid {index} dari {count}", "introduction": "Pendahuluan", "toc": "Daftar isi", "chapter": "Bab", "conclusion": "Penutup", "license": "Lisensi", "no_chapter": "Tanpa bab", "edition": "Edisi {date}", "license_name": "Creative Commons Atribusi-BerbagiSerupa 4.0 Internasional (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.id", "license_intro": "Teks dari {sites} yang dimuat dalam buku ini diterbitkan dengan lisensi {license}:", "license_terms": "Anda bebas membagikan dan mengadaptasi konten ini, termasuk untuk tujuan komersial, asalkan Anda mencantumkan nama penulis, menyebutkan lisensinya dan apakah ada perubahan, serta menyebarkan setiap adaptasi dengan lisensi yang sama.", "license_authors": "Penulis setiap artikel dicantumkan melalui tautan ke sumbernya di akhir artikel: tautan itu menuju versi yang dimuat, yang riwayatnya mencantumkan semua kontributor.", "license_media": "Gambar dan media tetap memakai lisensinya sendiri, yang disebutkan dalam setiap artikel.", "license_documents": "Dokumen yang diimpor ({titles}) tidak berasal dari proyek Wikimedia dan tidak tercakup oleh lisensi ini.", "license_unofficial": "Buku ini bukan terbitan resmi {sites} maupun Wikimedia Foundation.", "license_wikisource": "Teks dari Wikisumber sebagian besar berada dalam domain publik; sisanya (terjemahan, edisi baru) diterbitkan dengan lisensi yang tertera di halaman Wikisumber-nya, biasanya CC BY-SA 4.0.", "license_wikinews": "Artikel dari Wikinews diterbitkan dengan lisensi Creative Commons Atribusi (CC BY), dalam versi yang tertera di halaman Wikinews-nya.", "toc_error": "galat pembuatan", "error_page_heading": "Halaman tidak dapat diambil", "error_page_address": "Alamat", "error_page_reason": "Rincian", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisumber", "site_wikibooks": "Wikibuku", "site_wikivoyage": "Wikiwisata", "site_wikiversity": "Wikiversity", "site_wikiquote": "Wikikutip", "site_wiktionary": "Wikikamus", "site_wikinews": "Wikinews"},
    "cs": {"volume": "Svazek {index} z {count}", "introduction": "Úvod", "toc": "Obsah", "chapter": "Kapitola", "conclusion": "Závěr", "license": "Licence", "no_chapter": "Bez kapitoly", "edition": "Vydání z {date}", "license_name": "Creative Commons Uveďte původ – Zachovejte licenci 4.0 Mezinárodní (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.cs", "license_intro": "Texty z {sites} převzaté do této knihy jsou zveřejněny pod licencí {license}:", "license_terms": "Tento obsah můžete volně sdílet a upravovat, i pro komerční účely, pokud uvedete autory, licenci a to, zda byly provedeny změny, a každou úpravu šíříte pod stejnou licencí.", "license_authors": "Autoři každého článku jsou uvedeni odkazem na jeho zdroj na konci článku: vede k převzaté verzi, jejíž historie uvádí všechny přispěvatele.", "license_media": "Obrázky a média si ponechávají vlastní licence, uvedené v každém článku.", "license_documents": "Importované dokumenty ({titles}) nepocházejí z projektů Wikimedia a tato licence se na ně nevztahuje.", "license_unofficial": "Tato kniha není oficiální publikací {sites} ani nadace Wikimedia Foundation.", "license_wikisource": "Texty z Wikizdrojů jsou většinou volným dílem; ostatní (překlady, novější vydání) jsou zveřejněny pod licencí uvedenou na jejich stránce ve Wikizdrojích, obvykle CC BY-SA 4.0.", "license_wikinews": "Články z Wikizpráv jsou zveřejněny pod licencí Creative Commons Uveďte původ (CC BY), ve verzi uvedené na jejich stránce ve Wikizprávách.", "toc_error": "chyba při generování", "error_page_heading": "Stránku se nepodařilo získat", "error_page_address": "Adresa", "error_page_reason": "Podrobnosti", "list_separator": ", ", "site_wikipedia": "Wikipedie", "site_wikisource": "Wikizdroje", "site_wikibooks": "Wikiknihy", "site_wikivoyage": "Wikicesty", "site_wikiversity": "Wikiverzita", "site_wikiquote": "Wikicitáty", "site_wiktionary": "Wikislovník", "site_wikinews": "Wikizprávy"},
    "ko": {"volume": "제{index}권 (전 {count}권)", "introduction": "머리말", "toc": "목차", "chapter": "장", "conclusion": "맺음말", "license": "라이선스", "no_chapter": "장 없음", "edition": "{date} 판", "license_name": "크리에이티브 커먼즈 저작자표시-동일조건변경허락 4.0 국제 (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.ko", "license_intro": "이 책에 수록된 {sites}의 글은 {license} 라이선스에 따라 공개됩니다:", "license_terms": "저작자를 표시하고, 라이선스와 변경 여부를 밝히고, 변경한 저작물을 같은 라이선스로 배포한다면, 상업적 목적을 포함하여 이 콘텐츠를 자유롭게 공유하고 변경할 수 있습니다.", "license_authors": "각 문서의 저자는 문서 끝에 있는 출처 링크로 표시됩니다. 이 링크는 수록된 판으로 이어지며, 그 역사에 모든 기여자가 나와 있습니다.", "license_media": "그림과 미디어는 각 문서에 표시된 고유한 라이선스를 따릅니다.", "license_documents": "가져온 문서({titles})는 위키미디어 프로젝트에서 온 것이 아니며 이 라이선스의 적용을 받지 않습니다.", "license_unofficial": "이 책은 {sites} 또는 위키미디어 재단의 공식 출판물이 아닙니다.", "license_wikisource": "위키문헌의 글은 대부분 퍼블릭 도메인입니다. 나머지(번역, 최근 판)는 위키문헌 문서에 표시된 라이선스, 보통 CC BY-SA 4.0에 따라 공개됩니다.", "license_wikinews": "위키뉴스의 기사는 위키뉴스 문서에 표시된 판의 크리에이티브 커먼즈 저작자표시(CC BY) 라이선스에 따라 공개됩니다.", "toc_error": "생성 오류", "error_page_heading": "페이지를 가져오지 못했습니다", "error_page_address": "주소", "error_page_reason": "세부 정보", "list_separator": ", ", "site_wikipedia": "위키백과", "site_wikisource": "위키문헌", "site_wikibooks": "위키책", "site_wikivoyage": "위키여행", "site_wikiversity": "위키배움터", "site_wikiquote": "위키인용집", "site_wiktionary": "위키낱말사전", "site_wikinews": "위키뉴스"},
    "vi": {"volume": "Tập {index} / {count}", "introduction": "Lời mở đầu", "toc": "Mục lục", "chapter": "Chương", "conclusion": "Lời kết", "license": "Giấy phép", "no_chapter": "Không có chương", "edition": "Ấn bản ngày {date}", "license_name": "Creative Commons Ghi công – Chia sẻ tương tự 4.0 Quốc tế (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.vi", "license_intro": "Các văn bản từ {sites} được đăng lại trong cuốn sách này được phát hành theo giấy phép {license}:", "license_terms": "Bạn được tự do chia sẻ và phỏng theo nội dung này, kể cả cho mục đích thương mại, với điều kiện ghi công các tác giả, nêu rõ giấy phép và việc có thay đổi hay không, và phân phối mọi bản phỏng theo dưới cùng giấy phép.", "license_authors": "Tác giả của mỗi bài viết được ghi công qua liên kết đến nguồn ở cuối bài: liên kết dẫn đến phiên bản được đăng lại, có lịch sử liệt kê mọi người đóng góp.", "license_media": "Hình ảnh và phương tiện giữ giấy phép riêng của chúng, được ghi trong từng bài viết.", "license_documents": "Các tài liệu được nhập ({titles}) không đến từ các dự án Wikimedia và không thuộc phạm vi giấy phép này.", "license_unofficial": "Cuốn sách này không phải là ấn phẩm chính thức của {sites} hay của Quỹ Wikimedia.", "license_wikisource": "Phần lớn văn bản từ Wikisource thuộc phạm vi công cộng; số còn lại (bản dịch, ấn bản gần đây) được phát hành theo giấy phép ghi trên trang Wikisource của chúng, thường là CC BY-SA 4.0.", "license_wikinews": "Các bài từ Wikinews được phát hành theo giấy phép Creative Commons Ghi công (CC BY), theo phiên bản ghi trên trang Wikinews của chúng.", "toc_error": "lỗi tạo", "error_page_heading": "Không tải được trang", "error_page_address": "Địa chỉ", "error_page_reason": "Chi tiết", "list_separator": ", ", "site_wikipedia": "Wikipedia", "site_wikisource": "Wikisource", "site_wikibooks": "Wikibooks", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversity", "site_wikiquote": "Wikiquote", "site_wiktionary": "Wiktionary", "site_wikinews": "Wikinews"},
    "uk": {"volume": "Том {index} з {count}", "introduction": "Вступ", "toc": "Зміст", "chapter": "Розділ", "conclusion": "Висновок", "license": "Ліцензія", "no_chapter": "Без розділу", "edition": "Видання від {date}", "license_name": "Creative Commons Із зазначенням авторства — Поширення на тих самих умовах 4.0 Міжнародна (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.uk", "license_intro": "Тексти з {sites}, відтворені в цій книзі, опубліковано за ліцензією {license}:", "license_terms": "Ви можете вільно поширювати та адаптувати цей матеріал, зокрема з комерційною метою, за умови, що ви зазначаєте авторів, ліцензію та чи було внесено зміни, а будь-яку адаптацію поширюєте за тією самою ліцензією.", "license_authors": "Авторів кожної статті зазначено посиланням на її джерело наприкінці статті: воно веде до відтвореної версії, історія якої перелічує всіх дописувачів.", "license_media": "Зображення та медіафайли мають власні ліцензії, зазначені в кожній статті.", "license_documents": "Імпортовані документи ({titles}) не походять із проєктів Вікімедіа й не підпадають під цю ліцензію.", "license_unofficial": "Ця книга не є офіційним виданням {sites} або Фонду Вікімедіа.", "license_wikisource": "Тексти з Вікіджерел здебільшого є суспільним надбанням; інші (переклади, нові видання) опубліковано за ліцензією, зазначеною на їхній сторінці у Вікіджерелах, зазвичай CC BY-SA 4.0.", "license_wikinews": "Статті з Вікіновин опубліковано за ліцензією Creative Commons Із зазначенням авторства (CC BY) у версії, зазначеній на їхній сторінці у Вікіновинах.", "toc_error": "помилка створення", "error_page_heading": "Сторінку не отримано", "error_page_address": "Адреса", "error_page_reason": "Подробиці", "list_separator": ", ", "site_wikipedia": "Вікіпедія", "site_wikisource": "Вікіджерела", "site_wikibooks": "Вікіпідручник", "site_wikivoyage": "Вікімандри", "site_wikiversity": "Віківерситет", "site_wikiquote": "Вікіцитати", "site_wiktionary": "Вікісловник", "site_wikinews": "Вікіновини"},
    "hu": {"volume": "{index}. kötet / {count}", "introduction": "Bevezetés", "toc": "Tartalomjegyzék", "chapter": "Fejezet", "conclusion": "Befejezés", "license": "Licenc", "no_chapter": "Fejezet nélkül", "edition": "{date}-i kiadás", "license_name": "Creative Commons Nevezd meg! – Így add tovább! 4.0 Nemzetközi (CC BY-SA 4.0)", "license_url": "https://creativecommons.org/licenses/by-sa/4.0/deed.hu", "license_intro": "A könyvben közölt, {sites} forrásból származó szövegek a(z) {license} licenc alatt jelennek meg:", "license_terms": "Ezt a tartalmat szabadon megoszthatod és átdolgozhatod, akár kereskedelmi célra is, ha feltünteted a szerzőket, megjelölöd a licencet és azt, hogy történt-e változtatás, és minden átdolgozást ugyanezen licenc alatt terjesztesz.", "license_authors": "Az egyes szócikkek szerzőit a cikk végén található, a forrásra mutató hivatkozás tünteti fel: ez a közölt változathoz vezet, amelynek laptörténete minden közreműködőt felsorol.", "license_media": "A képek és médiafájlok megtartják saját licencüket, amelyet minden szócikk feltüntet.", "license_documents": "Az importált dokumentumok ({titles}) nem a Wikimédia projektjeiből származnak, és nem tartoznak e licenc hatálya alá.", "license_unofficial": "Ez a könyv nem a(z) {sites} és nem a Wikimédia Alapítvány hivatalos kiadványa.", "license_wikisource": "A Wikiforrásból származó szövegek többsége közkincs; a többi (fordítások, újabb kiadások) a Wikiforrás-oldalukon feltüntetett licenc alatt jelenik meg, általában CC BY-SA 4.0.", "license_wikinews": "A Wikihírekből származó cikkek a Creative Commons Nevezd meg! (CC BY) licenc alatt jelennek meg, a Wikihírek-oldalukon feltüntetett változatban.", "toc_error": "generálási hiba", "error_page_heading": "Az oldal nem tölthető le", "error_page_address": "Cím", "error_page_reason": "Részletek", "list_separator": ", ", "site_wikipedia": "Wikipédia", "site_wikisource": "Wikiforrás", "site_wikibooks": "Wikikönyvek", "site_wikivoyage": "Wikivoyage", "site_wikiversity": "Wikiversity", "site_wikiquote": "Wikidézet", "site_wiktionary": "Wikiszótár", "site_wikinews": "Wikihírek"},
}
RTL_LANGUAGES = {"ar", "fa"}


def pdf_label(language: str, key: str, **values: str) -> str:
    return PDF_LABELS[language][key].format(**values)


def _html_attrs(language: str) -> str:
    direction = "rtl" if language in RTL_LANGUAGES else "ltr"
    return f'lang="{language}" dir="{direction}"'



# NE PAS modifier sans aligner chapterNumbers dans app.js : un chapitre est d'au plus un niveau de plus que le précédent, et la numérotation compte tous les chapitres, même vides, pour rester la même d'un volume à l'autre.
def chapter_numbers(chapters: list[BookChapter]) -> dict[str, str]:
    counters: list[int] = []
    numbers: dict[str, str] = {}
    for chapter in chapters:
        level = min(chapter.level, len(counters) + 1)
        counters = counters[:level]
        if len(counters) < level:
            counters.append(0)
        counters[-1] += 1
        numbers[chapter.id] = ".".join(map(str, counters))
    return numbers


# NE PAS modifier sans aligner buildOrgSlots dans app.js (groupe sans chapitre en tête si unassigned_first).
# NE PAS omettre un chapitre sans article dont un sous-chapitre en a : il porte le titre de la partie.
def ordered_article_groups(
    project: Project, items: list[BookItem], language: str = "fr"
) -> list[ChapterGroup]:
    by_key = {item.key: item for item in items}
    ordered = [by_key[key] for key in project.article_order if key in by_key]
    used_keys = {item.key for item in ordered}
    ordered.extend(item for item in items if item.key not in used_keys)

    if not project.chapters:
        return [ChapterGroup("", ordered)]
    numbers = chapter_numbers(project.chapters)
    members = [[item for item in ordered if item.key in chapter.article_keys] for chapter in project.chapters]
    assigned = {item.key for chapter_items in members for item in chapter_items}
    groups: list[ChapterGroup] = []
    for index, chapter in enumerate(project.chapters):
        level = numbers[chapter.id].count(".") + 1
        descendants = []
        for later, chapter_items in zip(project.chapters[index + 1:], members[index + 1:]):
            if numbers[later.id].count(".") + 1 <= level:
                break
            descendants.append(chapter_items)
        if members[index] or any(descendants):
            groups.append(ChapterGroup(chapter.title, members[index], chapter, numbers[chapter.id]))
    unassigned = [item for item in ordered if item.key not in assigned]
    if unassigned and project.unassigned_first:
        groups.insert(0, ChapterGroup("", unassigned))
    elif unassigned:
        groups.append(ChapterGroup(pdf_label(language, "no_chapter"), unassigned))
    return groups


def book_slots(groups: list[ChapterGroup]) -> list[tuple[str, int | BookItem]]:
    slots: list[tuple[str, int | BookItem]] = []
    for index, group in enumerate(groups):
        if group.title:
            slots.append(("chapter", index))
        slots.extend(("item", item) for item in group.items)
    return slots


# NE PAS modifier sans aligner tocSlotIndex dans app.js : la position de la TOC doit être la même à l'écran et dans le PDF.
def toc_slot_index(
    project: Project, groups: list[ChapterGroup], slots: list[tuple[str, int | BookItem]]
) -> int | None:
    if not project.table_of_contents:
        return None
    # NE PAS donner de table des matières à un livre d'un seul article ou document : elle n'aurait qu'une ligne.
    if sum(kind == "item" for kind, _ in slots) <= 1:
        return None
    if project.toc_position == "end":
        return len(slots)
    anchor = project.toc_position.removeprefix("before:")
    chapter_titles = {f"chapter:{chapter.id}": chapter.title for chapter in project.chapters}
    for index, (kind, value) in enumerate(slots):
        if kind == "item" and value.key == anchor:
            return index
        if kind == "chapter" and chapter_titles.get(anchor) == groups[value][0]:
            return index
        if kind == "chapter" and anchor == "chapter:" and value == len(groups) - 1 and groups[value][0] not in chapter_titles.values():
            return index
    return 0


def _page_layout(project: Project) -> tuple[float, float, float, float, float, float]:
    page_width, page_height = _PAGE_SIZES.get(
        project.page_format, (project.custom_width_mm, project.custom_height_mm)
    )
    if project.page_format == "custom":
        page_width, page_height = project.custom_width_mm, project.custom_height_mm
    if project.orientation == "landscape":
        page_width, page_height = page_height, page_width
    inner = project.margin_inside_mm + project.margin_binding_mm
    return page_width, page_height, project.margin_top_mm, project.margin_bottom_mm, inner, project.margin_outside_mm


def page_size_mm(project: Project) -> tuple[float, float]:
    width, height, *_ = _page_layout(project)
    return width, height


def build_cover_html(project: Project, language: str = "fr") -> str:
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    book_title = escape(project.book_title or project.name)
    subtitle = f'<p class="subtitle">{escape(project.book_subtitle)}</p>' if project.book_subtitle else ""
    author = f'<p class="author">{escape(project.book_author)}</p>' if project.book_author else ""
    volume_text = (
        pdf_label(language, "volume", index=str(project.volume_index), count=str(project.volume_count))
        if project.volume_index and project.volume_count else ""
    )
    volume = f'<p class="volume">{escape(volume_text)}</p>' if volume_text else ""
    introduction_text = escape(project.introduction).replace("\n", "<br>")
    introduction = (
        f'<section class="opening"><h2>{pdf_label(language, "introduction")}</h2><p>{introduction_text}</p></section>'
        if project.introduction else ""
    )
    description = escape(project.description)
    if project.cover_image and project.cover_page:
        text_css = _image_cover_css(project, [
            (project.book_title or project.name, 36, 17), (project.book_subtitle, 11, 0), (volume_text, 14, 12),
            (project.book_author, 10, 12), (project.description, 11.5, 14),
        ])
    else:
        text_css = COVER_TEXT_CSS[color_text_style(project.cover_color)] if project.cover_color else ""
    cover_logo = _logos_html("cover-logo", project.cover_logo)
    cover = (
        f'<header class="cover"><div class="cover-text"><h1>{book_title}</h1>{subtitle}{volume}{author}<p class="cover-note">{description}</p>{cover_logo}</div></header>'
        if project.cover_page else ""
    )
    return f"""<!doctype html>
    <html {_html_attrs(language)}>
    <head>
    <meta charset="utf-8">
<title>{book_title}</title>
    <style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: {margin_top:g}mm {outer:g}mm {margin_bottom:g}mm {inner:g}mm; }}
@page :left {{ margin-left: {inner:g}mm; margin-right: {outer:g}mm; }}
@page :right {{ margin-left: {outer:g}mm; margin-right: {inner:g}mm; }}
{_color_css(project.cover_color, ':first') if project.cover_page else ""}
{_background_css(project.cover_image, ':first') if project.cover_page else ""}
    body {{ color: #202020; font: 10pt {SERIF_FONTS}; line-height: 1.5; }}
    h1, h2 {{ line-height: 1.2; }}
h1 {{ font-size: 26pt; }}
h2 {{ font-size: 18pt; }}
.cover {{ display: flex; min-height: 65vh; flex-direction: column; justify-content: center; page-break-after: always; color: #202122; font-family: {SANS_FONTS}; }}
.cover h1 {{ margin: 0 0 12pt; padding-bottom: 4pt; border-bottom: 0.75pt solid #a2a9b1; font-size: 28pt; font-weight: normal; }}
.subtitle, .author {{ font-size: 11pt; font-weight: bold; }}
.subtitle {{ margin: 0; }}
.volume {{ margin: 24pt 0 0; font-size: 14pt; font-weight: bold; }}
.author {{ margin: 48pt 0 0; }}
.cover-note {{ margin: 40pt 0 0; font-size: 11pt; line-height: 1.5; }}
.opening {{ page-break-after: always; }}
.cover-logo {{ position: absolute; right: 0; bottom: 0; }}
.cover-logo img {{ width: 25mm; margin-left: 4mm; vertical-align: bottom; }}
{text_css}
.cover h1 {{ font-family: {COVER_FONTS[project.cover_font]}; }}
{_cover_text_color_css(project.cover_text_color)}
    </style>
    </head>
    <body>
{cover}
{introduction}
    </body>
    </html>"""


TOC_LINK_PREFIX = "https://wikipedia2book.invalid/toc/"
# NE PAS laisser la police générique seule : Pango parcourt alors toutes les polices installées (dont les polices CJK de Noto, très lourdes) pour choisir et compléter la police.
# NE PAS placer HanaMinA ni Noto CJK avant le générique : HanaMinB ne couvre que les extensions CJK B et suivantes (caractères rares, 僻字), les caractères chinois et japonais courants restent à Noto CJK, choisi selon la langue de la page.
SERIF_FONTS = '"DejaVu Serif", "HanaMinB", serif'
SANS_FONTS = '"DejaVu Sans", "HanaMinB", sans-serif'
MONO_FONTS = '"DejaVu Sans Mono", "HanaMinB", monospace'
# NE PAS proposer une police absente du Dockerfile et de l'Aptfile : WeasyPrint prendrait une police de repli sans prévenir.
COVER_FONTS = {"serif": SERIF_FONTS, "sans-serif": SANS_FONTS, "monospace": MONO_FONTS}


def _cover_text_color_css(color: str | None) -> str:
    return f".cover, .cover .author, .cover .volume, .cover .cover-note {{ color: {color}; }}" if color else ""


GENERATED_BLOCK_ENTRIES = 100


def toc_link_key(key: str) -> str:
    return TOC_LINK_PREFIX + quote(key, safe="")


def _toc_entries(project: Project, items: list[BookItem], language: str) -> list[tuple[int, ChapterGroup, BookItem | None]]:
    entries: list[tuple[int, ChapterGroup, BookItem | None]] = []
    for index, group in enumerate(ordered_article_groups(project, items, language)):
        if group.title:
            entries.append((index, group, None))
        entries.extend((index, group, item) for item in group.items)
    return entries


def toc_block_count(project: Project, items: list[BookItem], language: str = "fr") -> int:
    return max(1, math.ceil(len(_toc_entries(project, items, language)) / GENERATED_BLOCK_ENTRIES))


def build_toc_html(
    project: Project,
    items: list[BookItem],
    article_pages: dict[str, int] | None = None,
    chapter_pages: list[int | None] | None = None,
    language: str = "fr",
    block: int = 0,
    failed: set[str] = frozenset(),
) -> str:
    article_pages = article_pages or {}
    entries = _toc_entries(project, items, language)
    chapter_pages = chapter_pages or [None] * (max((index for index, _, _ in entries), default=-1) + 1)

    def line(label: str, page: int | None, key: str) -> str:
        page_span = f'<span class="page-no">{page}</span>' if page else ""
        return f'<a class="toc-line" href="{toc_link_key(key)}">{page_span}<span class="toc-title">{label}</span></a>'

    contents: list[str] = []
    open_chapter: int | None = None
    for index, group, item in entries[block * GENERATED_BLOCK_ENTRIES:(block + 1) * GENERATED_BLOCK_ENTRIES]:
        if open_chapter is not None and (item is None or index != open_chapter):
            contents.append("</ol></li>")
            open_chapter = None
        if item is None:
            chapter_page = chapter_pages[index] if index < len(chapter_pages) else None
            label = escape(f"{group.number} {group.title}" if group.number else group.title)
            contents.append(f'<li class="toc-chapter toc-level-{group.level}">{line(label, chapter_page, f"chapter:{index}")}<ol>')
            open_chapter = index
            continue
        if group.title and open_chapter is None:
            contents.append(f'<li class="toc-chapter toc-level-{group.level}"><ol>')
            open_chapter = index
        title = escape(f"{item.title} ({pdf_label(language, 'toc_error')})" if item.key in failed else item.title)
        contents.append(f'<li class="toc-item">{line(title, article_pages.get(item.key), item.key)}</li>')
    if open_chapter is not None:
        contents.append("</ol></li>")

    heading = f"<h2>{pdf_label(language, 'toc')}</h2>" if block == 0 else ""
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    return f"""<!doctype html>
    <html {_html_attrs(language)}>
    <head>
    <meta charset="utf-8">
    <style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: {margin_top:g}mm {outer:g}mm {margin_bottom:g}mm {inner:g}mm; }}
@page :left {{ margin-left: {inner:g}mm; margin-right: {outer:g}mm; }}
@page :right {{ margin-left: {outer:g}mm; margin-right: {inner:g}mm; }}
body {{ color: #202020; font: 10pt {SERIF_FONTS}; line-height: 1.4; }}
nav h2 {{ font-size: 18pt; line-height: 1.2; margin: 0 0 18pt; padding-bottom: 4pt; border-bottom: 0.75pt solid #202020; }}
nav ol {{ list-style: none; margin: 0; padding: 0; }}
nav li {{ display: block; }}
.toc-line {{ display: block; color: inherit; text-decoration: none; padding: 2.5pt 0; }}
.page-no {{ float: right; min-width: 2.5em; margin-left: 12pt; text-align: right; color: #444; }}
.toc-chapter {{ margin-top: 14pt; }}
.toc-chapter > .toc-line {{ font-size: 13pt; font-weight: bold; padding-bottom: 4pt; }}
.toc-chapter > ol {{ padding-left: 16pt; }}
[dir=rtl] .toc-chapter > ol {{ padding-left: 0; padding-right: 16pt; }}
.toc-level-2 {{ margin-left: 16pt; margin-top: 8pt; }}
.toc-level-3 {{ margin-left: 32pt; margin-top: 6pt; }}
[dir=rtl] .toc-level-2 {{ margin-left: 0; margin-right: 16pt; }}
[dir=rtl] .toc-level-3 {{ margin-left: 0; margin-right: 32pt; }}
.toc-level-2 > .toc-line {{ font-size: 11.5pt; }}
.toc-level-3 > .toc-line {{ font-size: 10.5pt; }}
[dir=rtl] .page-no {{ float: left; margin-left: 0; margin-right: 12pt; text-align: left; }}
    </style>
    </head>
    <body>
    <nav>{heading}<ol>{''.join(contents)}</ol></nav>
    </body>
    </html>"""


CHAPTER_TITLE_SIZES = {1: 30, 2: 24, 3: 20}


def build_chapter_page_html(project: Project, title: str, language: str = "fr", number: str = "", description: str = "") -> str:
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    label = escape(f"{pdf_label(language, 'chapter')} {number}" if number else pdf_label(language, "chapter"))
    level = number.count(".") + 1 if number else 1
    note = f'<p class="chapter-note">{escape(description).replace(chr(10), "<br>")}</p>' if description.strip() else ""
    return f"""<!doctype html>
<html {_html_attrs(language)}><head><meta charset="utf-8"><style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: {margin_top:g}mm {outer:g}mm {margin_bottom:g}mm {inner:g}mm; }}
@page :left {{ margin-left: {inner:g}mm; margin-right: {outer:g}mm; }}
@page :right {{ margin-left: {outer:g}mm; margin-right: {inner:g}mm; }}
body {{ color: #202020; font: 11pt {SERIF_FONTS}; }}
main {{ display: flex; min-height: 75vh; flex-direction: column; justify-content: center; }}
.chapter-label {{ color: #167465; font: bold 9pt {SANS_FONTS}; letter-spacing: 1pt; text-transform: uppercase; }}
.chapter-label:lang(ar), .chapter-label:lang(fa) {{ letter-spacing: 0; }}
h1 {{ font-size: {CHAPTER_TITLE_SIZES[level]}pt; }}
.chapter-note {{ margin: 24pt 0 0; font: 11pt {SANS_FONTS}; line-height: 1.5; }}
</style></head><body><main><p class="chapter-label">{label}</p><h1>{escape(title)}</h1>{note}</main></body></html>"""


def build_error_page_html(project: Project, title: str, url: str | None, reason: str, language: str = "fr") -> str:
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    address = f'<p><b>{escape(pdf_label(language, "error_page_address"))}</b><br><a href="{escape(url)}">{escape(url)}</a></p>' if url else ""
    return f"""<!doctype html>
<html {_html_attrs(language)}><head><meta charset="utf-8"><style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: {margin_top:g}mm {outer:g}mm {margin_bottom:g}mm {inner:g}mm; }}
body {{ color: #202020; font: 11pt {SANS_FONTS}; line-height: 1.5; overflow-wrap: anywhere; }}
.heading {{ color: #9b2c2c; font: bold 14pt {SANS_FONTS}; }}
h1 {{ font: 18pt {SERIF_FONTS}; }}
</style></head><body><p class="heading">{escape(pdf_label(language, "error_page_heading"))}</p><h1>{escape(title)}</h1>{address}<p><b>{escape(pdf_label(language, "error_page_reason"))}</b><br>{escape(reason)}</p></body></html>"""


APP_URL = "https://wikipedia2book.toolforge.org/"
SOURCE_URL = "https://github.com/gmoulard/wikipedia2book"
COLOPHON_LOGO = Path(__file__).parent / "static" / "Wikipedia2bookLogoPrintTransparent.png"
COLOPHON_CSS = (
    ".colophon {{ margin-top: 28pt; text-align: center; break-inside: avoid; font: 9pt {fonts}; line-height: 1.6; }}"
    ".colophon img {{ width: 100mm; max-width: 100%; }}"
    ".colophon a {{ color: #36c; text-decoration: none; }}"
)


WIKIPEDIA_LOGO = Path(__file__).parent / "static" / "WikipediaLogo.png"


def _color_css(color: str | None, page: str) -> str:
    return f"@page {page} {{ background-color: {color}; }}" if color else ""


def color_text_style(color: str) -> str:
    red, green, blue = (int(color[index:index + 2], 16) / 255 for index in (1, 3, 5))
    return "light" if 0.2126 * red + 0.7152 * green + 0.0722 * blue < 0.5 else "dark"


# NE PAS remettre le logo Wikipedia2Book sur la couverture ni la dernière page : retiré à la demande de l'utilisateur (1.13.0), seul le logo Wikipédia y est proposé.
def _logos_html(css_class: str, wikipedia: bool) -> str:
    if not wikipedia:
        return ""
    logo = base64.b64encode(WIKIPEDIA_LOGO.read_bytes()).decode("ascii")
    return f'<div class="{css_class}"><img src="data:image/png;base64,{logo}" alt="Wikipedia"></div>'


def _background_css(image: BookImage | None, page: str) -> str:
    if image is None:
        return ""
    # NE PAS retirer « fixed » : sans lui, WeasyPrint dimensionne le fond d'une page sur la zone intérieure aux marges, l'image ne couvre plus toute la feuille.
    return f'@page {page} {{ background: url("data:{image.mime_type};base64,{image.data_base64}") center / cover no-repeat fixed; }}'



BACKGROUND_DPI = 300
BACKGROUND_JPEG_QUALITY = 90
_ROTATED_ORIENTATIONS = {5, 6, 7, 8}


# NE PAS laisser WeasyPrint rendre l'image d'origine : une photo de 5 616 × 3 744 px y prenait 2,0 s sur Toolforge pour une page A4 qui n'en affiche que 2 480 × 3 508, 0,7 s une fois réduite.
def fit_background(image: BookImage, width_mm: float, height_mm: float) -> BookImage:
    if image.data_base64 is None or image.mime_type == "image/svg+xml":
        return image
    target = (round(width_mm / 25.4 * BACKGROUND_DPI), round(height_mm / 25.4 * BACKGROUND_DPI))
    try:
        picture = Image.open(io.BytesIO(base64.b64decode(image.data_base64)), formats=SAFE_IMAGE_FORMATS)
        width, height = picture.size
        rotated = picture.getexif().get(0x0112) in _ROTATED_ORIENTATIONS
        if rotated:
            width, height = height, width
        scale = max(target[0] / width, target[1] / height)
        if scale > 1 or (width, height) == target:
            return image
        needed = (math.ceil(width * scale), math.ceil(height * scale))
        picture.draft("RGB", (needed[1], needed[0]) if rotated else needed)
        picture = ImageOps.exif_transpose(picture)
        scale = max(target[0] / picture.width, target[1] / picture.height)
        visible = (target[0] / scale, target[1] / scale)
        box = ((picture.width - visible[0]) / 2, (picture.height - visible[1]) / 2, (picture.width + visible[0]) / 2, (picture.height + visible[1]) / 2)
        # NE PAS redimensionner toute l'image avant de la recadrer : resize(box=…) ne traite que la partie visible, 70 Mo de mémoire de moins pour une photo de 5 616 × 3 744 px.
        picture = picture.resize(target, Image.LANCZOS, box=box)
        transparent = picture.mode in ("RGBA", "LA") or (picture.mode == "P" and "transparency" in picture.info)
        buffer = io.BytesIO()
        if transparent:
            picture.convert("RGBA").save(buffer, "PNG", optimize=True)
            mime_type = "image/png"
        else:
            picture.convert("RGB").save(buffer, "JPEG", quality=BACKGROUND_JPEG_QUALITY, optimize=True)
            mime_type = "image/jpeg"
    except (OSError, ValueError, binascii.Error, Image.DecompressionBombError):
        return image
    return BookImage(title=image.title, mime_type=mime_type, data_base64=base64.b64encode(buffer.getvalue()).decode("ascii"))


def _line_count(text: str, width_em: float) -> int:
    lines, used = 1, 0.0
    for word in text.split():
        size = sum(1 if unicodedata.east_asian_width(char) in "WF" else 0.8 if char.isupper() else 0.62 for char in word)
        if used and used + 0.35 + size > width_em:
            lines, used = lines + 1, size
        else:
            used += size + (0.35 if used else 0)
        while used > width_em:
            lines, used = lines + 1, used - width_em
    return lines


def _image_cover_css(project: Project, texts: list[tuple[str, float, float]]) -> str:
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    fade = page_height * COVER_FADE_SHARE
    left = min(max(outer, COVER_MIN_PADDING_MM), page_width * COVER_MAX_PADDING_SHARE)
    right = min(max(inner, COVER_MIN_PADDING_MM), page_width * COVER_MAX_PADDING_SHARE)
    bottom = min(max(margin_bottom, COVER_MIN_PADDING_MM), page_height * COVER_MAX_PADDING_SHARE)
    logo_width = min(25.0, page_width / 4)
    padding_bottom = bottom + (logo_width + 3 if project.cover_logo else 0)
    width = (page_width - left - right) * PT_PER_MM
    available = (page_height - padding_bottom - COVER_MIN_PADDING_MM) * PT_PER_MM

    def height(scale: float) -> float:
        return sum(
            space * scale + _line_count(text, width / (size * scale)) * size * scale * 1.5
            for text, size, space in texts if text
        )

    scale = 1.0
    while scale > COVER_MIN_SCALE and height(scale) > available:
        scale -= 0.02
    title, subtitle, volume, author, note = (size * scale for _, size, _ in texts)
    shade = "255, 255, 255" if project.cover_text_color and color_text_style(project.cover_text_color) == "light" else "0, 0, 0"
    note_width = "80%" if scale == 1 else "100%"
    # NE PAS donner de hauteur au bloc de texte : ancré en bas, il grandit avec le texte et le dégradé le couvre toujours en entier.
    return f"""@page :first {{ margin-left: {outer:g}mm; margin-right: {inner:g}mm; }}
.cover {{ display: block; }}
.cover-text {{ position: absolute; left: {-outer:g}mm; right: {-inner:g}mm; bottom: {-margin_bottom:g}mm; padding: {fade:g}mm {right:g}mm {padding_bottom:g}mm {left:g}mm; background: linear-gradient(to bottom, rgba({shade}, 0), rgba({shade}, 0.75) {fade:g}mm, rgba({shade}, 0.9)); overflow-wrap: anywhere; }}
{COVER_TEXT_CSS["light"]}
.cover h1 {{ margin: 0 0 {10 * scale:g}pt; padding-bottom: {6 * scale:g}pt; font-size: {title:g}pt; line-height: 1.2; }}
.cover .subtitle {{ font-size: {subtitle:g}pt; }}
.cover .volume {{ margin: {12 * scale:g}pt 0 0; font-size: {volume:g}pt; }}
.cover .author {{ margin: {12 * scale:g}pt 0 0; font-size: {author:g}pt; font-weight: normal; }}
.cover .cover-note {{ max-width: {note_width}; margin: {14 * scale:g}pt 0 0; font-size: {note:g}pt; }}
.cover-logo {{ right: {right:g}mm; bottom: {bottom:g}mm; }}
.cover-logo img {{ width: {logo_width:g}mm; }}"""


PT_PER_MM = 72 / 25.4
COVER_FADE_SHARE = 0.17
COVER_MAX_PADDING_SHARE = 0.12
COVER_MIN_PADDING_MM = 4
COVER_MIN_SCALE = 0.1
COVER_TEXT_CSS = {
    "dark": "",
    "light": ".cover, .cover .author, .cover .volume, .cover .cover-note { color: #fff; }",
}


def _colophon_html(language: str) -> str:
    logo = base64.b64encode(COLOPHON_LOGO.read_bytes()).decode("ascii")
    edition = escape(pdf_label(language, "edition", date=date.today().strftime("%d/%m/%Y")))
    return (
        f'<footer class="colophon"><a href="{APP_URL}"><img src="data:image/png;base64,{logo}" alt="Wikipedia2Book"></a>'
        f'<p class="edition">{edition}</p>'
        f'<p><a href="{APP_URL}">{APP_URL}</a><br><a href="{SOURCE_URL}">{SOURCE_URL}</a></p></footer>'
    )


def has_back_cover(project: Project) -> bool:
    return project.back_cover_page and bool(project.back_image or project.back_color or project.back_logo)


def has_cover(project: Project) -> bool:
    return project.cover_page or bool(project.introduction)


def build_back_cover_html(project: Project) -> str:
    page_width, page_height, *_ = _page_layout(project)
    logo_width = min(25.0, page_width / 4)
    logo_margin = min(15.0, page_width / 10)
    logo = _logos_html("back-logo", project.back_logo)
    return f"""<!doctype html>
<html><head><meta charset="utf-8"><style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: 0; }}
{_color_css(project.back_color, "")}
{_background_css(project.back_image, "")}
body {{ margin: 0; }}
.back-logo {{ position: absolute; right: {logo_margin:g}mm; bottom: {logo_margin:g}mm; }}
.back-logo img {{ width: {logo_width:g}mm; margin-left: 4mm; vertical-align: bottom; }}
</style></head><body><div>{logo}</div></body></html>"""


def build_conclusion_page_html(project: Project, language: str = "fr") -> str:
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    conclusion = escape(project.conclusion).replace("\n", "<br>")
    return f"""<!doctype html>
<html {_html_attrs(language)}><head><meta charset="utf-8"><style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: {margin_top:g}mm {outer:g}mm {margin_bottom:g}mm {inner:g}mm; }}
@page :left {{ margin-left: {inner:g}mm; margin-right: {outer:g}mm; }}
@page :right {{ margin-left: {outer:g}mm; margin-right: {inner:g}mm; }}
body {{ color: #202020; font: 11pt {SERIF_FONTS}; line-height: 1.6; }}
h1 {{ font-size: 22pt; }}
</style></head><body><h1>{pdf_label(language, 'conclusion')}</h1><p>{conclusion}</p></body></html>"""


def _site_names(language: str, sites: list[str]) -> str:
    return pdf_label(language, "list_separator").join(pdf_label(language, f"site_{site}") for site in sites)


def _license_articles(project: Project, items: list[BookItem], language: str) -> tuple[list[Article], list[UploadedDocument]]:
    groups = ordered_article_groups(project, items, language)
    ordered = list({item.key: item for group in groups for item in group.items}.values())
    return (
        [item for item in ordered if isinstance(item, Article)],
        [item for item in ordered if isinstance(item, UploadedDocument)],
    )


# NE PAS remettre la liste des articles avec leurs adresses (« Sources et auteurs ») : chaque PDF d'article se termine déjà par le lien vers la version reproduite, qui crédite ses auteurs, et cette liste pesait plusieurs pages et autant de rendus WeasyPrint sur un gros livre.
def build_license_page_html(project: Project, items: list[BookItem], language: str = "fr") -> str:
    page_width, page_height, margin_top, margin_bottom, inner, outer = _page_layout(project)
    articles, documents = _license_articles(project, items, language)
    present = [site for site in get_args(Site) if any(article.site == site for article in articles)] or ["wikipedia"]
    share_alike = [site for site in present if site not in ("wikisource", "wikinews")]
    notes = "".join(f"<p>{escape(pdf_label(language, f'license_{site}'))}</p>" for site in ("wikisource", "wikinews") if site in present)
    documents_note = (
        f"<p>{escape(pdf_label(language, 'license_documents', titles=', '.join(document.title for document in documents)))}</p>"
        if documents else ""
    )
    license_name = f'<span class="license-name">{escape(pdf_label(language, "license_name"))}</span>'
    intro_template = PDF_LABELS[language]["license_intro"].replace("{sites}", _site_names(language, share_alike))
    intro = license_name.join(escape(part) for part in intro_template.split("{license}"))
    share_alike_license = (
        f"<p>{intro} <span class='url'>{pdf_label(language, 'license_url')}</span></p>"
        f"<p>{escape(pdf_label(language, 'license_terms'))}</p>"
        if share_alike else ""
    )
    header = (
        f"<h1>{pdf_label(language, 'license')}</h1>\n{share_alike_license}\n{notes}\n"
        f"<p>{escape(pdf_label(language, 'license_authors'))}</p>\n"
        f"<p>{escape(pdf_label(language, 'license_media'))}</p>\n{documents_note}\n"
        f"<p>{escape(pdf_label(language, 'license_unofficial', sites=_site_names(language, present)))}</p>"
    )
    return f"""<!doctype html>
<html {_html_attrs(language)}><head><meta charset="utf-8"><style>
@page {{ size: {page_width:g}mm {page_height:g}mm; margin: {margin_top:g}mm {outer:g}mm {margin_bottom:g}mm {inner:g}mm; }}
@page :left {{ margin-left: {inner:g}mm; margin-right: {outer:g}mm; }}
@page :right {{ margin-left: {outer:g}mm; margin-right: {inner:g}mm; }}
body {{ color: #202020; font: 10pt {SERIF_FONTS}; line-height: 1.5; }}
h1 {{ font-size: 22pt; }}
.license-name {{ font-weight: bold; }}
.url {{ direction: ltr; unicode-bidi: embed; }}
{COLOPHON_CSS.format(fonts=SANS_FONTS)}
</style></head><body>
{header}
{_colophon_html(language)}
</body></html>"""
