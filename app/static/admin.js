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

const ADMIN_REFRESH_MS = 30000;
const ADMIN_ERRORS = {
  denied: 'admin.errorDenied',
  state: 'admin.errorState',
  oauth: 'admin.errorOauth',
  forbidden: 'admin.errorForbidden',
  not_configured: 'admin.notConfigured',
  too_many: 'admin.errorTooMany',
};
const ADMIN_STATUSES = ['done', 'error', 'aborted', 'running'];
let adminTimer = null;

function adminById(id) { return document.getElementById(id); }

function formatNumber(value, options = {}) {
  return value == null ? '—' : new Intl.NumberFormat(state_i18n.lang, options).format(value);
}

function formatSeconds(value) {
  return formatNumber(value, { style: 'unit', unit: 'second', maximumFractionDigits: 1 });
}

function formatBytes(value) {
  if (value == null) return '—';
  if (value >= 1e9) return formatNumber(value / 1e9, { style: 'unit', unit: 'gigabyte', maximumFractionDigits: 2 });
  return formatNumber(value / 1e6, { style: 'unit', unit: 'megabyte', maximumFractionDigits: 1 });
}

function formatTime(iso) {
  if (!iso) return '—';
  const date = new Date(iso);
  return Number.isNaN(date.getTime()) ? iso : date.toLocaleString(state_i18n.lang, { dateStyle: 'short', timeStyle: 'medium' });
}

function statusLabel(status) {
  return ADMIN_STATUSES.includes(status) ? t(`admin.status_${status}`) : status;
}

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (text != null) node.textContent = String(text);
  if (className) node.className = className;
  return node;
}

function fillTiles(id, entries) {
  adminById(id).replaceChildren(...entries.map(([key, value]) => {
    const tile = element('div');
    tile.append(element('dt', t(key)), element('dd', value));
    return tile;
  }));
}

const SVG_NS = 'http://www.w3.org/2000/svg';

function svgNode(tag, attributes = {}, text = null) {
  const node = document.createElementNS(SVG_NS, tag);
  Object.entries(attributes).forEach(([name, value]) => node.setAttribute(name, String(value)));
  if (text != null) node.textContent = String(text);
  return node;
}

// Plus petit « beau » maximum (1, 2, 5 × 10^n) au-dessus de la valeur, pour graduer un axe.
function niceMax(value) {
  if (value <= 0) return 1;
  const power = 10 ** Math.floor(Math.log10(value));
  const ratio = value / power;
  return (ratio <= 1 ? 1 : ratio <= 2 ? 2 : ratio <= 5 ? 5 : 10) * power;
}

// Diagramme en barres d'une seule série (bleu = requêtes, vert = PDF générés) ; « points » : [{ label, short, value }].
function drawBarChart(id, points, seriesClass, seriesLabel) {
  const box = adminById(id);
  const width = 720;
  const height = 220;
  const left = 52;
  const right = 12;
  const top = 12;
  const bottom = 34;
  const plotWidth = width - left - right;
  const plotHeight = height - top - bottom;
  const max = niceMax(Math.max(0, ...points.map((point) => point.value)));
  const band = plotWidth / Math.max(points.length, 1);
  const step = Math.max(1, Math.ceil(points.length / 12));
  const total = points.reduce((sum, point) => sum + point.value, 0);

  const svg = svgNode('svg', { viewBox: `0 0 ${width} ${height}`, class: 'admin-chart-svg', role: 'img', 'aria-label': `${seriesLabel} — ${formatNumber(total)}` });
  for (let line = 0; line <= 4; line += 1) {
    const y = top + (plotHeight * line) / 4;
    svg.append(svgNode('line', { x1: left, x2: width - right, y1: y, y2: y, class: 'chart-grid' }));
    svg.append(svgNode('text', { x: left - 6, y: y + 4, class: 'chart-axis', 'text-anchor': 'end' }, formatNumber(max * (1 - line / 4))));
  }
  points.forEach((point, index) => {
    const barHeight = plotHeight * (point.value / max);
    const centre = left + band * (index + 0.5);
    const bar = svgNode('rect', { x: centre - band * 0.35, y: top + plotHeight - barHeight, width: band * 0.7, height: barHeight, class: seriesClass });
    bar.append(svgNode('title', {}, `${point.label} · ${seriesLabel} ${formatNumber(point.value)}`));
    svg.append(bar);
    if ((points.length - 1 - index) % step === 0) {
      svg.append(svgNode('text', { x: centre, y: height - 12, class: 'chart-axis', 'text-anchor': 'middle' }, point.short));
    }
  });
  box.replaceChildren(svg);
}

function drawUsageCharts(usage) {
  const series = (entries, labelKey, shortStart, key) => entries.map((entry) => ({ label: entry[labelKey], short: entry[labelKey].slice(shortStart), value: entry[key] }));
  const daily = usage.daily || [];
  const monthly = usage.monthly || [];
  drawBarChart('adminDailyHits', series(daily, 'day', 5, 'hits'), 'chart-hits', t('admin.chartHits'));
  drawBarChart('adminDailyPdfs', series(daily, 'day', 5, 'pdfs'), 'chart-pdfs', t('admin.chartPdfs'));
  drawBarChart('adminMonthlyHits', series(monthly, 'month', 2, 'hits'), 'chart-hits', t('admin.chartHits'));
  drawBarChart('adminMonthlyPdfs', series(monthly, 'month', 2, 'pdfs'), 'chart-pdfs', t('admin.chartPdfs'));
}

function fillTable(id, headers, rows, numeric = []) {
  const head = element('thead');
  const headRow = element('tr');
  headers.forEach((header) => headRow.append(element('th', header)));
  head.append(headRow);
  const body = element('tbody');
  rows.forEach((cells) => {
    const row = element('tr');
    cells.forEach((cell, index) => {
      const content = typeof cell === 'object' && cell !== null ? cell : { text: cell };
      const td = element('td', null, numeric.includes(index) ? 'number' : null);
      if (content.href) {
        const link = element('a', content.text);
        link.href = content.href;
        if (content.external) {
          link.target = '_blank';
          link.rel = 'noopener noreferrer';
        }
        td.append(link);
      } else {
        td.textContent = content.text ?? '';
      }
      if (content.className) td.classList.add(content.className);
      row.append(td);
    });
    body.append(row);
  });
  adminById(id).replaceChildren(head, body);
}

function renderSummary(data) {
  const server = data.server;
  const memory = server.memory || {};
  const gates = [server.memory_gate, server.disk_gate, server.generation_gate].map((gate) => gate?.waiting_stages ?? '—');
  fillTiles('adminServer', [
    ['admin.version', `${data.version.version} · ${data.version.short || '—'}`],
    ['admin.started', formatTime(server.started)],
    ['admin.inProgress', formatNumber(server.generations_in_progress)],
    ['admin.memory', `${formatBytes(memory.used_bytes)} / ${formatBytes(memory.limit_bytes)} (${memory.used_percent == null ? '—' : formatNumber(memory.used_percent / 100, { style: 'percent', maximumFractionDigits: 1 })})`],
    ['admin.processMemory', formatBytes(memory.process_rss_bytes)],
    ['admin.disk', formatBytes(server.temporary?.free_bytes)],
    ['admin.waiting', gates.join(' / ')],
  ]);

  const system = data.system || {};
  fillTiles('adminSystem', [
    ['admin.host', system.host || '—'],
    ['admin.platform', system.platform || '—'],
    ['admin.os', system.os || '—'],
    ['admin.python', system.python || '—'],
    ['admin.uptime', formatDuration(system.uptime_s)],
    ['admin.cpus', `${formatNumber(system.cpu_count)} (${system.cpu_limit == null ? '—' : formatNumber(system.cpu_limit)})`],
    ['admin.load', system.load_average ? system.load_average.map((value) => formatNumber(value)).join(' / ') : '—'],
    ['admin.processCpu', formatSeconds(system.process_cpu_s)],
    ['admin.threads', formatNumber(system.threads)],
    ['admin.openFiles', formatNumber(system.open_files)],
    ['admin.processes', `${formatNumber(system.processes)} / ${formatNumber(system.processes_limit)}`],
    ['admin.oomKills', formatNumber(system.oom_kills)],
    ['admin.workers', formatNumber(system.worker_processes)],
  ]);
  fillTable('adminLibraries', [t('admin.library'), t('admin.version')], Object.entries(system.libraries || {}).map(([name, version]) => [name, version || '—']));

  const usage = data.usage;
  const counts = ADMIN_STATUSES.filter((status) => usage.generations[status]).map((status) => `${statusLabel(status)} ${formatNumber(usage.generations[status])}`);
  fillTiles('adminUsage', [
    ['admin.hits24', formatNumber(usage.hits_24h)],
    ['admin.hits48', formatNumber(usage.hits_48h)],
    ['admin.generations', counts.join(' · ') || '0'],
    ['admin.items', `${formatNumber(usage.articles)} / ${formatNumber(usage.documents)}`],
  ]);

  const perf = data.performance;
  fillTiles('adminPerformance', [
    ['admin.median', formatSeconds(perf.median_s)],
    ['admin.p90', formatSeconds(perf.p90_s)],
    ['admin.max', formatSeconds(perf.max_s)],
    ['admin.perArticle', formatSeconds(perf.median_s_per_article)],
    ['admin.size', formatBytes(perf.median_size_bytes)],
    ['admin.peak', formatBytes(perf.max_peak_rss_bytes)],
    ['admin.waited', formatSeconds(perf.waited_s)],
  ]);

  const limits = server.request_limits || {};
  const settings = data.settings;
  fillTable('adminLimits', [t('admin.limit'), t('admin.value')], [
    ['article_limit', formatNumber(settings.article_limit)],
    ['downloads', formatNumber(settings.downloads)],
    ['client_concurrent', formatNumber(limits.client_concurrent)],
    ['client_per_minute', formatNumber(limits.client_per_minute)],
    ['total_concurrent', formatNumber(limits.total_concurrent)],
    ['total_per_minute', formatNumber(limits.total_per_minute)],
    ['waiting_limit', formatNumber(limits.waiting_limit)],
    ['memory_ratio', formatNumber(settings.memory_ratio)],
    ['disk_ratio', formatNumber(settings.disk_ratio)],
    ['generations_ratio', formatNumber(settings.generations_ratio)],
  ], [1]);

  const alerts = Object.entries(server.alerts || {});
  fillTable('adminAlerts', [t('admin.alerts'), t('admin.alertCount'), t('admin.alertLast')],
    alerts.length ? alerts.map(([kind, entry]) => [{ text: kind, className: 'admin-status-error' }, formatNumber(entry.count), formatTime(entry.last)]) : [[t('admin.alertsNone'), '', '']],
    [1]);

  fillTable('adminRecent', [t('admin.colJournal'), t('admin.colStarted'), t('admin.colStatus'), t('admin.colDuration'), t('admin.colArticles'), t('admin.colSize'), t('admin.colWaited'), t('admin.colPeak'), t('admin.version')],
    data.recent.map((row) => [
      { text: `#${row.id}`, href: `/admin/generation?id=${encodeURIComponent(row.uid || row.id)}` },
      formatTime(row.started),
      { text: statusLabel(row.status), className: `admin-status-${row.status}` },
      formatSeconds(row.duration_s),
      row.documents ? `${formatNumber(row.articles)} + ${formatNumber(row.documents)}` : formatNumber(row.articles),
      formatBytes(row.size_bytes),
      row.waited_s ? formatSeconds(row.waited_s) : '—',
      formatBytes(row.peak_rss_bytes),
      row.version || '—',
    ]),
    [3, 4, 5, 6, 7]);

  const refused = data.refused_urls || [];
  fillTable('adminRefused', [t('admin.alertLast'), t('admin.colUrl'), t('admin.colTimes'), t('admin.colCode'), t('admin.colReason')],
    refused.length ? refused.map((entry) => [formatTime(entry.last), entry.url, formatNumber(entry.count), String(entry.status), entry.reason]) : [[t('admin.noRefused'), '', '', '', '']],
    [2]);

  fillTable('adminHours', [t('admin.colHour'), t('admin.colCount')],
    Object.entries(usage.hours).reverse().map(([hour, count]) => [hour.replace('T', ' ') + ':00', formatNumber(count)]),
    [1]);

  drawUsageCharts(usage);

  adminById('adminUpdated').textContent = t('admin.updated', { time: new Date().toLocaleTimeString(state_i18n.lang) });
}

function showMessage(text) {
  const message = adminById('adminMessage');
  message.hidden = !text;
  message.textContent = text || '';
}

function showLogin(configured) {
  clearInterval(adminTimer);
  adminById('adminBoard').hidden = true;
  adminById('adminLogout').hidden = true;
  adminById('adminUser').textContent = '';
  adminById('adminLogin').hidden = false;
  adminById('adminLoginButton').hidden = !configured;
  if (!configured) showMessage(t('admin.notConfigured'));
}

async function loadSummary() {
  let response;
  try {
    response = await fetch('/admin/api/summary', { cache: 'no-store', credentials: 'same-origin' });
  } catch (error) {
    showMessage(t('admin.loadFailed', { error: error.message }));
    return;
  }
  if (response.status === 401) {
    showLogin(true);
    return;
  }
  if (!response.ok) {
    showMessage(t('admin.loadFailed', { error: `HTTP ${response.status}` }));
    return;
  }
  showMessage('');
  renderSummary(await response.json());
}

async function startAdmin() {
  applyTranslations();
  const params = new URLSearchParams(window.location.search);
  const error = params.get('error');
  if (error) {
    showMessage(t(ADMIN_ERRORS[error] || 'admin.errorOauth'));
    window.history.replaceState(null, '', '/admin');
  }
  let session;
  try {
    session = await (await fetch('/admin/api/session', { cache: 'no-store', credentials: 'same-origin' })).json();
  } catch (failure) {
    showMessage(t('admin.loadFailed', { error: failure.message }));
    return;
  }
  if (!session.user) {
    showLogin(session.configured);
    return;
  }
  adminById('adminLogin').hidden = true;
  adminById('adminBoard').hidden = false;
  adminById('adminLogout').hidden = false;
  adminById('adminUser').textContent = t('admin.signedIn', { user: session.user });
  await loadSummary();
  adminTimer = setInterval(loadSummary, ADMIN_REFRESH_MS);
}

const STAGE_FIELDS = new Set(['at_s', 'stage', 'process', 'container_bytes', 'rss_bytes', 'peak_rss_bytes', 'server_rss_bytes', 'url']);

function formatDuration(seconds) {
  if (seconds == null) return '—';
  const hours = Math.floor(seconds / 3600);
  const minutes = Math.floor((seconds % 3600) / 60);
  const parts = [];
  if (hours) parts.push(formatNumber(hours, { style: 'unit', unit: 'hour' }));
  parts.push(formatNumber(minutes, { style: 'unit', unit: 'minute' }));
  return parts.join(' ');
}

function yesNo(value) {
  return value == null ? '—' : t(value ? 'admin.yes' : 'admin.no');
}

function stageDetails(stage) {
  return Object.entries(stage)
    .filter(([key, value]) => !STAGE_FIELDS.has(key) && value != null)
    .map(([key, value]) => `${key}=${typeof value === 'number' && key.endsWith('_bytes') ? formatBytes(value) : value}`)
    .join(' · ');
}

function renderGeneration(entry) {
  const generation = entry.generation;
  document.title = `Wikipedia2Book · ${t('admin.generationTitle', { id: generation.id })}`;
  adminById('generationTitle').textContent = t('admin.generationTitle', { id: generation.id });
  adminById('generationStatus').textContent = `${statusLabel(generation.status)} · ${formatSeconds(generation.duration_s)} · ${formatTime(generation.started)}`;
  fillTiles('generationSummary', [
    ['admin.colStatus', statusLabel(generation.status)],
    ['admin.colStarted', formatTime(generation.started)],
    ['admin.colDuration', formatSeconds(generation.duration_s)],
    ['admin.colSize', formatBytes(generation.size_bytes)],
    ['admin.version', generation.version || '—'],
    ['admin.language', generation.language || '—'],
    ['admin.colArticles', formatNumber(generation.articles)],
    ['admin.documents', formatNumber(generation.documents)],
    ['admin.chapters', formatNumber(generation.chapters)],
    ['admin.format', `${generation.page_format || '—'} · ${generation.orientation || '—'}`],
    ['admin.pageNumbers', yesNo(generation.page_numbers)],
    ['admin.toc', yesNo(generation.table_of_contents)],
    ...(generation.error ? [['admin.error', generation.error]] : []),
  ]);

  const downloads = generation.stages.filter((stage) => stage.stage === 'download' || stage.stage === 'fetch_image');
  fillTable('generationDownloads', [t('admin.colKind'), t('admin.colUrl'), t('admin.colSize'), t('admin.colDownload'), t('admin.colFit'), t('admin.colPages'), t('admin.colAt')],
    downloads.length ? downloads.map((stage) => [
      t(`admin.kind_${stage.stage === 'fetch_image' ? 'image' : stage.kind}`),
      stage.url ? { text: stage.url, href: stage.url, external: true, className: 'admin-wrap' } : '—',
      formatBytes(stage.size_bytes),
      formatSeconds(stage.download_s ?? stage.duration_s),
      stage.fit_s == null ? '—' : formatSeconds(stage.fit_s),
      stage.pages == null ? '—' : formatNumber(stage.pages),
      formatSeconds(stage.at_s),
    ]) : [[t('admin.noDownloads'), '', '', '', '', '', '']],
    [2, 3, 4, 5, 6]);

  fillTable('generationStages', [t('admin.colAt'), t('admin.colStage'), t('admin.colProcess'), t('admin.colMemory'), t('admin.colDetails')],
    generation.stages.map((stage) => [
      formatSeconds(stage.at_s),
      stage.stage,
      stage.process,
      formatBytes(stage.rss_bytes),
      stageDetails(stage),
    ]),
    [0, 3]);

  adminById('generationDownload').onclick = () => {
    const blob = new Blob([JSON.stringify(entry, null, 2)], { type: 'application/json' });
    const link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = `wikipedia2book-generation-${generation.id}.json`;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 60000);
  };

  adminById('generationRequest').onclick = async () => {
    const response = await fetch(`/admin/api/generations/${encodeURIComponent(generation.uid || generation.id)}/request`, { cache: 'no-store', credentials: 'same-origin' });
    if (!response.ok) {
      showMessage(t('admin.requestMissing'));
      return;
    }
    const link = document.createElement('a');
    link.href = URL.createObjectURL(await response.blob());
    link.download = `wikipedia2book-request-${generation.id}.json`;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 60000);
  };
}

async function startGeneration() {
  applyTranslations();
  const id = new URLSearchParams(window.location.search).get('id') || '';
  if (!/^[A-Za-z0-9._-]+$/.test(id)) {
    showMessage(t('admin.notFound'));
    return;
  }
  let response;
  try {
    response = await fetch(`/admin/api/generations/${encodeURIComponent(id)}`, { cache: 'no-store', credentials: 'same-origin' });
  } catch (error) {
    showMessage(t('admin.loadFailed', { error: error.message }));
    return;
  }
  if (response.status === 401) {
    window.location.href = '/admin';
    return;
  }
  if (response.status === 404) {
    showMessage(t('admin.notFound'));
    return;
  }
  if (!response.ok) {
    showMessage(t('admin.loadFailed', { error: `HTTP ${response.status}` }));
    return;
  }
  adminById('generationBoard').hidden = false;
  renderGeneration(await response.json());
}

if (document.body.dataset.adminPage === 'generation') {
  startGeneration();
} else {
  adminById('adminRefresh').addEventListener('click', loadSummary);
  startAdmin();
}
