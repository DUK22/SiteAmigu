// netlify/functions/criar-preferencia.js
// Mesma função de pagamento do Mercado Pago, no formato da Netlify.
exports.handler = async function (event) {
  const headers = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Content-Type": "application/json",
  };
  if (event.httpMethod === "OPTIONS") return { statusCode: 200, headers, body: "" };
  if (event.httpMethod !== "POST") return { statusCode: 405, headers, body: JSON.stringify({ error: "Use POST" }) };

  const TOKEN = process.env.MP_ACCESS_TOKEN;
  if (!TOKEN) return { statusCode: 500, headers, body: JSON.stringify({ error: "Configure MP_ACCESS_TOKEN" }) };

  try {
    const body = JSON.parse(event.body || "{}");
    const items = Array.isArray(body.items) ? body.items : [];
    if (!items.length) return { statusCode: 400, headers, body: JSON.stringify({ error: "Carrinho vazio" }) };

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
    if (!r.ok) return { statusCode: r.status, headers, body: JSON.stringify({ error: data.message || "Erro no Mercado Pago" }) };
    return { statusCode: 200, headers, body: JSON.stringify({ id: data.id, init_point: data.init_point, sandbox_init_point: data.sandbox_init_point }) };
  } catch (e) {
    return { statusCode: 500, headers, body: JSON.stringify({ error: String((e && e.message) || e) }) };
  }
};
