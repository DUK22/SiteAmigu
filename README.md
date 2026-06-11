# 🧶 Arwen Antunes — Ateliê de Crochê

Loja virtual de amigurumis, sapatinhos de bebê e lembrancinhas de crochê, em **HTML, CSS e JavaScript puro** (sem frameworks), com carrinho, checkout via **Mercado Pago** (PIX, cartão e boleto) e pedido pelo **WhatsApp**.

## Estrutura

```
generate.py          ← FONTE DA VERDADE: gera os HTML, SVGs, products.js,
                       api/precos.json, sitemap, robots e manifest
index.html …         ← páginas geradas (não edite na mão; edite o generate.py)
css/style.css        ← todo o visual (editado à mão)
js/config.js         ← SEUS DADOS: WhatsApp, Instagram, e-mail, PIX (editado à mão)
js/cart.js, main.js  ← carrinho e interações (editados à mão)
js/products.js       ← gerado a partir do generate.py
api/criar-preferencia.js ← função serverless (Vercel) que cria o pagamento
api/precos.json      ← tabela de preços do servidor (gerada — impede fraude de preço)
404.html             ← página de erro personalizada
```

### Para mudar produtos, preços ou textos das páginas

Edite a lista `PRODUCTS` (ou os textos) no **`generate.py`** e rode:

```
python generate.py
```

Tudo é regenerado de forma consistente: cards, `products.js`, `api/precos.json`, JSON-LD e sitemap. Requer Python 3 e, para as imagens PNG (OG e ícone iOS), o Pillow (`pip install pillow`).

### Para mudar contato e PIX

Só o **`js/config.js`** — WhatsApp, Instagram, e-mail e chave PIX aparecem automaticamente no rodapé, no contato e no carrinho.

## Publicar (Vercel)

1. Importe este repositório em [vercel.com](https://vercel.com) (framework: **Other**, sem build).
2. Em *Settings → Environment Variables*, configure:
   - `MP_ACCESS_TOKEN` — Access Token do Mercado Pago (*Seu negócio → Configurações → Credenciais*, começa com `APP_USR-`). Use a credencial **de teste** para testar sem cobrar de verdade.
   - `SITE_URL` — URL pública do site (ex.: `https://seusite.vercel.app`), usada no retorno pós-pagamento e no CORS.
3. Pronto: a função de pagamento em `api/` é publicada junto, no mesmo domínio.

## Como funciona o pagamento

1. O carrinho envia ao servidor **apenas id e quantidade** de cada peça.
2. A função `api/criar-preferencia.js` busca os preços em `api/precos.json` (nunca confia no navegador) e cria a preferência no Mercado Pago.
3. O cliente paga com PIX, cartão ou boleto e volta para `obrigado.html`.
4. Alternativas no próprio carrinho: pedido pelo WhatsApp ou PIX manual.

## ✅ Checklist antes de lançar de verdade

- [ ] Trocar o WhatsApp de exemplo em `js/config.js` (`5599999999999`) pelo real
- [ ] Trocar e-mail, chave PIX e Instagram em `js/config.js`
- [ ] Trocar o domínio `https://www.arwenantunes.com.br` pelo real no `BASE_URL` do `generate.py` e rodar `python generate.py`
- [ ] Substituir as ilustrações SVG por **fotos reais das peças** (salve em `img/` e aponte o campo `img` de cada produto)
- [ ] Configurar `MP_ACCESS_TOKEN` de **produção** na Vercel
- [ ] Adicionar depoimentos **reais** de clientes (a seção foi removida do `generate.py` até existirem)

---

Todos os direitos reservados © Arwen Antunes.
