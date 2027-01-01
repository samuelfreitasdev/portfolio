---
name: atualizar-site
description: Atualiza o conteúdo do portfólio (textos, projetos, artigos, experiência, currículo) nas páginas Astro, confere o resultado e publica. Use quando pedirem para mudar, adicionar ou remover algo no site, ou para publicá-lo.
---

# Atualizar o site

Site estático publicado em https://samuelfreitas.com.br com GitHub Pages, a partir da branch `main`, pelo workflow `.github/workflows/site.yml`.

## Onde editar

| O que mudar | Arquivo |
|---|---|
| Textos, projetos, links, experiência | `src/pages/` (inglês) e `src/pages/pt/` (português) |
| Cabeçalho, menu, rodapé, metadados | `src/layouts/Base.astro` |
| Desenho do mapa da página inicial | o `<svg>` em `src/pages/index.astro` e em `src/pages/pt/index.astro` |
| Aparência | `public/styles.css`, `public/base.css`, `public/tokens.css` |
| Currículos | `public/cv/` |

## Passos

1. Antes de editar, rode `git status` e `git diff`.
2. Edite as páginas. Todo texto vai nos dois idiomas.
3. Gere o site você mesmo, sem pedir para a pessoa rodar:

    ```bash
    npm run build
    ```

    O build lê o e-mail de contato da variável de ambiente `CONTACT_EMAIL`, que a pessoa define uma única vez no próprio shell. Se ele avisar que a variável falta, peça para ela definir. Não escreva o endereço nas páginas, na skill nem em arquivos de configuração, e não defina a variável por ela. Se o comando for bloqueado por permissão, avise e não contorne o bloqueio.

4. Leia o `git diff`. Só deve aparecer o que foi pedido.
5. Se a mudança for visual, confira no desktop e em 375 px de largura, nos temas claro e escuro. `?tema=light` e `?tema=dark` na URL forçam o tema.
6. Faça commit e push só depois que a pessoa aprovar. Mensagem de commit em inglês.
7. Depois do push, compare os arquivos publicados com os locais. O workflow leva um ou dois minutos.

## Regras do conteúdo

- Inglês é o idioma padrão, e português fica em `pt/`.
- Onde houver download de currículo, ofereça as duas versões, em inglês e em português.
- Não use travessão nos textos.
- Não invente números, depoimentos ou resultados.
- O repositório é público: não coloque nele telefone, senhas ou chaves.
