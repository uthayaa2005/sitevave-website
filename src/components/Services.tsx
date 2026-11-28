import { motion } from "framer-motion";

const services = [
  {
    title: "Custom Business & School Websites",
    text: "Fast, authoritative websites for manufacturing, agro equipment, schools, and growing enterprises — built to earn instant customer trust.",
  },
  {
    title: "E-Commerce Websites & Online Stores",
    text: "Complete online shopping websites with product catalogs, cart & checkout, UPI / Razorpay payment gateway, inventory management, and WhatsApp order alerts.",
  },
  {
    title: "Meta WhatsApp Automation & Messaging",
    text: "Official Meta WhatsApp Business API setup with 24/7 automated customer replies, interactive product catalogs, bulk offer broadcasts, and automated order updates.",
  },
  {
    title: "Meta Ads, Google Ads & Local SEO",
    text: "Targeted Click-to-WhatsApp ads, Google shopping/search campaigns, and #1 local SEO ranking so ready-to-buy customers find and order from you first.",
  },
];

export function Services() {
  return (
    <section
      id="services"
      className="border-t border-[#08182e]/12 bg-gradient-to-b from-white via-[#f2f7fc] to-[#e4f1fe] py-[clamp(4.5rem,9vw,6.8rem)]"
    >
      <div className="mx-auto w-[min(100%-3rem,1240px)]">
        <motion.div
          className="mb-[clamp(2.5rem,5vw,3.5rem)] max-w-[680px]"
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.4 }}
          transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
        >
          <p className="inline-block text-[0.74rem] font-extrabold tracking-[0.26em] text-[#1478e8] uppercase">
            What We Deliver
          </p>
          <h2 className="font-condensed mt-1.5 mb-3 text-[clamp(3rem,6vw,5.2rem)] leading-[0.95] tracking-[0.02em] text-[#050d1a] uppercase">
            Business Sites, <span className="text-[#1478e8]">E-Commerce</span>{" "}
            &amp; WhatsApp Automation
          </h2>
          <p className="max-w-[54ch] text-[1.08rem] font-medium text-[#4b627d]">
            From industrial catalogs, school portals, and full e-commerce online
            stores to automated Meta WhatsApp messaging systems — SiteVave turns
            your digital presence into a 24/7 sales machine.
          </p>
        </motion.div>

        <div className="grid grid-cols-1 gap-6.5 lg:grid-cols-2">
          {services.map((item, i) => (
            <motion.article
              key={item.title}
              className="group relative overflow-hidden rounded-2xl border-[1.5px] border-[#1478e8]/28 bg-[#050d1a] p-8.5 text-white transition-all duration-300 before:absolute before:top-0 before:-right-[25px] before:h-full before:w-[95px] before:-skew-x-[22deg] before:bg-gradient-to-b before:from-[#1478e8] before:to-[#0a2547] before:opacity-45 before:transition-all before:duration-300 hover:-translate-y-1.5 hover:shadow-[0_22px_42px_rgba(5,13,26,0.24)] hover:before:-translate-x-2 hover:before:opacity-85"
              initial={{ opacity: 0, y: 28 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.3 }}
              transition={{
                duration: 0.65,
                delay: i * 0.08,
                ease: [0.22, 1, 0.36, 1],
              }}
            >
              <span className="font-condensed relative z-[1] mb-2.5 inline-block text-[2.6rem] leading-none text-[#00d4ff]">
                0{i + 1}
              </span>
              <h3 className="font-condensed relative z-[1] mb-2 text-[2.15rem] leading-[0.95] tracking-[0.02em] text-white uppercase">
                {item.title}
              </h3>
              <p className="relative z-[1] max-w-[42ch] text-[#e4f1fe]/82">
                {item.text}
              </p>
            </motion.article>
          ))}
        </div>
      </div>
    </section>
  );
}
