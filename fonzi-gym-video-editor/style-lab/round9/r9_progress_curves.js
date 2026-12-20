// GSAP curves for round 9 item 2 (progress indicator). Paused timelines sought frame by frame (as remotion/src/gsapFrame.ts does).
// usage: node r9_progress_curves.js '<json {fps,n,beats:[clip-time beat list],P}>' -> {appear:[..], pulse:[..]} per frame
const path = require("path");
const { gsap } = require(path.resolve(__dirname, "../../remotion/node_modules/gsap"));
const p = JSON.parse(process.argv[2]);
const o = { appear: 0, pulse: 0 };
const tl = gsap.timeline({ paused: true });
tl.to(o, { appear: 1, duration: 0.45, ease: "power3.out" }, 0.1);
for (const b of p.beats) {   // pulse 0->1 fast on the beat, back to 0 before the next
  tl.to(o, { pulse: 1, duration: 0.07, ease: "power2.out" }, b).to(o, { pulse: 0, duration: p.P - 0.12, ease: "power2.inOut" }, b + 0.07);
}
const out = { appear: [], pulse: [] };
for (let k = 0; k < p.n; k++) { tl.seek(k / p.fps, false); out.appear.push(o.appear); out.pulse.push(o.pulse); }
console.log(JSON.stringify(out));
