import { motion } from "framer-motion";

const PHONE_HREF = "tel:+916369714414";

const offers = [
  {
    tag: "STARTER BUSINESS OFFER",
    title: "Business Launch Website",
    promo: "FREE DOMAIN + SSL + WHATSAPP CHAT",
    text: "Perfect for schools, clinics, and local businesses looking for a fast, professional mobile-responsive website that ranks on Google.",
    perks: [
      "5 Custom Designed Pages",
      "Direct WhatsApp Inquiry Button",
      "Google Business & SEO Setup",
    ],
    waText:
      "Hi SiteVave, I would like to discuss the Business Launch Website package.",
  },
  {
    tag: "MOST POPULAR PACKAGE",
    title: "E-Commerce & Catalog Store",
    promo: "ONLINE PAYMENTS + WHATSAPP BOT",
    text: "Full e-commerce shopping website or industrial product catalog with UPI/Card payment gateway, admin dashboard, and Meta WhatsApp automated order messaging.",
    perks: [
      "Full E-Commerce Cart & Payment Gateway",
      "Meta WhatsApp Auto-Reply & Order Bot",
      "Product Inventory & Admin Panel",
    ],
    waText:
      "Hi SiteVave, I would like to discuss the E-Commerce & Catalog Store + WhatsApp Automation package.",
  },
  {
    tag: "FULL GROWTH PARTNER",
    title: "Store + Ads + Auto-CRM",
    promo: "CLICK-TO-WHATSAPP ADS + BOT",
    text: "Complete digital domination: a custom website or e-commerce store paired with Meta & Google Ads that funnel buyers straight into your automated WhatsApp system.",
    perks: [
      "Custom Web / E-Commerce Platform",
      "Meta & Google Shopping Ad Campaigns",
      "Bulk Offer Broadcast & Lead Tracking",
    ],
    waText:
      "Hi SiteVave, I would like to discuss the Full Website + Ads + WhatsApp Auto-CRM package.",
  },
];

export function Process() {
  return (
    <section
      id="offers"
      className="relative overflow-hidden py-[clamp(4.5rem,9vw,6.8rem)] text-white"
    >
      <div
        aria-hidden="true"
        className="absolute inset-0 bg-[radial-gradient(ellipse_75%_55%_at_15%_20%,rgba(0,212,255,0.2),transparent_55%),linear-gradient(145deg,#050d1a_0%,#0a2547_55%,#061b36_100%)]"
      />
      <div className="relative z-[1] mx-auto w-[min(100%-3rem,1240px)]">
        <motion.div
          className="mb-[clamp(2.5rem,5vw,3.5rem)] max-w-[680px]"
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.4 }}
          transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
        >
          <p className="inline-block text-[0.74rem] font-extrabold tracking-[0.26em] text-[#8cecff] uppercase">
            Special Client Offers
          </p>
          <h2 className="font-condensed mt-1.5 mb-3 text-[clamp(3rem,6vw,5.2rem)] leading-[0.95] tracking-[0.02em] text-white uppercase">
            Unbeatable <span className="text-[#00d4ff]">Launch Offers</span> for
            Web, E-Commerce &amp; Ads
          </h2>
          <p className="max-w-[54ch] text-[1.08rem] font-medium text-[#e4f1fe]/82">
            For package details &amp; custom quotes,{" "}
            <strong className="text-white">Talk to us on WhatsApp</strong>,{" "}
            <a href={PHONE_HREF} className="text-[#8cecff] underline">
              <strong>Call Us</strong>
            </a>
            , or email <strong className="text-white">sitevavetechnologies@gmail.com</strong>.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 gap-7 lg:grid-cols-3">
          {offers.map((offer, i) => {
            const waHref = `https://wa.me/916369714414?text=${encodeURIComponent(
              offer.waText,
            )}`;
            return (
              <motion.div
                key={offer.title}
                className="flex flex-col gap-4.5 rounded-2xl border-[1.5px] border-[#8cecff]/25 bg-white/5 p-8 backdrop-blur-md"
                initial={{ opacity: 0, y: 24 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true, amount: 0.4 }}
                transition={{
                  duration: 0.7,
                  delay: i * 0.12,
                  ease: [0.22, 1, 0.36, 1],
                }}
              >
                <div className="flex items-center justify-between gap-3">
                  <div className="font-condensed grid h-13 w-13 place-items-center rounded-full bg-gradient-to-br from-[#0066ff] to-[#00d4ff] text-[1.5rem] text-white shadow-[0_8px_20px_rgba(0,102,255,0.35)]">
                    <span>{String(i + 1).padStart(2, "0")}</span>
                  </div>
                  <span className="rounded-full border border-[#00d4ff]/30 bg-[#00d4ff]/14 px-3 py-1.5 text-[0.65rem] font-extrabold tracking-[0.16em] text-[#8cecff] uppercase">
                    {offer.tag}
                  </span>
                </div>

                <div>
                  <h3 className="font-condensed mb-1 text-[2.2rem] leading-[0.95] tracking-[0.02em] text-white uppercase">
                    {offer.title}
                  </h3>
                  <div className="mb-2.5 text-[0.72rem] font-extrabold tracking-[0.18em] text-[#00d4ff] uppercase">
                    {offer.promo}
                  </div>
                  <p className="mb-4 text-[#e4f1fe]/82">{offer.text}</p>
                  <ul className="grid gap-1.5 text-[0.88rem] font-semibold text-white">
                    {offer.perks.map((perk) => (
                      <li key={perk}>✓ {perk}</li>
                    ))}
                  </ul>
                </div>

                <a
                  href={waHref}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="mt-auto inline-flex min-h-[2.55rem] items-center justify-center gap-2 rounded-full bg-gradient-to-br from-[#0066ff] via-[#1478e8] to-[#0952ab] px-5 py-2 text-[0.7rem] font-bold tracking-[0.2em] text-white uppercase shadow-[0_12px_30px_rgba(20,120,232,0.34)] transition-all duration-300 hover:-translate-y-0.5 hover:shadow-[0_18px_38px_rgba(0,102,255,0.46)]"
                >
                  Talk to us →
                </a>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
