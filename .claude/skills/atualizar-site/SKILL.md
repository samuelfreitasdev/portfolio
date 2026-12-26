---
name: atualizar-site
description: Atualiza o conteúdo do portfólio (textos, projetos, artigos, experiência, currículo) pelo gerador, confere o resultado e publica. Use quando pedirem para mudar, adicionar ou remover algo no site, ou para publicá-lo.
---

# Atualizar o site

Site estático publicado em https://samuelfreitas.com.br com GitHub Pages, a partir da branch `main`.

## Onde editar

| O que mudar | Arquivo |
|---|---|
| Textos, projetos, links, experiência, títulos, dados para busca | `tools/build.py` |
| Desenho do mapa da página inicial | `tools/map.svg` |
| Aparência | `styles.css`, `base.css`, `tokens.css` |
| Currículos | `cv/` |

`index.html`, `geocoder.html`, `parallel-sort.html`, `chest-xray.html`, `coin-counting.html`, `pt/`, `robots.txt`, `sitemap.xml` e `README.md` são gerados. Nunca os edite à mão: a próxima geração apaga a mudança.

## Passos

1. Antes de gerar, rode `git status` e `git diff`. Se um arquivo gerado tiver uma mudança que não está em `tools/build.py`, leve a mudança para o script primeiro.
2. Edite o script. Todo texto vai nos dois idiomas, na forma `t("English", "Português")`.
3. Gere as páginas você mesmo, sem pedir para a pessoa rodar:

    ```bash
    python3 tools/build.py
    ```

    O gerador lê o e-mail de contato da variável de ambiente `CONTACT_EMAIL`, que a pessoa define uma única vez no próprio shell. Se ele avisar que a variável falta, peça para ela definir. Não escreva o endereço no script, na skill nem em arquivos de configuração, e não defina a variável por ela. Se o comando for bloqueado por permissão, avise e não contorne o bloqueio.

4. Leia o `git diff`. Só deve aparecer o que foi pedido.
5. Se a mudança for visual, confira no desktop e em 375 px de largura, nos temas claro e escuro. `?tema=light` e `?tema=dark` na URL forçam o tema.
6. Faça commit e push só depois que a pessoa aprovar. Mensagem de commit em inglês.
7. Depois do push, compare os arquivos publicados com os locais. O GitHub Pages leva um ou dois minutos.

## Regras do conteúdo

- Inglês é o idioma padrão, e português fica em `pt/`.
- Onde houver download de currículo, ofereça as duas versões, em inglês e em português.
- Não use travessão nos textos.
- Não invente números, depoimentos ou resultados.
- O repositório é público: não coloque nele telefone, senhas ou chaves.
