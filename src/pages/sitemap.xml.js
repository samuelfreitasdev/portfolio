// Páginas novas entram sozinhas no sitemap.
const pages = Object.keys(import.meta.glob('./*.astro'))
  .map((p) => p.slice(2, -'.astro'.length))
  .filter((n) => n !== '404')
  .map((n) => (n === 'index' ? '' : `${n}.html`))
  .sort((a, b) => (a === '' ? -1 : b === '' ? 1 : a.localeCompare(b)));

export function GET({ site }) {
  const urls = pages.map((name) => {
    const alt = [['en', ''], ['pt-BR', 'pt/'], ['x-default', '']]
      .map(([h, pre]) => `<xhtml:link rel="alternate" hreflang="${h}" href="${site}${pre}${name}"/>`).join('');
    return ['', 'pt/'].map((pre) => `<url><loc>${site}${pre}${name}</loc>${alt}</url>\n`).join('');
  }).join('');
  return new Response(`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${urls}</urlset>\n`);
}
