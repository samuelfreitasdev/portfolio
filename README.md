# Portfólio

Site estático (HTML e CSS), publicado com GitHub Pages em https://samuelfreitas.com.br.

- Inglês (padrão): `index.html`, `geocoder.html`, `parallel-sort.html`, `chest-xray.html` e `coin-counting.html`
- Português: os mesmos arquivos em `pt/`
- Currículos em PDF: `cv/`
- Busca: `sitemap.xml` e `robots.txt` (libera buscadores, pede que robôs de treinamento de IA não coletem)

## Editar

Os HTML, o `robots.txt`, o `sitemap.xml` e este README são gerados. Não edite esses arquivos à mão: mude `tools/build.py`, nos dois idiomas, e rode:

```bash
python3 tools/build.py
```

Os estilos (`*.css`) são editados direto.

Um `git push` na branch `main` atualiza o site.
