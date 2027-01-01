# Portfólio

Site estático feito com [Astro](https://astro.build), publicado com GitHub Pages em https://samuelfreitas.com.br.

| Caminho | Conteúdo |
|---|---|
| `src/pages/` | páginas em inglês (idioma padrão) |
| `src/pages/pt/` | as mesmas páginas em português |
| `src/layouts/Base.astro` | cabeçalho, menu, rodapé e metadados |
| `src/components/` | partes repetidas |
| `public/` | estilos, imagens, currículos, `robots.txt` e `CNAME` |

Toda mudança de texto vai nos dois idiomas.

## Rodar

O e-mail de contato vem da variável de ambiente `CONTACT_EMAIL`.

Com Docker, em http://localhost:8080 (`PORT` troca a porta):

```bash
docker compose up --build
```

Com Node 22.23.4 ou mais novo, com recarga automática:

```bash
npm ci
```

```bash
npm run dev
```

## Publicar

Um push na branch `main` gera e publica o site pelo workflow `.github/workflows/site.yml`. No GitHub, o Pages deve usar "GitHub Actions" como origem e o ambiente `github-pages` precisa da variável `CONTACT_EMAIL`.
