# Privacy policy

<!-- {% raw %} -->

Last updated: 27 December 2026.

This policy covers the website https://wikipedia2book.toolforge.org/ and the Android and iOS applications "Wikipedia2Book" (`org.toolforge.wikipedia2book`), which open the same website. Wikipedia2Book is free software (AGPL-3.0 license), with no account, no ads, and no audience measurement or tracker. It is not a service of the Wikimedia Foundation.

## What the application keeps on your device

- The book you are working on only exists in the open page: it is gone when you close it, unless you save it yourself with "Save" (JSON file on your device).
- The browser's local storage keeps the interface language you chose and a random identifier, used only to limit the number of generations per device (abuse protection).
- The generated PDF is downloaded to your device; the server keeps no copy of it.

## What the server receives and how long it keeps it

The server has no database. To build a book, it receives its description (page titles, texts you typed, imported images or documents) and downloads the pages from Wikimedia or from the addresses you gave.

- **Generation files**: the downloaded PDFs and the final book are written to a temporary folder, deleted as soon as the generation ends, fails or is abandoned.
- **Diagnostic log**: to understand a failure, the server keeps in memory the latest generations (at most 1,000): stages, durations, memory used, downloaded addresses and the description of the requested book, without the content of imported files. On Toolforge, a copy is written to the service's disk and erased after 30 days; the downloaded addresses and the book description never go out to the platform's logs. Only the service administrators can read it. The in-memory copy disappears when the server restarts, which happens at least with every new version.
- **AI assistant and book links**: an AI assistant connected to the server (address `/mcp`) sends it the description of the book and receives a link that holds all of it. The server keeps neither of them and does not write the content of the link to its logs. Anyone who has the link can read this content and generate the book.
- **Statistics**: a count of requests per hour (48 hours, no IP address or requested page) and, for each generation, technical data with no title, address or identifying data (stages, duration, size, result, pages per language, from the address of the downloaded pages). This data is also added up into totals (requests per hour and per day, generations per hour and per day and per result, pages per language, generations per interface language, number of addresses per type of site and per language, without the addresses; for each finished book, its number of pages and articles, its format and the features used, as yes or no, with no title or text; for the AI assistant server, the number of calls of each tool per hour, without their content) published in the [project repository](https://github.com/gmoulard/wikipedia2book/tree/main/docs) and on the statistics page; these totals cannot be traced back to anyone.
- **IP address**: never recorded in clear. To limit abuse, the server keeps, at most one minute after your last generation, an irreversible fingerprint of your address and of the device identifier, computed with a random key changed at every start.

None of this data is sold, shared, or used for advertising or profiling.

## Third-party services

- **Wikimedia**: the server requests pages and their PDFs from Wikimedia sites (Wikipedia, Wikisource, etc.); for a file page, your browser queries the wiki's API directly, and the home page shows three photos that your browser loads from Wikimedia Commons. These sites apply the [Wikimedia Foundation privacy policy](https://foundation.wikimedia.org/wiki/Policy:Privacy_policy).
- **Hosting**: the service is hosted by Wikimedia Cloud Services (Toolforge), whose infrastructure may log connections under its [terms of use](https://foundation.wikimedia.org/wiki/Policy:Wikimedia_Cloud_Services_terms_of_use).
- **Addresses you give**: an image, a PDF or a web page given by its address is downloaded by the server from the site concerned.
- **Android application**: it shows the website in Chrome (or the default browser), which applies its own policy. It asks for no special permission and collects nothing itself.
- **iOS application**: it shows the website in an iOS web view (WebKit). It only uses the camera, your photos or your files when you choose to import an image or a document, and collects nothing itself; the PDF and the saved book stay on your device.

## Your rights

The service does not know who you are and keeps nothing that could identify you: there is no account to delete. The temporary data described above is erased on its own. For any question: [open an issue on GitHub](https://github.com/gmoulard/wikipedia2book/issues).

## Children

The service asks for no personal data and is not specifically aimed at children.

## Changes

Any change to this policy is published on this page, with its date; the history is visible in the [project repository](https://github.com/gmoulard/wikipedia2book/commits/main/docs/privacy.md).

<!-- {% endraw %} -->
