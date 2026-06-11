# 💳 Mini-servidor de pagamento (Mercado Pago)

Este servidorzinho cobra o **valor exato do carrinho** e abre o checkout do Mercado Pago,
onde o cliente paga com **PIX, cartão (crédito/débito) ou boleto**. É grátis de hospedar.

Você só precisa fazer isto **uma vez**. Leva ~10 minutos.

## 1. Pegar seu Access Token do Mercado Pago
1. Crie/entre na sua conta em **mercadopago.com.br**.
2. Acesse **Seu negócio → Configurações → Gestão e administração → Credenciais**.
3. Em **Credenciais de produção**, copie o **Access Token** (começa com `APP_USR-...`).
   > Esse token é secreto. Nunca coloque ele no site — só aqui no servidor.

## 2. Publicar na Vercel (grátis)
1. Crie uma conta grátis em **vercel.com** (pode entrar com e-mail ou GitHub).
2. Clique em **Add New → Project**.
3. Envie esta pasta `mini-servidor-mercadopago` (arraste a pasta ou conecte um repositório).
4. Antes de finalizar, abra **Environment Variables** e adicione:
   - `MP_ACCESS_TOKEN` → cole o Access Token do passo 1.
   - `SITE_URL` → o endereço do seu site (ex.: `https://www.arwenantunes.com.br`).
5. Clique em **Deploy** e aguarde.
6. No fim, sua URL será algo como:
   `https://arwen-antunes-pagamento.vercel.app/api/criar-preferencia`

## 3. Ligar no site
1. Abra o arquivo do site **`js/config.js`**.
2. Em `mercadoPago: { backendUrl: "" }`, cole a URL do passo 2:
   ```js
   mercadoPago: { backendUrl: "https://arwen-antunes-pagamento.vercel.app/api/criar-preferencia" }
   ```
3. Salve, suba o site de novo e pronto! O botão **"Pagar com cartão ou PIX"** já funciona.

## Dicas
- **Testar sem cobrar de verdade:** use as *Credenciais de teste* no `MP_ACCESS_TOKEN` e os
  cartões de teste do Mercado Pago. Depois troque pelo token de produção.
- Se o pagamento falhar por algum motivo, o site automaticamente oferece finalizar pelo **WhatsApp**.
- Funciona igual na **Netlify** (a pasta `api/` vira *Netlify Functions*) ou em qualquer host que rode Node 18+.

Qualquer dúvida, é só chamar. 💛
