FROM node:20-alpine

COPY express/ express/

WORKDIR /express

RUN npm install express

EXPOSE 3000

CMD ["express", "src/main.js"]

