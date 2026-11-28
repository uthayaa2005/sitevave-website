import { useState, type FormEvent } from "react";
import { motion } from "framer-motion";

const WHATSAPP_URL =
  "https://wa.me/916369714414?text=Hi%20SiteVave%2C%20I%20would%20like%20to%20know%20the%20pricing%20and%20offer%20details%20for%20a%20website%20%2F%20WhatsApp%20automation.";
const PHONE_HREF = "tel:+916369714414";
const EMAIL_HREF = "mailto:sitevavetechnologies@gmail.com";

export function Contact() {
  const [name, setName] = useState("");
  const [phone, setPhone] = useState("");
  const [project, setProject] = useState("");

  const onSubmit = (e: FormEvent) => {
    e.preventDefault();
    const message = `Hi SiteVave,\nName: ${name}\nPhone: ${phone}\nRequirement: ${project}\nPlease share the pricing and offer details.`;
    const waUrl = `https://wa.me/916369714414?text=${encodeURIComponent(message)}`;
    window.open(waUrl, "_blank", "noopener,noreferrer");
  };

  return (
    <section
      id="contact"
      className="bg-gradient-to-b from-[#f2f7fc] to-[#e4f1fe] py-[clamp(4.5rem,9vw,6.8rem)]"
    >
      <div className="mx-auto grid w-[min(100%-3rem,1240px)] grid-cols-1 items-start gap-[clamp(2rem,5vw,3.5rem)] rounded-3xl border-2 border-[#1478e8]/35 bg-[#050d1a] p-[clamp(2rem,5vw,3.5rem)] text-white shadow-[0_28px_60px_rgba(5,13,26,0.25)] lg:grid-cols-[1.05fr_0.95fr]">
        <motion.div
          initial={{ opacity: 0, y: 24 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.35 }}
          transition={{ duration: 0.7, ease: [0.22, 1, 0.36, 1] }}
        >
          <p className="inline-block text-[0.74rem] font-extrabold tracking-[0.26em] text-[#8cecff] uppercase">
            Get Pricing &amp; Launch Offer
          </p>
          <h2 className="font-condensed mt-1.5 mb-3.5 text-[clamp(2.8rem,5vw,4.4rem)] leading-[0.95] tracking-[0.02em] text-white uppercase">
            For price &amp; details, contact us on WhatsApp or Call Us
          </h2>
          <p className="max-w-[54ch] text-[1.08rem] font-medium text-[#e4f1fe]/82">
            Want a high-performing website like{" "}
            <strong className="text-white">BS Agro Equipments</strong> or{" "}
            <strong className="text-white">Vinayaga School Morepalayam</strong>,
            a custom <strong className="text-white">E-Commerce Online Store</strong>
            , or <strong className="text-white">Meta WhatsApp Automation</strong>
            ? Reach out directly for instant pricing.
          </p>

          <div className="mt-5.5 grid grid-cols-1 gap-3.5 sm:grid-cols-3">
            <a
              href={WHATSAPP_URL}
              target="_blank"
              rel="noopener noreferrer"
              className="flex flex-col gap-1 rounded-xl border border-[#00d4ff]/30 bg-white/6 px-4 py-3.5 transition-all duration-250 hover:-translate-y-1 hover:border-[#00d4ff]"
            >
              <span className="text-[0.6rem] font-extrabold tracking-[0.16em] text-[#8cecff] uppercase">
                WHATSAPP
              </span>
              <strong className="text-[0.96rem] text-white">Talk to us</strong>
              <span className="text-[0.7rem] font-bold text-[#00d4ff]">
                Click to Chat Now ↗
              </span>
            </a>

            <a
              href={PHONE_HREF}
              className="flex flex-col gap-1 rounded-xl border border-[#00d4ff]/30 bg-white/6 px-4 py-3.5 transition-all duration-250 hover:-translate-y-1 hover:border-[#00d4ff]"
            >
              <span className="text-[0.6rem] font-extrabold tracking-[0.16em] text-[#8cecff] uppercase">
                DIRECT CALL
              </span>
              <strong className="text-[0.96rem] text-white">Call Us</strong>
              <span className="text-[0.7rem] font-bold text-[#00d4ff]">
                Tap to Call Now ↗
              </span>
            </a>

            <a
              href={EMAIL_HREF}
              className="flex flex-col gap-1 rounded-xl border border-[#00d4ff]/30 bg-white/6 px-4 py-3.5 transition-all duration-250 hover:-translate-y-1 hover:border-[#00d4ff]"
            >
              <span className="text-[0.6rem] font-extrabold tracking-[0.16em] text-[#8cecff] uppercase">
                OFFICIAL EMAIL
              </span>
              <strong className="text-[0.96rem] break-words text-white">
                sitevavetechnologies@gmail.com
              </strong>
              <span className="text-[0.7rem] font-bold text-[#00d4ff]">
                Send Email Inquiry ↗
              </span>
            </a>
          </div>

          <ul className="mt-6 grid gap-3">
            {[
              "For pricing & custom packages, message on WhatsApp or Call Us",
              "Meta WhatsApp Automation: 24/7 auto-reply, catalog & order alerts",
              "Free domain, SSL, payment gateway setup & 7-day rapid delivery",
            ].map((item) => (
              <li
                key={item}
                className="relative pl-6 text-[0.92rem] font-semibold text-white before:absolute before:top-[0.55em] before:left-0 before:h-[0.55rem] before:w-[0.55rem] before:rounded-full before:bg-[#00d4ff]"
              >
                {item}
              </li>
            ))}
          </ul>
        </motion.div>

        <motion.form
          className="grid gap-4.5 rounded-2xl border border-[#8cecff]/22 bg-white/5 p-7.5"
          onSubmit={onSubmit}
          initial={{ opacity: 0, y: 28 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.3 }}
          transition={{ duration: 0.75, delay: 0.1, ease: [0.22, 1, 0.36, 1] }}
        >
          <div className="font-condensed text-[1.75rem] tracking-[0.06em] text-white uppercase">
            SEND INQUIRY DIRECTLY TO WHATSAPP
          </div>
          <label className="grid gap-2 text-[0.72rem] font-bold tracking-[0.2em] text-[#8cecff] uppercase">
            Your Name
            <input
              name="name"
              type="text"
              required
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="Enter your name"
              className="w-full rounded-lg border border-[#8cecff]/28 bg-[#050d1a]/65 px-4 py-3.5 text-[0.95rem] font-normal tracking-normal text-white normal-case transition-all focus:border-[#00d4ff] focus:ring-3 focus:ring-[#00d4ff]/22 focus:outline-none"
            />
          </label>
          <label className="grid gap-2 text-[0.72rem] font-bold tracking-[0.2em] text-[#8cecff] uppercase">
            Your Phone / WhatsApp Number
            <input
              name="phone"
              type="tel"
              required
              value={phone}
              onChange={(e) => setPhone(e.target.value)}
              placeholder="Enter your mobile number"
              className="w-full rounded-lg border border-[#8cecff]/28 bg-[#050d1a]/65 px-4 py-3.5 text-[0.95rem] font-normal tracking-normal text-white normal-case transition-all focus:border-[#00d4ff] focus:ring-3 focus:ring-[#00d4ff]/22 focus:outline-none"
            />
          </label>
          <label className="grid gap-2 text-[0.72rem] font-bold tracking-[0.2em] text-[#8cecff] uppercase">
            Website / E-Commerce / WhatsApp Automation Needed
            <textarea
              name="project"
              rows={4}
              required
              value={project}
              onChange={(e) => setProject(e.target.value)}
              placeholder="Tell us if you need a Business Website, E-Commerce Store, Meta WhatsApp Automation, or Digital Ads..."
              className="w-full resize-y rounded-lg border border-[#8cecff]/28 bg-[#050d1a]/65 px-4 py-3.5 text-[0.95rem] font-normal tracking-normal text-white normal-case transition-all focus:border-[#00d4ff] focus:ring-3 focus:ring-[#00d4ff]/22 focus:outline-none"
            />
          </label>
          <button
            type="submit"
            className="inline-flex min-h-[3.1rem] w-full cursor-pointer items-center justify-center gap-3.5 rounded-full bg-gradient-to-br from-[#0066ff] via-[#1478e8] to-[#0952ab] px-7.5 py-3.5 text-[0.76rem] font-bold tracking-[0.2em] text-white uppercase shadow-[0_12px_30px_rgba(20,120,232,0.34)] transition-all duration-300 hover:-translate-y-0.5 hover:shadow-[0_18px_38px_rgba(0,102,255,0.46)]"
          >
            <span>Send on WhatsApp</span>
            <span aria-hidden="true">→</span>
          </button>
          <div className="text-center text-[0.82rem] text-[#e4f1fe]/82">
            Or email us directly at{" "}
            <a href={EMAIL_HREF} className="text-[#00d4ff] underline">
              sitevavetechnologies@gmail.com
            </a>
          </div>
        </motion.form>
      </div>
    </section>
  );
}
