import { defineConfig } from 'astro/config';

if (!process.env.CONTACT_EMAIL?.trim()) {
  throw new Error('Defina a variável de ambiente CONTACT_EMAIL com o e-mail de contato do site.');
}

export default defineConfig({
  site: 'https://samuelfreitas.com.br',
  // mantém as URLs atuais: /geocoder.html e /pt/index.html
  build: { format: 'preserve' },
  compressHTML: false,
  vite: { envPrefix: ['PUBLIC_', 'CONTACT_'] },
});
