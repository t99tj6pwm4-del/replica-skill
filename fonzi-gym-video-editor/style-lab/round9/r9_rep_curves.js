// GSAP curves for round 9 item 3 (rep counter). Paused timeline sought per frame (as remotion/src/gsapFrame.ts).
// usage: node r9_rep_curves.js '<json {fps,n,ticks:[clip-time of each rep],dur,ease}>' -> {appear:[..], prog:[..], count:[..]}
const path = require("path");
const { gsap } = require(path.resolve(__dirname, "../../remotion/node_modules/gsap"));
const p = JSON.parse(process.argv[2]);
const o = { appear: 0, prog: 1 };
const tl = gsap.timeline({ paused: true });
tl.to(o, { appear: 1, duration: 0.4, ease: "power3.out" }, 0.1);
for (const t of p.ticks) { tl.set(o, { prog: 0 }, t).to(o, { prog: 1, duration: p.dur, ease: p.ease }, t); }
const out = { appear: [], prog: [], count: [] };
for (let k = 0; k < p.n; k++) {
  tl.seek(k / p.fps, false);
  out.appear.push(o.appear); out.prog.push(o.prog);
  out.count.push(p.ticks.filter(t => t <= k / p.fps + 1e-6).length);
}
console.log(JSON.stringify(out));
