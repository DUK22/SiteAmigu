// api/criar-preferencia.js  —  Função Serverless da Vercel
// Cria um pagamento no Mercado Pago com o VALOR EXATO do carrinho.
// O checkout do Mercado Pago aceita PIX, cartão (crédito/débito) e boleto.
// Sem dependências: usa o fetch nativo do Node 18+.
module.exports = async function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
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

    const cleanItems = items.map(function (i) {
      return {
        title: String(i.title || "Peça de crochê").slice(0, 250),
        quantity: Math.max(1, parseInt(i.quantity, 10) || 1),
        unit_price: Math.round((Number(i.unit_price) || 0) * 100) / 100,
        currency_id: "BRL",
      };
    });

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
