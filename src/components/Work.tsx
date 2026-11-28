import { motion } from "framer-motion";

const WHATSAPP_URL =
  "https://wa.me/916369714414?text=Hi%20SiteVave%2C%20I%20would%20like%20to%20know%20the%20pricing%20and%20offer%20details%20for%20a%20website%20%2F%20WhatsApp%20automation.";

const liveProjects = [
  {
    name: "BS Agro Equipments",
    url: "https://www.bsagroequipments.com/",
    domain: "www.bsagroequipments.com",
    category: "Agricultural & Industrial Machinery",
    description:
      "Full-scale product showcase website engineered for BS Agro Equipments featuring agricultural machinery, power weeders, chaff cutters, and direct dealer/farmer inquiry funnels.",
    tone: "Product Catalog · Direct WhatsApp Leads · SEO Ranked",
    badge: "LIVE WEBSITE",
    bgClass:
      "bg-[radial-gradient(circle_at_20%_25%,rgba(0,212,255,0.45),transparent_45%),linear-gradient(135deg,#050d1a_0%,#0a2e5c_58%,#1478e8_100%)]",
  },
  {
    name: "Vinayaga School Morepalayam",
    url: "https://www.vinayagaschoolmorepalayam.com/",
    domain: "www.vinayagaschoolmorepalayam.com",
    category: "Educational Institution Portal",
    description:
      "Modern institutional website built for Vinayaga Matriculation School in Morepalayam showcasing admissions, academic excellence, campus infrastructure, and student achievements.",
    tone: "Admissions Portal · Mobile Responsive · Fast UI",
    badge: "LIVE WEBSITE",
    bgClass:
      "bg-[radial-gradient(circle_at_80%_25%,rgba(140,236,255,0.4),transparent_42%),linear-gradient(150deg,#08182e_0%,#1478e8_60%,#00d4ff_100%)]",
  },
];

const inProgressProjects = [
  {
    title: "E-Commerce Online Store",
    status: "UNDER DEVELOPMENT",
    detail:
      "Full online shopping store with product catalog, UPI/Card payment gateway, and automated WhatsApp order notifications.",
  },
  {
    title: "Meta WhatsApp Automation CRM",
    status: "IN PROGRESS",
    detail:
      "24/7 automated customer reply bot, catalog broadcasting, and instant lead capture system for local businesses.",
  },
  {
    title: "Upcoming Business Portals",
    status: "LAUNCHING SOON",
    detail:
      "More custom business websites and high-converting digital ad funnels are currently under active development.",
  },
];

export function Work() {
  return (
    <section
      id="work"
      className="bg-[#f2f7fc] py-[clamp(4.5rem,9vw,6.8rem)]"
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
            Live Client Portfolio
          </p>
          <h2 className="font-condensed mt-1.5 mb-3 text-[clamp(3rem,6vw,5.2rem)] leading-[0.95] tracking-[0.02em] text-[#050d1a] uppercase">
            Websites we built{" "}
            <span className="text-[#1478e8]">that bring real customers</span>
          </h2>
          <p className="max-w-[54ch] text-[1.08rem] font-medium text-[#4b627d]">
            Explore our live client websites{" "}
            <strong className="text-[#071527]">BS Agro Equipments</strong> and{" "}
            <strong className="text-[#071527]">
              Vinayaga School Morepalayam
            </strong>
            , plus upcoming e-commerce and automation builds currently under
            process.
          </p>
        </motion.div>

        <div className="grid gap-7">
          {liveProjects.map((project, i) => (
            <motion.a
              key={project.name}
              href={project.url}
              target="_blank"
              rel="noopener noreferrer"
              className="grid grid-cols-1 items-stretch gap-7 rounded-2xl border-[1.5px] border-[#1478e8]/18 bg-white p-5.5 shadow-[0_16px_38px_rgba(8,24,46,0.07)] transition-all duration-300 hover:border-[#1478e8] hover:shadow-[0_22px_48px_rgba(20,120,232,0.16)] lg:grid-cols-[1.25fr_1fr]"
              initial={{ opacity: 0, y: 30 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.25 }}
              transition={{
                duration: 0.7,
                delay: i * 0.1,
                ease: [0.22, 1, 0.36, 1],
              }}
              whileHover={{ y: -4 }}
            >
              <div
                className={`relative flex min-h-[240px] flex-col justify-between overflow-hidden rounded-xl px-5.5 py-5 ${project.bgClass}`}
              >
                <div className="relative z-[2] flex items-center justify-between gap-3">
                  <span className="rounded-full border border-white/30 bg-white/16 px-3 py-1 text-[0.64rem] font-extrabold tracking-[0.16em] text-white uppercase backdrop-blur-sm">
                    {project.badge}
                  </span>
                  <span className="text-[0.74rem] font-bold tracking-[0.06em] text-[#8cecff]">
                    {project.domain}
                  </span>
                </div>
                <div className="relative z-[2] flex items-center gap-3 rounded-lg border border-[#8cecff]/30 bg-[#050d1a]/72 px-3.5 py-2.5">
                  <div className="flex gap-1.5">
                    <span className="h-2 w-2 rounded-full bg-[#00d4ff]" />
                    <span className="h-2 w-2 rounded-full bg-[#1478e8]" />
                    <span className="h-2 w-2 rounded-full bg-white" />
                  </div>
                  <div className="truncate text-[0.78rem] font-semibold text-white">
                    {project.url}
                  </div>
                </div>
                <span className="font-condensed relative z-[2] text-[3.1rem] leading-[0.85] text-white/22 uppercase">
                  0{i + 1} / {project.name.split(" ")[0]}
                </span>
              </div>

              <div className="flex flex-col justify-center gap-2 px-2 py-3">
                <div className="text-[0.7rem] font-extrabold tracking-[0.2em] text-[#1478e8] uppercase">
                  {project.category}
                </div>
                <h3 className="font-condensed text-[2.5rem] leading-[0.95] tracking-[0.02em] text-[#050d1a] uppercase">
                  {project.name}
                </h3>
                <p className="text-[0.98rem] leading-[1.65] text-[#4b627d]">
                  {project.description}
                </p>
                <div className="mt-2.5 flex flex-wrap items-center justify-between gap-3 border-t border-[#08182e]/12 pt-3">
                  <span className="text-[0.72rem] font-bold tracking-[0.14em] text-[#08182e] uppercase">
                    {project.tone}
                  </span>
                  <strong className="text-[0.78rem] font-extrabold tracking-[0.14em] text-[#0066ff] uppercase">
                    Visit Live Website ↗
                  </strong>
                </div>
              </div>
            </motion.a>
          ))}
        </div>

        {/* Upcoming / Under Process Section */}
        <motion.div
          className="mt-9 rounded-2xl border-[1.5px] border-[#1478e8]/35 bg-[#050d1a] p-8 text-white shadow-[0_18px_42px_rgba(5,13,26,0.16)]"
          initial={{ opacity: 0, y: 26 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.3 }}
          transition={{ duration: 0.7, delay: 0.15, ease: [0.22, 1, 0.36, 1] }}
        >
          <div className="mb-5.5 flex flex-wrap items-center justify-between gap-4 border-b border-[#8cecff]/18 pb-5.5">
            <div>
              <span className="mb-1.5 inline-block text-[0.65rem] font-extrabold tracking-[0.18em] text-[#00d4ff] uppercase">
                ⚙️ MORE PROJECTS UNDER PROCESS
              </span>
              <h3 className="font-condensed text-[2.15rem] leading-[0.95] tracking-[0.02em] text-white uppercase">
                More E-Commerce &amp; Business Websites in Progress
              </h3>
            </div>
            <a
              href={WHATSAPP_URL}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex min-h-[2.55rem] items-center justify-center gap-2 rounded-full bg-gradient-to-br from-[#0066ff] via-[#1478e8] to-[#0952ab] px-5 py-2 text-[0.7rem] font-bold tracking-[0.2em] text-white uppercase shadow-[0_12px_30px_rgba(20,120,232,0.34)] transition-all duration-300 hover:-translate-y-0.5 hover:shadow-[0_18px_38px_rgba(0,102,255,0.46)]"
            >
              Talk to us →
            </a>
          </div>

          <div className="grid grid-cols-1 gap-5 lg:grid-cols-3">
            {inProgressProjects.map((item) => (
              <div
                key={item.title}
                className="flex flex-col gap-2 rounded-xl border border-[#8cecff]/22 bg-white/5 p-5"
              >
                <span className="text-[0.64rem] font-extrabold tracking-[0.16em] text-[#8cecff] uppercase">
                  ● {item.status}
                </span>
                <h4 className="font-condensed text-[1.65rem] tracking-[0.03em] text-white uppercase">
                  {item.title}
                </h4>
                <p className="text-[0.88rem] leading-[1.55] text-[#e4f1fe]/80">
                  {item.detail}
                </p>
              </div>
            ))}
          </div>
        </motion.div>
      </div>
    </section>
  );
}
