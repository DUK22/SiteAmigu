# 🚀 Publicar na Vercel (site + pagamento juntos) — passo a passo

> **Deu `404: NOT_FOUND`?** Quase sempre é porque a Vercel não achou a página inicial
> (o `index.html` precisa estar na RAIZ do projeto) — ou você abriu o endereço do
> servidor de pagamento sozinho, que não tem página inicial. Os passos abaixo resolvem. 💛

## A forma mais fácil: 1 deploy só
Esta pasta já tem **tudo junto**: o site **e** a função de pagamento (na pasta `api/`).
Subindo esta pasta inteira, o site e o cartão funcionam no mesmo lugar.

1. Acesse **vercel.com** e faça login (grátis).
2. **Add New → Project**.
3. Envie esta pasta `arwen-antunes` (arraste a pasta, ou conecte um repositório do GitHub).
4. ⚠️ **O ponto que causa o 404 — Root Directory:**
   - O **Root Directory** precisa ser a pasta onde está o `index.html`.
   - Se você arrastou a pasta `arwen-antunes`, deixe **`./`**. Se a Vercel mostrar a pasta
     um nível acima, selecione **`arwen-antunes`**.
   - **Framework Preset:** escolha **Other**.
   - **Build Command** e **Output Directory:** deixe **em branco**.
5. Clique em **Deploy**. Abra a URL → o site aparece. 🎉

## Ligar o cartão (Mercado Pago)
1. Pegue seu **Access Token de produção**: entre em **mercadopago.com.br** →
   **Seu negócio → Configurações → Credenciais** → copie o token (`APP_USR-...`).
2. Na Vercel, vá em **Settings → Environment Variables** do projeto e adicione:
   - `MP_ACCESS_TOKEN` = o token do passo 1.
   - `SITE_URL` = o endereço do seu site na Vercel (ex.: `https://arwen-antunes.vercel.app`).
3. Em **Deployments**, clique nos `...` do último deploy → **Redeploy** (pra valer as variáveis).
4. Pronto! O botão **"Pagar com cartão ou PIX"** abre o Mercado Pago com PIX, cartão e boleto.

> Não precisa mexer no `js/config.js`: ele já vem apontando para `/api/criar-preferencia`,
> que é a função no mesmo projeto. Enquanto o token não estiver configurado, o botão
> simplesmente cai no WhatsApp — então o site nunca "quebra".

## Testar sem cobrar de verdade (opcional)
Use as **Credenciais de teste** no `MP_ACCESS_TOKEN` e os cartões de teste do Mercado Pago.
Depois troque pelo token de produção.

## Quer hospedar o site em outro lugar (Hostinger etc.)?
Dá certo também: hospede o site onde quiser e publique **só a pasta `api/`** na Vercel.
Depois, em `js/config.js`, troque o `backendUrl` pela URL completa, ex.:
`"https://seu-projeto.vercel.app/api/criar-preferencia"`.
