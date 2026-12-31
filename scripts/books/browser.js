/*
 * This file is part of Wikipedia2Book
 * <https://github.com/gmoulard/wikipedia2book>.
 * Copyright (c) 2026 Guillaume Moulard.
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as published
 * by the Free Software Foundation, version 3.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program.  If not, see <https://www.gnu.org/licenses/>.
 */

const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");

const [mode, root, list] = process.argv.slice(2);
const live = mode === "live";
const site = "https://gmoulard.github.io/wikipedia2book/";
const app = "https://wikipedia2book.toolforge.org";
const types = { ".js": "text/javascript", ".css": "text/css", ".html": "text/html", ".json": "application/json", ".svg": "image/svg+xml" };

function localFile(url) {
  if (url.href.startsWith(site)) return path.join(root, "docs", decodeURIComponent(url.pathname.replace("/wikipedia2book/", "")));
  if (url.origin !== app) return null;
  if (url.pathname === "/app") return path.join(root, "app/static/index.html");
  return url.pathname.startsWith("/static/") ? path.join(root, "app", url.pathname) : null;
}

async function serveLocally(page) {
  await page.route("**/*", (route) => {
    const file = localFile(new URL(route.request().url()));
    if (!file || !fs.existsSync(file)) return route.abort();
    let body = fs.readFileSync(file);
    if (file.endsWith(".md")) body = body.toString().replace(/^---[\s\S]*?---/, "");
    return route.fulfill({ body, contentType: types[path.extname(file)] || "text/html; charset=utf-8", headers: { "access-control-allow-origin": "*" } });
  });
}

async function visit(browser, target) {
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = [];
  page.on("pageerror", (error) => errors.push(error.message));
  try {
    if (!live) await serveLocally(page);
    await page.goto(`${site}books/${live ? target.page.replace(/\.md$/, `.html?fresh=${Date.now()}`) : target.page}`, { waitUntil: "domcontentloaded", timeout: 60000 });
    const found = await page.waitForFunction((slug) => {
      const open = [...document.querySelectorAll("a.open")].find((link) => link.href.endsWith(`%2F${slug}.json`));
      if (!open) return null;
      const yaml = open.parentElement.querySelector(".yaml");
      return { href: open.href, aligned: Math.abs(open.getBoundingClientRect().top - yaml.getBoundingClientRect().top) < 1 };
    }, target.slug, { timeout: 20000 }).catch(() => null);
    const card = found && await found.jsonValue();
    if (!card) return `${target.slug} : carte absente`;
    if (!card.aligned) return `${target.slug} : boutons Open et YAML sur deux lignes`;
    await page.goto(card.href, { waitUntil: "domcontentloaded", timeout: 60000 });
    await page.waitForFunction(() => typeof state !== "undefined" && state.project && (state.project.main_articles || []).length > 0, null, { timeout: 30000 });
    const book = await page.evaluate(() => ({
      title: state.project.book_title,
      articles: selectedArticles().length,
      chapters: state.project.chapters.length,
      orphans: selectedArticles().filter((article) => !state.project.chapters.some((chapter) => chapter.article_keys.includes(articleKey(article)))).length,
    }));
    if (book.articles !== target.articles || book.orphans) return `${target.slug} : ${JSON.stringify(book)}, ${target.articles} articles attendus`;
    if (errors.length) return `${target.slug} : ${errors.join(" ; ")}`;
    console.log(target.language, book.title, ":", book.articles, "articles,", book.chapters, "chapitres");
    return "";
  } catch (error) {
    return `${target.slug} : ${String(error).slice(0, 200)}`;
  } finally {
    await page.close();
  }
}

(async () => {
  const proxy = live && process.env.HTTPS_PROXY ? { server: process.env.HTTPS_PROXY } : undefined;
  const browser = await chromium.launch({ proxy });
  const problems = (await Promise.all(JSON.parse(list).map((target) => visit(browser, target)))).filter(Boolean);
  await browser.close();
  problems.forEach((problem) => console.error(problem));
  process.exit(problems.length ? 1 : 0);
})();
