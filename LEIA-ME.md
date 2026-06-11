# 🧶 Arwen Antunes — Ateliê de Crochê

Site responsivo, delicado e artesanal, com vitrine + catálogo com preços + carrinho funcional e checkout por WhatsApp/PIX. Feito em HTML, CSS e JavaScript puro — **não precisa instalar nada** para funcionar.

## ▶️ Como abrir
Dê dois cliques em **`index.html`**. Pronto, o site abre no navegador. Para publicar na internet, suba a pasta inteira em qualquer hospedagem de sites estáticos (Hostinger, Netlify, Vercel, GitHub Pages etc.).

## ✏️ Como personalizar (o mais importante!)
Abra o arquivo **`js/config.js`** num editor de texto e troque os dados de exemplo pelos seus:

| O que | Onde, em `js/config.js` | Exemplo |
|---|---|---|
| WhatsApp | `whatsapp` | `"5511998765432"` (55 + DDD + número, só dígitos) |
| Instagram | `instagram` e `instagramHandle` | `"https://instagram.com/seu.perfil"` |
| E-mail | `email` | `"contato@seudominio.com.br"` |
| Chave PIX | `pixKey` e `pixName` | `"sua-chave@email.com"` |

> Esses dados aparecem automaticamente no rodapé, na página de Contato e no checkout do carrinho. **Você só edita num lugar.** 💛

## 🛒 Como funciona o carrinho e o pagamento
1. O cliente adiciona peças ao carrinho (fica salvo no navegador dele).
2. Clica em **Finalizar pedido** → abre o seu WhatsApp já com a lista de itens e o total.
3. Você combina o **PIX** (a chave aparece no carrinho) e o envio.

Esse é o formato ideal para ateliês: simples, sem taxas e sem complicação. Se um dia quiser **pagamento com cartão automático** no próprio site, dá para integrar o **Mercado Pago** ou a **InfinitePay** (peça ajuda a um desenvolvedor — o carrinho já está pronto para isso).

## 🧸 Como trocar fotos, peças e preços
As peças e preços ficam em **`js/products.js`**. As ilustrações estão na pasta **`img/`** (são desenhos em SVG). Para usar **fotos reais**, salve a foto em `img/` e troque o caminho do `img` da peça em `products.js` (ex.: `"img/minha-foto.jpg"`).

Quer adicionar/remover peças ou mudar textos das páginas? Edite **`generate.py`** e rode `python generate.py` para gerar tudo de novo (opcional, para quem mexe com código).

## 🔎 SEO já incluído
Títulos e descrições únicos por página, Open Graph/Twitter (para aparecer bonito quando compartilhar), dados estruturados JSON-LD (Google entende produtos e preços), `sitemap.xml`, `robots.txt`, HTML semântico, imagens com `alt` e site responsivo.

**Antes de publicar:** troque o domínio de exemplo `https://www.arwenantunes.com.br` pelo seu domínio real em `sitemap.xml`, `robots.txt` e nas páginas `.html` (ou mude `BASE_URL` no topo de `generate.py` e rode-o de novo).

## 📁 Estrutura
```
index.html · amigurumis.html · sapatos.html · lembrancas.html · sobre.html · contato.html
css/style.css        → todo o visual (paleta marrom, fontes, animações)
js/config.js         → SEUS dados (edite aqui!)
js/products.js       → peças e preços
js/cart.js           → carrinho + checkout
js/main.js           → interações (mouse, scroll, menu, quick-view)
img/                 → ilustrações, logo, favicon e imagem de compartilhamento
sitemap.xml · robots.txt · site.webmanifest
```

Feito à mão, com ♥, ponto por ponto.

---

## 💳 Pagamento com cartão e PIX (Mercado Pago) — NOVO
O carrinho agora tem dois botões: **"Pagar com cartão ou PIX"** (Mercado Pago: cartão, PIX e boleto) e **"Pedir pelo WhatsApp"**.

Para ligar o pagamento online, siga o guia em **`COMO-PUBLICAR.md`** (leva ~10 min, é grátis) e cole a URL gerada em `js/config.js` → `mercadoPago.backendUrl`. Enquanto isso não é feito, o botão de pagamento cai automaticamente no WhatsApp, então **o site já funciona desde já**.

Após um pagamento aprovado, o cliente é levado para a página **`obrigado.html`** e o carrinho é esvaziado automaticamente.
