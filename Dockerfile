FROM python:3.12-slim AS build
WORKDIR /src
COPY README.md ./
COPY site ./site
COPY styles ./styles
COPY render ./render
COPY examples ./examples
RUN python3 site/build.py --out /out

FROM nginx:1.27-alpine
COPY --from=build /out /usr/share/nginx/html
COPY deploy/nginx.conf.template /etc/nginx/templates/default.conf.template
HEALTHCHECK --interval=10s --timeout=3s CMD wget -qO /dev/null http://127.0.0.1/healthz
