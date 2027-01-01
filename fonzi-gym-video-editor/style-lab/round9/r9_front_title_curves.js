// GSAP curves for round 9 item 1 (front-only title). Paused timelines sought frame by frame, as remotion/src/gsapFrame.ts does.
// usage: node r9_front_title_curves.js '<json {fps,n,b1,b2,hold_end}>'  -> JSON {a:[..],b:[..],c:[..]} per frame
const path = require("path");
const { gsap } = require(path.resolve(__dirname, "../../remotion/node_modules/gsap"));
const p = JSON.parse(process.argv[2]);
const out = { a: [], b: [], c: [] };
const mk = (build) => { const o = {}; const tl = gsap.timeline({ paused: true }); build(tl, o); return { o, tl }; };
// a: accent line width 0..1 drawing in from the centre on beat b2
const A = mk((tl, o) => { o.line = 0; tl.to(o, { line: 1, duration: 0.4, ease: "power3.out" }, p.b2); });
// b: words drift 14 px in opposite directions over the hold (first up, last down), slow in-out
const B = mk((tl, o) => { o.d = 0; tl.to(o, { d: 14, duration: p.hold_end - p.b1, ease: "sine.inOut" }, p.b1); });
// c: words pop in one by one, back.out
const C = mk((tl, o) => {
  o.s1 = 0; o.a1 = 0; o.s2 = 0; o.a2 = 0;
  tl.to(o, { s1: 1, duration: 0.45, ease: "back.out(2.2)" }, p.b1).to(o, { a1: 1, duration: 0.08, ease: "none" }, p.b1);
  tl.to(o, { s2: 1, duration: 0.45, ease: "back.out(2.2)" }, p.b2).to(o, { a2: 1, duration: 0.08, ease: "none" }, p.b2);
});
for (let k = 0; k < p.n; k++) {
  const t = k / p.fps;
  A.tl.seek(t, false); B.tl.seek(t, false); C.tl.seek(t, false);
  const cp = (o) => Object.fromEntries(Object.entries(o).filter(([k]) => k !== "_gsap")); out.a.push(cp(A.o)); out.b.push(cp(B.o)); out.c.push(cp(C.o));
}
console.log(JSON.stringify(out));
