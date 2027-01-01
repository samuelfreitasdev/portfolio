# Gera o site e serve com nginx, só para testes locais. A publicação é feita pelo GitHub Actions.
FROM node:24-alpine AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
ARG CONTACT_EMAIL
RUN CONTACT_EMAIL="$CONTACT_EMAIL" npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
# como no GitHub Pages, um endereço inexistente mostra o 404.html
RUN sed -i 's|#error_page  404 .*|error_page 404 /404.html;|' /etc/nginx/conf.d/default.conf
