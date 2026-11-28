import { motion } from "framer-motion";
import { WaveCanvas } from "./WaveCanvas";

const WHATSAPP_URL =
  "https://wa.me/916369714414?text=Hi%20SiteVave%2C%20I%20would%20like%20to%20know%20the%20pricing%20and%20offer%20details%20for%20a%20website%20%2F%20WhatsApp%20automation.";
const PHONE_HREF = "tel:+916369714414";

export function Hero() {
  return (
    <section
      id="top"
      className="relative flex min-h-[100svh] items-center overflow-hidden bg-[radial-gradient(circle_at_25%_30%,#ffffff_0%,#eef6ff_52%,#dcecfc_100%)] pt-28 pb-14"
    >
      <WaveCanvas className=" absolute inset-0 z-0 h-full w-full opacity-90" />

      {/* Diagonal Deep Navy / Electric Blue Slash */}
      <div
        aria-hidden="true"
        className="absolute -top-[12%] -bottom-[12%] left-[43%] z-[1] w-[31%] -skew-x-[23deg] border-r-2 border-l-2 border-r-[#1478e8]/35 border-l-[#00d4ff]/35 bg-gradient-to-b from-[#06162e] via-[#0b2c59] to-[#051020] shadow-[-24px_0_60px_rgba(6,22,46,0.18),24px_0_60px_rgba(6,22,46,0.18)]"
      />

      {/* Giant Outlined Background Ghost Typography */}
      <div
        aria-hidden="true"
        className="pointer-events-none absolute top-[53%] left-[61%] z-[2] flex -translate-x-1/2 -translate-y-1/2 flex-col items-center leading-[0.78] select-none"
      >
        <span className="font-condensed text-[clamp(10rem,22vw,23rem)] tracking-[0.02em] whitespace-nowrap text-transparent uppercase [-webkit-text-stroke:1.6px_rgba(140,236,255,0.28)]">
          OFFER
        </span>
        <span className="font-condensed -mt-[0.04em] text-[clamp(6.5rem,14.5vw,15rem)] tracking-[0.02em] whitespace-nowrap text-transparent uppercase opacity-72 [-webkit-text-stroke:1.6px_rgba(140,236,255,0.28)]">
          GROWTH
        </span>
      </div>

      <div className="relative z-[5] mx-auto grid w-[min(100%-3rem,1240px)] grid-cols-1 items-center gap-10 lg:grid-cols-[1.05fr_1.2fr_0.45fr] lg:gap-7">
        {/* Left Column: Customer-Converting Offer Headline */}
        <motion.div
          className="flex flex-col items-start"
          initial={{ opacity: 0, y: 24 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, ease: [0.22, 1, 0.36, 1] }}
        >
          <div className="text-[0.72rem] leading-[1.65] font-extrabold tracking-[0.28em] text-[#08182e] uppercase">
            LIMITED-TIME
            <br />
            BUSINESS
            <br />
            OFFER
          </div>
          <div className="mt-3 mb-5 h-0.5 w-9.5 bg-[#1478e8]" />

          <h1 className="mb-5 flex flex-col leading-[0.88]">
            <span className="font-condensed bg-gradient-to-r from-[#0066ff] via-[#1478e8] to-[#00d4ff] bg-clip-text text-[clamp(4.5rem,9.2vw,8.6rem)] tracking-[0.015em] text-transparent uppercase">
              GET MORE
            </span>
            <span className="font-condensed text-[clamp(4.3rem,8.8vw,8.2rem)] tracking-[0.015em] text-[#050d1a] uppercase drop-shadow-[0_10px_28px_rgba(8,24,46,0.08)]">
              CUSTOMERS NOW
            </span>
          </h1>

          <p className="mb-7 max-w-[44ch] text-[0.75rem] leading-[1.85] font-bold tracking-[0.2em] text-[#4b627d] uppercase">
            LAUNCH YOUR BUSINESS WEBSITE, E-COMMERCE STORE + META WHATSAPP
            AUTOMATION.
            <br />
            ONLINE PAYMENTS, 24/7 AUTO-REPLY MESSAGING, DIGITAL ADS &amp; SEO.
            <br />
            TURN VISITORS INTO INSTANT ORDERS &amp; SALES IN 7 DAYS.
          </p>

          <div className="flex flex-wrap items-center gap-3.5">
            <a
              href={WHATSAPP_URL}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex min-h-[3.1rem] items-center justify-center gap-3.5 rounded-full bg-gradient-to-br from-[#0066ff] via-[#1478e8] to-[#0952ab] px-7.5 py-3.5 text-[0.76rem] font-bold tracking-[0.2em] text-white uppercase shadow-[0_12px_30px_rgba(20,120,232,0.34)] transition-all duration-300 hover:-translate-y-0.5 hover:shadow-[0_18px_38px_rgba(0,102,255,0.46)]"
            >
              <span>Talk to us</span>
              <span aria-hidden="true">→</span>
            </a>
            <a
              href={PHONE_HREF}
              className="inline-flex min-h-[3.1rem] items-center justify-center gap-3.5 rounded-full border-[1.5px] border-[#1478e8]/28 bg-white/82 px-7.5 py-3.5 text-[0.76rem] font-bold tracking-[0.2em] text-[#08182e] uppercase shadow-[0_6px_20px_rgba(8,24,46,0.06)] backdrop-blur-md transition-all duration-300 hover:-translate-y-0.5 hover:border-[#050d1a] hover:bg-[#050d1a] hover:text-white"
            >
              📞 Call Us
            </a>
          </div>
        </motion.div>

        {/* Center Column: Interactive Growth & Offer Visual Dashboard */}
        <motion.div
          className="flex min-h-[430px] items-center justify-center"
          initial={{ opacity: 0, scale: 0.94, y: 28 }}
          animate={{ opacity: 1, scale: 1, y: 0 }}
          transition={{ duration: 0.9, delay: 0.15, ease: [0.22, 1, 0.36, 1] }}
        >
          <div className="relative w-[min(510px,100%)] rotate-[4deg] overflow-hidden rounded-3xl border-2 border-[#8cecff]/45 bg-gradient-to-br from-[#071224] to-[#030914] px-8 py-7.5 text-white shadow-[0_12px_0_#1478e8,0_38px_60px_rgba(5,13,26,0.48)] transition-transform duration-500 hover:scale-[1.02] hover:rotate-[9deg] lg:rotate-[14deg]">
            <div className="mb-4.5 flex items-center justify-between">
              <span className="rounded-full bg-gradient-to-r from-[#0066ff] to-[#00d4ff] px-3.5 py-1.5 text-[0.64rem] font-extrabold tracking-[0.2em] text-white uppercase">
                ⚡ SPECIAL CLIENT OFFER
              </span>
              <span className="font-condensed text-[1.45rem] tracking-[0.1em] text-[#8cecff]">
                ALL-IN-ONE BUNDLE
              </span>
            </div>

            {/* Visual Web + E-Commerce + WhatsApp Automation Engine Preview */}
            <div className="mb-4.5 flex flex-col gap-3.5 rounded-2xl border-2 border-[#00d4ff]/45 bg-gradient-to-br from-white to-[#eef6ff] px-5 py-4 text-[#050d1a] shadow-[0_12px_28px_rgba(0,0,0,0.25)]">
              <div className="flex items-center justify-between gap-2 border-b border-[#1478e8]/14 pb-2.5">
                <div className="flex gap-1.5">
                  <span className="h-2 w-2 rounded-full bg-[#1478e8]" />
                  <span className="h-2 w-2 rounded-full bg-[#00d4ff]" />
                  <span className="h-2 w-2 rounded-full bg-[#bddbff]" />
                </div>
                <div className="rounded-full bg-[#dbeafe] px-2.5 py-1 text-[0.58rem] font-extrabold tracking-[0.16em] text-[#08182e]">
                  WEB • E-COMMERCE • WHATSAPP BOT
                </div>
                <span className="text-[0.58rem] font-extrabold tracking-[0.12em] text-[#0066ff]">
                  ● 24/7 STORE LIVE
                </span>
              </div>

              <div className="flex items-end justify-between gap-4 py-1">
                <div>
                  <span className="mb-1 inline-block text-[0.6rem] font-extrabold tracking-[0.2em] text-[#1478e8] uppercase">
                    ALL-IN-ONE SYSTEM
                  </span>
                  <div className="font-condensed text-[2.35rem] leading-[0.92] text-[#050d1a] uppercase">
                    WEB &amp; E-COM STORE
                    <br />
                    <span className="text-[#0066ff]">+ WHATSAPP AUTO-BOT</span>
                  </div>
                </div>

                {/* Rising Revenue / Leads Bar Chart */}
                <div
                  className="flex h-[76px] items-end gap-[7px] pb-0.5"
                  aria-hidden="true"
                >
                  <div className="h-7 w-[18px] rounded-t-md rounded-b-[3px] bg-gradient-to-b from-[#00d4ff] to-[#1478e8] opacity-45" />
                  <div className="h-[42px] w-[18px] rounded-t-md rounded-b-[3px] bg-gradient-to-b from-[#00d4ff] to-[#1478e8] opacity-65" />
                  <div className="h-14 w-[18px] rounded-t-md rounded-b-[3px] bg-gradient-to-b from-[#00d4ff] to-[#1478e8] opacity-85" />
                  <div className="relative flex h-[74px] w-[26px] justify-center rounded-t-md rounded-b-[3px] bg-gradient-to-b from-[#0066ff] to-[#050d1a]">
                    <span className="absolute -top-[18px] text-[0.62rem] font-extrabold tracking-[0.05em] text-[#0066ff]">
                      +340%
                    </span>
                  </div>
                </div>
              </div>

              <div className="flex w-full flex-wrap justify-center gap-1.5 border-t border-[#1478e8]/14 pt-2.5">
                <span className="rounded-full border border-[#1478e8]/22 bg-white px-2.5 py-1 text-[0.62rem] font-extrabold tracking-[0.14em] text-[#1478e8] uppercase">
                  ✓ E-COMMERCE STORE
                </span>
                <span className="rounded-full border border-[#1478e8]/22 bg-white px-2.5 py-1 text-[0.62rem] font-extrabold tracking-[0.14em] text-[#1478e8] uppercase">
                  ✓ META WHATSAPP BOT
                </span>
                <span className="rounded-full border border-[#1478e8]/22 bg-white px-2.5 py-1 text-[0.62rem] font-extrabold tracking-[0.14em] text-[#1478e8] uppercase">
                  ✓ FREE DOMAIN &amp; SEO
                </span>
              </div>
            </div>

            <div className="mb-4.5 h-3 w-full rounded-full bg-gradient-to-r from-[#00d4ff] via-[#1478e8] to-white" />

            <div className="grid grid-cols-3 gap-3.5 border-t border-[#8cecff]/18 pt-4">
              <div>
                <div className="font-condensed text-[1.7rem] leading-none text-[#8cecff]">
                  CUSTOM
                </div>
                <div className="mt-1 text-[0.6rem] font-bold tracking-[0.16em] text-white/82 uppercase">
                  WEB &amp; E-COM
                </div>
              </div>
              <div>
                <div className="font-condensed text-[1.7rem] leading-none text-[#8cecff]">
                  24/7
                </div>
                <div className="mt-1 text-[0.6rem] font-bold tracking-[0.16em] text-white/82 uppercase">
                  WHATSAPP AUTO-BOT
                </div>
              </div>
              <div>
                <div className="font-condensed text-[1.7rem] leading-none text-[#8cecff]">
                  7 DAYS
                </div>
                <div className="mt-1 text-[0.6rem] font-bold tracking-[0.16em] text-white/82 uppercase">
                  EXPRESS GO-LIVE
                </div>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Right Column: Offer Highlights & Quick Jump Cards */}
        <motion.div
          className="flex flex-row flex-wrap items-center justify-between gap-7 text-left lg:flex-col lg:items-end lg:text-right"
          initial={{ opacity: 0, x: 20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ duration: 0.8, delay: 0.25, ease: [0.22, 1, 0.36, 1] }}
        >
          <div>
            <div className="text-[0.72rem] leading-[1.65] font-extrabold tracking-[0.28em] text-[#08182e] uppercase">
              ONLINE STORES
              <br />
              AUTO CHATS
              <br />
              PROVEN FOR
              <br />
              BUSINESS
            </div>
            <div className="mt-3 mb-5 h-0.5 w-9.5 bg-[#1478e8] lg:ml-auto" />
          </div>

          <div className="flex flex-row gap-3 lg:flex-col">
            <a
              href="#offers"
              className="relative flex h-[86px] w-[112px] flex-col justify-between overflow-hidden rounded-xl border-[1.5px] border-[#1478e8]/35 bg-[#050d1a] px-3 py-2.5 text-left shadow-[0_12px_24px_rgba(5,13,26,0.18)] transition-all duration-250 after:absolute after:inset-x-0 after:bottom-0 after:h-1 after:bg-gradient-to-r after:from-[#1478e8] after:to-[#00d4ff] hover:-translate-x-1.5 hover:border-[#00d4ff]"
            >
              <span className="font-condensed text-[1.65rem] leading-none tracking-[0.04em] text-[#8cecff]">
                E-COM
              </span>
              <span className="text-[0.56rem] font-bold tracking-[0.16em] text-white/88 uppercase">
                ONLINE STORE
              </span>
            </a>
            <a
              href="#services"
              className="relative flex h-[86px] w-[112px] flex-col justify-between overflow-hidden rounded-xl border-[1.5px] border-[#1478e8]/35 bg-[#050d1a] px-3 py-2.5 text-left shadow-[0_12px_24px_rgba(5,13,26,0.18)] transition-all duration-250 after:absolute after:inset-x-0 after:bottom-0 after:h-1 after:bg-gradient-to-r after:from-[#1478e8] after:to-[#00d4ff] hover:-translate-x-1.5 hover:border-[#00d4ff]"
            >
              <span className="font-condensed text-[1.65rem] leading-none tracking-[0.04em] text-[#8cecff]">
                BOT
              </span>
              <span className="text-[0.56rem] font-bold tracking-[0.16em] text-white/88 uppercase">
                WHATSAPP API
              </span>
            </a>
            <a
              href="#work"
              className="relative flex h-[86px] w-[112px] flex-col justify-between overflow-hidden rounded-xl border-[1.5px] border-[#1478e8]/35 bg-[#050d1a] px-3 py-2.5 text-left shadow-[0_12px_24px_rgba(5,13,26,0.18)] transition-all duration-250 after:absolute after:inset-x-0 after:bottom-0 after:h-1 after:bg-gradient-to-r after:from-[#1478e8] after:to-[#00d4ff] hover:-translate-x-1.5 hover:border-[#00d4ff]"
            >
              <span className="font-condensed text-[1.65rem] leading-none tracking-[0.04em] text-[#8cecff]">
                LIVE
              </span>
              <span className="text-[0.56rem] font-bold tracking-[0.16em] text-white/88 uppercase">
                CLIENT SITES
              </span>
            </a>
          </div>

          <div className="text-[0.72rem] leading-[1.65] font-extrabold tracking-[0.28em] text-[#08182e] uppercase">
            OFFERS
            <br />
            THAT WIN
            <br />
            CUSTOMERS.
          </div>
        </motion.div>
      </div>
    </section>
  );
}
