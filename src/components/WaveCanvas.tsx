import { useEffect, useRef } from "react";

/** Animated wave field in pure SiteVave Logo Shades (Ice White, Bright Cyan, Cerulean Blue & Royal Blue) */
export function WaveCanvas({ className = "" }: { className?: string }) {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let frame = 0;
    let raf = 0;
    let width = 0;
    let height = 0;

    const resize = () => {
      const parent = canvas.parentElement;
      if (!parent) return;
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = parent.clientWidth;
      height = parent.clientHeight;
      canvas.width = width * dpr;
      canvas.height = height * dpr;
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    const drawWave = (
      yBase: number,
      amp: number,
      length: number,
      speed: number,
      color: string,
      alpha: number,
    ) => {
      ctx.beginPath();
      ctx.moveTo(0, height);
      for (let x = 0; x <= width; x += 4) {
        const y =
          yBase +
          Math.sin(x / length + frame * speed) * amp +
          Math.sin(x / (length * 1.7) + frame * speed * 0.7) * (amp * 0.35);
        ctx.lineTo(x, y);
      }
      ctx.lineTo(width, height);
      ctx.closePath();
      ctx.fillStyle = color;
      ctx.globalAlpha = alpha;
      ctx.fill();
      ctx.globalAlpha = 1;
    };

    const render = () => {
      ctx.clearRect(0, 0, width, height);

      const g = ctx.createLinearGradient(0, 0, width, height);
      g.addColorStop(0, "#ffffff");
      g.addColorStop(0.5, "#eef7ff");
      g.addColorStop(1, "#dbeeff");
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, width, height);

      drawWave(height * 0.52, 26, 190, 0.018, "#8cecff", 0.38);
      drawWave(height * 0.64, 34, 150, 0.022, "#00d4ff", 0.28);
      drawWave(height * 0.75, 40, 125, 0.016, "#1478e8", 0.22);
      drawWave(height * 0.86, 46, 105, 0.02, "#0066ff", 0.18);

      frame += 1;
      raf = requestAnimationFrame(render);
    };

    resize();
    render();
    window.addEventListener("resize", resize);
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("resize", resize);
    };
  }, []);

  return <canvas ref={canvasRef} className={className} aria-hidden="true" />;
}
