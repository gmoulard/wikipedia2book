/*
  This file is part of Wikipedia2Book
  <https://github.com/gmoulard/wikipedia2book>.
  Copyright (c) 2026 Guillaume Moulard.

  This program is free software: you can redistribute it and/or modify
  it under the terms of the GNU Affero General Public License as published
  by the Free Software Foundation, version 3.

  This program is distributed in the hope that it will be useful,
  but WITHOUT ANY WARRANTY; without even the implied warranty of
  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
  GNU Affero General Public License for more details.

  You should have received a copy of the GNU Affero General Public License
  along with this program.  If not, see <https://www.gnu.org/licenses/>.
*/

function finish(title, text) {
  hidePdfWait();
  $('#pdfProgressRetry').hidden = true;
  $('#pdfProgressStep').textContent = title;
  $('#pdfProgressLabel').textContent = text;
}

async function generateFromAddress() {
  const language = new URLSearchParams(window.location.search).get('language');
  if (SUPPORTED_LANGUAGES.includes(language)) state_i18n.lang = language;
  applyTranslations();
  const path = `${window.location.pathname}${window.location.search || '?'}&progress=1`;
  try {
    const { blob, name } = await generatePdf(() => request(path, { cache: 'no-store', headers: { 'X-Wikipedia2Book-Client': clientToken() } }));
    const address = URL.createObjectURL(blob);
    const missing = [...missingPages.values()];
    document.title = name;
    finish(t('export.ready'), missing.length ? t('export.readyWithoutMissing', { count: missing.length, titles: missing.join(', ') }) : name);
    $('#pdfSave').href = address;
    $('#pdfSave').download = name;
    $('#pdfOpen').href = address;
    $('#pdfOpen').hidden = !navigator.pdfViewerEnabled || window.matchMedia('(pointer: coarse)').matches;
    $('#pdfActions').hidden = false;
    $('#pdfSave').click();
  } catch (error) {
    finish(t('export.error'), error.message);
  }
}

window.addEventListener('DOMContentLoaded', generateFromAddress);
