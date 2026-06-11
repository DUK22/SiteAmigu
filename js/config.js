/* =========================================================
   CONFIGURAÇÃO — edite SÓ este arquivo para personalizar
   contato, redes sociais e pagamento.
   ========================================================= */
window.SITE_CONFIG = {
  brand: "Arwen Antunes",

  // WhatsApp: apenas dígitos, com DDI (55) + DDD + número. Ex.: 5511998765432
  whatsapp: "5599999999999",

  // Instagram
  instagram: "https://instagram.com/arwen.antunes",
  instagramHandle: "@arwen.antunes",

  // E-mail de contato/encomendas
  email: "contato@arwenantunes.com.br",

  // ===== Pagamento (cartão + PIX + boleto) via Mercado Pago =====
  // Se você publicar o site na Vercel (recomendado), NÃO precisa mudar nada aqui:
  // a função de pagamento está na pasta "api/" do mesmo projeto.
  // Só configure a variável MP_ACCESS_TOKEN na Vercel (veja PUBLICAR-NA-VERCEL.md).
  // Se o site estiver hospedado em OUTRO lugar, cole aqui a URL completa da função,
  // ex.: "https://seu-projeto.vercel.app/api/criar-preferencia"
  mercadoPago: {
    backendUrl: "/api/criar-preferencia"
  },

  // PIX manual (aparece como alternativa dentro do carrinho)
  pixKey: "contato@arwenantunes.com.br",
  pixName: "Arwen Antunes",
  pixCity: "São Paulo",

  city: "São Paulo • SP",
  shippingNote: "Enviamos para todo o Brasil 💛"
};
