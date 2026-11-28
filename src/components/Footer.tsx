const WHATSAPP_URL =
  "https://wa.me/916369714414?text=Hi%20SiteVave%2C%20I%20would%20like%20to%20know%20the%20pricing%20and%20offer%20details%20for%20a%20website%20%2F%20WhatsApp%20automation.";
const PHONE_HREF = "tel:+916369714414";
const EMAIL_HREF = "mailto:sitevavetechnologies@gmail.com";

export function Footer() {
  return (
    <footer className="border-t-2 border-[#1478e8]/35 bg-[#050d1a] py-11 text-center text-[#e4f1fe]/78">
      <div className="mx-auto grid w-[min(100%-3rem,1240px)] justify-items-center gap-3">
        <div className="inline-flex items-center rounded-xl bg-white px-4.5 py-2 shadow-[0_10px_25px_rgba(0,0,0,0.25)]">
          <img src="/logo.png" alt="SiteVave" className="h-11 w-auto" />
        </div>
        <p className="text-[0.76rem] font-bold tracking-[0.28em] text-[#8cecff] uppercase">
          Build • Design • Grow
        </p>
        <div className="flex flex-wrap items-center justify-center gap-3 text-[0.88rem] font-bold text-white">
          <a
            href={WHATSAPP_URL}
            target="_blank"
            rel="noopener noreferrer"
            className="transition-colors hover:text-[#00d4ff]"
          >
            💬 Talk to us
          </a>
          <span>•</span>
          <a
            href={PHONE_HREF}
            className="transition-colors hover:text-[#00d4ff]"
          >
            📞 Call Us
          </a>
          <span>•</span>
          <a
            href={EMAIL_HREF}
            className="transition-colors hover:text-[#00d4ff]"
          >
            ✉️ sitevavetechnologies@gmail.com
          </a>
        </div>
        <p className="text-[0.88rem]">
          © {new Date().getFullYear()} SiteVave. High-converting websites,
          e-commerce stores &amp; Meta WhatsApp automation.
        </p>
      </div>

      {/* Floating WhatsApp "Talk to us" Button with Jump Animation */}
      <a
        href={WHATSAPP_URL}
        target="_blank"
        rel="noopener noreferrer"
        className="animate-whatsapp-jump fixed right-6 bottom-6 z-[90] inline-flex items-center gap-3 rounded-2xl border border-white/25 bg-[#767a7e]/92 py-2 pr-4.5 pl-2.5 text-white shadow-[0_10px_28px_rgba(5,13,26,0.25)] backdrop-blur-md transition-all duration-250 hover:-translate-y-1 hover:scale-105 hover:bg-[#5f6469]/96 hover:[animation-play-state:paused]"
        aria-label="Talk to us on WhatsApp"
      >
        <span
          className="inline-flex h-[38px] w-[38px] shrink-0 items-center justify-center rounded-[10px] bg-gradient-to-b from-[#4cd964] via-[#25d366] to-[#1da851] shadow-[0_3px_8px_rgba(37,211,102,0.35)]"
          aria-hidden="true"
        >
          <svg
            viewBox="0 0 32 32"
            fill="none"
            xmlns="http://www.w3.org/2000/svg"
            className="h-6 w-6"
          >
            <path
              d="M16.004 5.333C10.111 5.333 5.333 10.095 5.333 15.97c0 2.01.56 3.97 1.62 5.668L5.333 26.667l5.188-1.577a10.67 10.67 0 0 0 5.483 1.516c5.893 0 10.663-4.762 10.663-10.636 0-5.875-4.77-10.637-10.663-10.637Z"
              stroke="#ffffff"
              strokeWidth="2.1"
              strokeLinecap="round"
              strokeLinejoin="round"
            />
            <path
              d="M12.92 11.42c-.24-.53-.49-.54-.72-.55-.19-.01-.4-.01-.61-.01-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.15 3.09 1.31 3.3.16.21 2.22 3.55 5.48 4.83 2.71 1.07 3.26.86 3.85.8.59-.05 1.9-.77 2.17-1.52.27-.75.27-1.39.19-1.52-.08-.13-.29-.21-.61-.37-.32-.16-1.9-.94-2.19-1.05-.29-.11-.51-.16-.72.16-.21.32-.83 1.05-1.02 1.26-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.58-1.59-.95-.85-1.6-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.7-1.74-.99-2.37Z"
              fill="#ffffff"
            />
          </svg>
        </span>
        <span className="text-[1.05rem] font-bold tracking-[-0.01em] text-white">
          Talk to us
        </span>
      </a>
    </footer>
  );
}
