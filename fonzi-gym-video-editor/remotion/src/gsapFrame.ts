// GSAP for Remotion (Alfonso, 2026-12-19). Remotion renders one frame at a time, so a GSAP timeline must never
// run on its own clock: build it PAUSED and seek it to the current frame. Use this for easing / bounce / springs
// (e.g. gsap.from(el, {y: 40, ease: "back.out(1.7)", duration: 0.4})); the look rules stay as in style-lab/STYLE.md.
import { useMemo } from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { gsap } from "gsap";

export function useGsapFrame(build: (tl: gsap.core.Timeline) => void, deps: unknown[] = []): void {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const tl = useMemo(() => {
    const t = gsap.timeline({ paused: true });
    build(t);
    return t;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  tl.seek(frame / fps, false);
}

// Plain-number easing without touching the DOM: ease(t01, "back.out(1.7)") -> eased 0..1 value.
export function ease(t01: number, name = "power2.out"): number {
  return gsap.parseEase(name)(Math.min(1, Math.max(0, t01)));
}
