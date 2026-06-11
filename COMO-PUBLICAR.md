# 🚀 Como colocar o site no ar (grátis e à prova de erro)

> O `404: NOT_FOUND` da Vercel acontece quando o servidor não encontra o `index.html`
> na raiz. Para evitar isso de vez, este `.zip` já vem **"achatado"**: o `index.html`
> está na raiz do arquivo. Faça pela **Netlify** que é o jeito mais simples. 💛

## ✅ Opção 1 — Netlify Drop (arraste o PRÓPRIO arquivo .zip — ~30 segundos)
1. **Não precisa nem descompactar.**
2. Abra **https://app.netlify.com/drop**
3. **Arraste o arquivo `arwen-antunes-website.zip`** para dentro da página (no quadro pontilhado).
4. A Netlify descompacta e publica sozinha. Em segundos o site está no ar, num endereço tipo
   `https://algo-aleatorio.netlify.app`. 🎉
5. (Opcional) Em **Site configuration → Change site name** você troca o nome do endereço,
   e em **Domain management** liga um domínio próprio.

Pronto. Sem configurar nada, sem 404.

## ✅ Opção 2 — Vercel (se fizer questão)
A Vercel não aceita arrastar o `.zip`; você precisa apontar a pasta certa:
1. Descompacte o `.zip` → vai aparecer uma pasta com o `index.html` **direto dentro dela**.
2. **vercel.com → Add New → Project** e envie/conecte essa pasta.
3. Na configuração, ANTES de Deploy:
   - **Framework Preset:** **Other**
   - **Root Directory:** a pasta onde está o `index.html` (se ele já está no primeiro nível, deixe **`./`**).
   - **Build Command** e **Output Directory:** **VAZIOS**.
4. **Deploy**.

## 💳 Ligar o pagamento (cartão + PIX + boleto)
Já vem incluído e funciona na Netlify e na Vercel. Depois do site no ar:
1. No Mercado Pago, copie seu **Access Token de produção**
   (**mercadopago.com.br → Seu negócio → Configurações → Credenciais**, o `APP_USR-...`).
2. No painel do site, em **Environment variables**, adicione:
   - `MP_ACCESS_TOKEN` = seu token
   - `SITE_URL` = o endereço do seu site (ex.: `https://arwen-antunes.netlify.app`)
3. **Republique** (redeploy). Pronto — o botão "Pagar com cartão ou PIX" abre o Mercado Pago.

Enquanto o token não estiver configurado, o botão cai sozinho no **WhatsApp** — o site nunca quebra.

## Hostinger e outras hospedagens
Descompacte e envie os arquivos (o `index.html`, as pastas `css/`, `js/`, `img/` etc.)
para a pasta pública do seu plano (ex.: `public_html`). O site funciona; o pagamento online
precisa de Netlify/Vercel.
