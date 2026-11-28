import { motion } from "framer-motion";

const links = [
  { href: "#services", label: "Services" },
  { href: "#offers", label: "Offers" },
  { href: "#work", label: "Our Websites" },
  { href: "#contact", label: "Contact" },
];

const WHATSAPP_URL =
  "https://wa.me/916369714414?text=Hi%20SiteVave%2C%20I%20would%20like%20to%20know%20the%20pricing%20and%20offer%20details%20for%20a%20website%20%2F%20WhatsApp%20automation.";
const PHONE_HREF = "tel:+916369714414";

export function Navbar() {
  return (
    <motion.header
      className="fixed inset-x-0 top-0 z-50 border-b border-[#1478e8]/12 bg-white/86 py-3.5 backdrop-blur-md"
      initial={{ y: -24, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
    >
      <div className="mx-auto flex w-[min(100%-3rem,1240px)] items-center justify-between gap-6">
        <div className="flex items-center gap-5">
          <a
            href="#top"
            className="inline-flex items-center"
            aria-label="SiteVave home"
          >
            <img src="/logo.png" alt="SiteVave" className="h-11 w-auto" />
          </a>
        </div>

        <nav
          className="hidden items-center gap-10 text-[0.74rem] font-bold tracking-[0.22em] text-[#08182e] uppercase lg:flex"
          aria-label="Primary"
        >
          {links.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="relative transition-colors duration-250 hover:text-[#1478e8] after:absolute after:-bottom-1.5 after:left-0 after:h-0.5 after:w-full after:origin-left after:scale-x-0 after:rounded-sm after:bg-gradient-to-r after:from-[#00d4ff] after:to-[#1478e8] after:transition-transform after:duration-300 hover:after:scale-x-100"
            >
              {link.label}
            </a>
          ))}
        </nav>

        <div className="flex items-center gap-3.5">
          <a
            href={PHONE_HREF}
            className="hidden rounded-full border border-[#1478e8]/26 bg-[#1478e8]/10 px-3.5 py-1.5 text-[0.66rem] font-extrabold tracking-[0.16em] text-[#1478e8] uppercase lg:inline-block"
          >
            📞 Call Us
          </a>
          <a
            href={WHATSAPP_URL}
            target="_blank"
            rel="noopener noreferrer"
            className="inline-flex min-h-[2.55rem] items-center justify-center gap-2 rounded-full bg-gradient-to-br from-[#0066ff] via-[#1478e8] to-[#0952ab] px-5 py-2 text-[0.7rem] font-bold tracking-[0.2em] text-white uppercase shadow-[0_12px_30px_rgba(20,120,232,0.34)] transition-all duration-300 hover:-translate-y-0.5 hover:shadow-[0_18px_38px_rgba(0,102,255,0.46)]"
          >
            WhatsApp Us →
          </a>
        </div>
      </div>
    </motion.header>
  );
}
