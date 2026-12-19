// GSAP curves for round 9 item 4 (beat transitions). Paused timelines sought per frame (as remotion/src/gsapFrame.ts does).
// usage: node r9_transition_curves.js '{"fps":30}' -> {whip:[6 vals out/in smear 0..1], zoom:[...], pulse:[boost per frame 0..]}
const path = require("path");
const { gsap } = require(path.resolve(__dirname, "../../remotion/node_modules/gsap"));
const p = JSON.parse(process.argv[2]); const fps = p.fps;
const sample = (build, n, t0) => { const o = { v: 0 }; const tl = gsap.timeline({ paused: true }); build(tl, o);
  const r = []; for (let k = 0; k < n; k++) { tl.seek(t0 + k / fps, false); r.push(o.v); } return r; };
// window = 6 frames: frames 0-2 outgoing smear builds (ease in), frames 3-5 incoming smear dies away (ease out)
const E = (n) => gsap.parseEase(n);
// frames 0-2 outgoing: smear u=(k+1)/3 through ease-in; frames 3-5 incoming: 1 - ease-out((k-3+1)/3) mirrored (first frame full, last ~0)
const smear = (ein, eout) => { const r = []; for (let k = 0; k < 3; k++) r.push(E(ein)((k + 1) / 3)); for (let k = 0; k < 3; k++) r.push(1 - E(eout)(k / 3)); return r; };
const out = { whip: smear("power3.in", "power3.out"), zoom: smear("power2.in", "power2.out"),
  // 3-frame glow pulse: boost jumps to peak on frame 1, falls back to 0 by the end of frame 3
  pulse: sample((tl, o) => { o.v = 0; tl.to(o, { v: 1, duration: 1 / fps, ease: "power2.out" }, 0).to(o, { v: 0, duration: 2 / fps, ease: "power2.in" }, 1 / fps); }, 5, 0) };
console.log(JSON.stringify(out));
