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

const API = '';

const $ = (selector, root = document) => root.querySelector(selector);

const SERVER_DOWN_STATUSES = new Set([502, 503, 504]);
const PDF_AUTO_RETRIES = 2;
const SERVER_WAIT_MS = 120000;
const SERVER_POLL_MS = 3000;

class ServerCrashError extends Error {}
class RateLimitedError extends Error {}

const CLIENT_TOKEN_KEY = 'w2b-client';
let clientTokenValue = null;

function clientToken() {
  if (clientTokenValue) return clientTokenValue;
  try { clientTokenValue = localStorage.getItem(CLIENT_TOKEN_KEY); } catch { /* localStorage indisponible */ }
  if (!clientTokenValue || !/^[A-Za-z0-9-]{8,64}$/.test(clientTokenValue)) {
    clientTokenValue = window.crypto?.randomUUID ? window.crypto.randomUUID() : `${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 12)}`;
    try { localStorage.setItem(CLIENT_TOKEN_KEY, clientTokenValue); } catch { /* localStorage indisponible */ }
  }
  return clientTokenValue;
}

async function request(path, options = {}) {
  let response;
  try {
    response = await fetch(`${API}${path}`, {
      ...options,
      headers: { ...(options.body ? { 'Content-Type': 'application/json' } : {}), ...options.headers },
    });
  } catch {
    throw new ServerCrashError(t('progress.interrupted'));
  }
  if (!response.ok) {
    let message = t('common.httpError', { status: response.status });
    let detail = null;
    try { const p = await response.json(); detail = p.detail; } catch { /* not json */ }
    if (typeof detail === 'string') message = detail;
    else if (detail?.code === 'too_many_articles') message = t('export.tooManyArticles', { count: detail.count, limit: detail.limit });
    else if (detail?.code === 'request_too_large') message = t('export.requestTooLarge', { limit: Math.floor(detail.limit / 1000000) });
    else if (detail?.message) message = detail.message;
    let error;
    if (response.status === 429) {
      error = new RateLimitedError(message);
      error.retryAfter = Math.max(1, Number(response.headers.get('Retry-After')) || detail?.retry_after || 30);
    } else error = SERVER_DOWN_STATUSES.has(response.status) ? new ServerCrashError(message) : new Error(message);
    if (detail?.code) error.detail = detail;
    throw error;
  }
  if (response.status === 204) return null;
  return response;
}

const missingPages = new Map();
let pdfProgressTotal = 0;

function showPdfProgress(event) {
  if (event) pdfProgressTotal = event.total;
  $('#pdfProgress').hidden = false;
  $('#pdfProgressStep').textContent = event ? t('progress.step', { step: event.step, total: event.total }) : '';
  $('#pdfProgressLabel').textContent = event ? t(`progress.${event.code}`, { title: event.title || '' }) : t('progress.starting');
  $('#pdfProgressFill').style.width = event ? `${Math.round((event.step / event.total) * 100)}%` : '0%';
}

function showPdfDownload(received, size) {
  const total = Math.max(pdfProgressTotal, 1);
  const share = size ? Math.min(received / size, 1) : 1;
  $('#pdfProgressStep').textContent = t('progress.step', { step: total, total });
  $('#pdfProgressLabel').textContent = t('progress.download', { percent: Math.floor(share * 100) });
  $('#pdfProgressFill').style.width = `${Math.round(((total - 1 + share) / total) * 100)}%`;
}

let pdfWaitTimer = null;

function showPdfWait(seconds) {
  clearInterval(pdfWaitTimer);
  const end = Date.now() + seconds * 1000;
  const tick = () => {
    const left = Math.ceil((end - Date.now()) / 1000);
    if (left <= 0) { hidePdfWait(); return; }
    $('#pdfProgressWait').hidden = false;
    $('#pdfProgressWait').textContent = t('progress.wait', { seconds: left });
  };
  tick();
  pdfWaitTimer = setInterval(tick, 1000);
}

function showPdfLimited(seconds) {
  clearInterval(pdfWaitTimer);
  const end = Date.now() + seconds * 1000;
  const tick = () => {
    $('#pdfProgressWait').hidden = false;
    $('#pdfProgressWait').textContent = t('progress.limited', { seconds: Math.max(0, Math.ceil((end - Date.now()) / 1000)) });
  };
  tick();
  pdfWaitTimer = setInterval(tick, 1000);
  return new Promise((resolve) => setTimeout(() => { hidePdfWait(); resolve(); }, seconds * 1000));
}

function showPdfBusy(seconds) {
  clearInterval(pdfWaitTimer);
  const start = Date.now() - seconds * 1000;
  const tick = () => {
    $('#pdfProgressWait').hidden = false;
    $('#pdfProgressWait').textContent = t('progress.busy', { seconds: Math.floor((Date.now() - start) / 1000) });
  };
  tick();
  pdfWaitTimer = setInterval(tick, 1000);
}

function hidePdfWait() {
  clearInterval(pdfWaitTimer);
  pdfWaitTimer = null;
  $('#pdfProgressWait').hidden = true;
}

function hidePdfProgress() {
  hidePdfWait();
  $('#pdfProgressVolume').hidden = true;
  $('#pdfProgressRetry').hidden = true;
  $('#pdfProgress').hidden = true;
}

function showPdfRetry(attempt) {
  $('#pdfProgressRetry').hidden = false;
  $('#pdfProgressRetry').textContent = t('progress.retry', { attempt });
}

async function waitForServer() {
  const end = Date.now() + SERVER_WAIT_MS;
  while (Date.now() < end) {
    await new Promise((resolve) => setTimeout(resolve, SERVER_POLL_MS));
    try {
      if ((await fetch(`${API}/health`, { cache: 'no-store' })).ok) return;
    } catch {
      continue;
    }
  }
}

function pdfStreamEvent(line) {
  if (!line.trim()) return null;
  const event = JSON.parse(line);
  if (event.type === 'progress') { showPdfProgress(event); return null; }
  if (event.type === 'wait') { showPdfWait(event.seconds); return null; }
  if (event.type === 'busy') { showPdfBusy(event.seconds); return null; }
  if (event.type === 'missing') { missingPages.set(event.url, event.title); return null; }
  if (event.type === 'error') throw new Error(event.detail);
  if (event.type === 'done') return event;
  return null;
}

// NE PAS décoder le flux entier en texte : après le message « done », la suite est le PDF en binaire (event.size octets).
async function streamPdf(send) {
  const response = await send();
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let pending = new Uint8Array(0);
  let done = null;
  const parts = [];
  let received = 0;
  for (;;) {
    let chunk;
    try {
      chunk = await reader.read();
    } catch {
      throw new ServerCrashError(t('progress.interrupted'));
    }
    const { value, done: finished } = chunk;
    if (value) {
      if (done) { parts.push(value); received += value.length; }
      else {
        const merged = new Uint8Array(pending.length + value.length);
        merged.set(pending);
        merged.set(value, pending.length);
        pending = merged;
        let newline = pending.indexOf(10);
        while (!done && newline !== -1) {
          done = pdfStreamEvent(decoder.decode(pending.subarray(0, newline)));
          pending = pending.subarray(newline + 1);
          newline = pending.indexOf(10);
        }
        if (done && pending.length) { parts.push(pending); received += pending.length; pending = new Uint8Array(0); }
      }
      if (done) showPdfDownload(received, done.size);
    }
    if (done && received >= done.size) return { blob: new Blob(parts, { type: 'application/pdf' }), name: done.name };
    if (finished) throw new ServerCrashError(t('progress.interrupted'));
  }
}

async function generatePdf(send) {
  let crashes = 0;
  for (;;) {
    try {
      return await streamPdf(send);
    } catch (error) {
      // NE PAS compter un refus HTTP 429 comme un plantage : le serveur demande seulement d'attendre (limite par client, file pleine), on réessaie sans fin et sans rien demander.
      if (error instanceof RateLimitedError) {
        await showPdfLimited(error.retryAfter);
        continue;
      }
      // NE PAS relancer sur une erreur renvoyée par le serveur (article introuvable, requête invalide…) : seul un plantage (connexion coupée, serveur en redémarrage) justifie de repartir de zéro.
      if (!(error instanceof ServerCrashError)) throw error;
      crashes += 1;
      if (crashes > PDF_AUTO_RETRIES && !window.confirm(t('export.retryConfirm', { count: crashes }))) throw error;
      showPdfProgress(null);
      showPdfRetry(crashes);
      await waitForServer();
    }
  }
}
