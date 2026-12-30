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

async function fillFooter(read) {
  const dot = document.getElementById('connectionDot');
  const status = document.getElementById('connectionStatus');
  let healthError = null;
  try {
    await read('/health');
    dot.classList.add('online');
    status.dataset.i18n = 'footer.apiConnected';
  } catch (error) {
    healthError = error;
    dot.classList.add('offline');
    status.dataset.i18n = 'footer.apiUnavailable';
  }
  status.textContent = t(status.dataset.i18n);
  try {
    const v = await read('/api/version');
    const date = v.date ? v.date.slice(0, 10) : '';
    const parts = [v.version, v.short, date, v.author].filter(Boolean);
    const version = document.getElementById('appVersion');
    version.textContent = `v\u00a0${parts.join('\u00a0\u00b7\u00a0')}`;
    version.title = v.commit;
    return { healthError, articleLimit: v.article_limit ?? null };
  } catch (error) {
    console.error('Version', error);
    return { healthError, articleLimit: null };
  }
}
