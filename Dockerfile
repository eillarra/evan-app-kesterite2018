FROM node:24-slim AS build

RUN apt-get update && \
  apt-get install -y --no-install-recommends git ca-certificates && \
  rm -rf /var/lib/apt/lists/*
RUN corepack enable && corepack prepare yarn@stable --activate

WORKDIR /app

COPY . .

# Dokku sends the parent repository without submodule contents. Fetch the
# pinned evan-kit checkout explicitly so the file:./evan-kit dependency exists.
ARG EVAN_KIT_REF=2e85809
RUN rm -rf evan-kit && \
  git clone https://github.com/eillarra/evan-kit.git evan-kit && \
  git -C evan-kit checkout "$EVAN_KIT_REF"

RUN yarn install --immutable
RUN yarn build:archived

FROM nginx:1-alpine
RUN sed -i 's/^worker_processes .*/worker_processes 1;/' /etc/nginx/nginx.conf

COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist/spa /usr/share/nginx/html

EXPOSE 80
