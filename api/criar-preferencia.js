// api/criar-preferencia.js — Função Serverless da Vercel
// Cria um pagamento no Mercado Pago. O navegador envia apenas { id, quantity };
// título e preço saem de api/precos.json (gerado pelo generate.py), o que
// impede que alguém altere o valor pelo DevTools.
// O checkout do Mercado Pago aceita PIX, cartão (crédito/débito) e boleto.
// Sem dependências: usa o fetch nativo do Node 18+.
const PRECOS = require("./precos.json");

module.exports = async function handler(req, res) {
  // Em produção restrinja o CORS ao próprio site definindo SITE_URL na Vercel.
  res.setHeader("Access-Control-Allow-Origin", process.env.SITE_URL || "*");
  res.setHeader("Access-Control-Allow-Methods", "POST, OPTIONS");
  res.setHeader("Access-Control-Allow-Headers", "Content-Type");
  if (req.method === "OPTIONS") return res.status(200).end();
  if (req.method !== "POST") return res.status(405).json({ error: "Use POST" });

  const TOKEN = process.env.MP_ACCESS_TOKEN;
  if (!TOKEN) return res.status(500).json({ error: "Configure a variável MP_ACCESS_TOKEN na Vercel" });

  try {
    const body = typeof req.body === "string" ? JSON.parse(req.body || "{}") : (req.body || {});
    const items = Array.isArray(body.items) ? body.items : [];
    if (!items.length) return res.status(400).json({ error: "Carrinho vazio" });

    const cleanItems = [];
    for (const i of items) {
      const p = PRECOS[String(i.id)];
      if (!p) return res.status(400).json({ error: "Produto desconhecido: " + String(i.id).slice(0, 60) });
      cleanItems.push({
        title: p.title,
        quantity: Math.min(99, Math.max(1, parseInt(i.quantity, 10) || 1)),
        unit_price: p.price,
        currency_id: "BRL",
      });
    }

    const SITE = process.env.SITE_URL;
    const preference = { items: cleanItems, statement_descriptor: "ARWEN ANTUNES" };
    if (SITE) {
      preference.back_urls = { success: SITE + "/obrigado.html", pending: SITE + "/obrigado.html", failure: SITE + "/" };
      preference.auto_return = "approved";
    }

    const r = await fetch("https://api.mercadopago.com/checkout/preferences", {
      method: "POST",
      headers: { "Content-Type": "application/json", Authorization: "Bearer " + TOKEN },
      body: JSON.stringify(preference),
    });
    const data = await r.json();
    if (!r.ok) return res.status(r.status).json({ error: data.message || "Erro no Mercado Pago", detail: data });
    return res.status(200).json({ id: data.id, init_point: data.init_point, sandbox_init_point: data.sandbox_init_point });
  } catch (e) {
    return res.status(500).json({ error: String((e && e.message) || e) });
  }
};
