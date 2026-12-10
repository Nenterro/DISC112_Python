# The tutor service. Build on the dev machine after `npm run context` (the context/
# folder is generated from ../../course, which is not inside this build context):
#   npm run context && docker build -t disc112-tutor .
#   docker run -d --name disc112-tutor --restart unless-stopped -p 8787:8787 \
#     -e ANTHROPIC_API_KEY=... -e TUTOR_ALLOWED_ORIGINS=https://your-site \
#     -e TZ=Asia/Karachi \
#     disc112-tutor
FROM node:22-alpine AS build
WORKDIR /app
COPY package.json package-lock.json tsconfig.json ./
RUN npm ci
COPY src ./src
COPY test ./test
RUN npx tsc -p tsconfig.json

FROM node:22-alpine
WORKDIR /app
ENV NODE_ENV=production PORT=8787
COPY package.json package-lock.json ./
RUN npm ci --omit=dev
COPY --from=build /app/dist ./dist
COPY context ./context
USER node
EXPOSE 8787
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1:8787/healthz || exit 1
CMD ["node", "dist/src/server.js"]
