import type { TextLook } from "./look";

export type Brand = {
  name: string;
  handle: string;
  color: string;
  textColor: string;
  darkColor: string;
  /** pop-up text colour (config/brand.json "popup_color"); white since 2026-11-23 (was gold #D4A017) */
  popupColor?: string;
};

export type CaptionWord = {
  text: string;
  start: number;
  end: number;
  highlight?: boolean;
};

export type CaptionPage = {
  start: number;
  end: number;
  words: CaptionWord[];
};

export type LowerThird = {
  from: number;
  to: number;
  title: string;
  detail?: string;
  index: number;
  total: number;
};

export type ProgressSegment = { from: number; to: number; label: string };

export type Callout = {
  from: number;
  to: number;
  text: string;
  x: number; // 0..1 of frame width — the thing being pointed at
  y: number; // 0..1 of frame height
  // optional: ring follows a moving target (absolute seconds, 0..1 coords);
  // the label stays anchored to x/y
  track?: { t: number; x: number; y: number }[];
};

export type TimedEvent = {
  from: number;
  to: number;
  kind: "punch_in" | "slow_mo" | "speed_ramp" | "cam";
  label?: string;
  /** optional position in px: cam tag (default left 56, top 232); speed_ramp / slow_mo badge: y = top,
   *  x = left edge (opt-in; absent x = the old right: 56) */
  x?: number;
  y?: number;
  /** punch_in only: which frame corners to draw ("tl" | "tr" | "bl" | "br"); absent = all four */
  corners?: ("tl" | "tr" | "bl" | "br")[];
};

export type ListCardItem = {
  from: number;
  to: number;
  title: string;
  items: string[];
  y: number; // px from the top of the 1920 frame
  compact?: boolean; // header + one row of items (~112px tall)
};

/* Pop-up cards (Alfonso, 2026-11-17): gym reels only. Times are cut seconds, y is px from the top (1920). */
export type ExerciseBarPopup = {
  from: number;
  to: number;
  title: string; // exercise name, shown in caps
  detail: string; // "4 x 12 \u2022 Press de mina"
  y: number;
};

export type FormTipPopup = {
  from: number;
  to: number;
  lift: string;
  cue: string; // English cue
  cueEs: string; // Spanish line
  strongEs?: boolean; // opt-in: bold + dark shadow on the Spanish line (absent = unchanged)
  y: number;
  x?: number; // opt-in left edge in px, to step off a bright area (absent = 108, unchanged)
};

export type ChecklistPopup = {
  from: number;
  to: number;
  items: string[]; // every lift in the video, in order
  current: number; // index of the lift on screen; items before it are done
  y: number;
  compact?: boolean; // WO-02: only previous / current / next rows (absent / false = the full list)
};

export type Popups = {
  bars: ExerciseBarPopup[];
  formTip: FormTipPopup | null;
  checklists: ChecklistPopup[];
};

export type OverlayProps = {
  fps: number;
  width: number;
  height: number;
  duration: number; // seconds
  brand: Brand;
  layout: { captionY: number; lowerThirdY: number; titleOffsetY?: number; progressY?: number };
  title: { from: number; to: number; text: string; subtitle?: string; animation?: string;
    // gold: legacy flag, ignored since 2026-11-23 (all text white); stagger: frames between words (default 4)
    gold?: boolean; stagger?: number;
    // style "fonzi_intro" (STYLE.md rule 0): the Rubik Dirt intro card is baked into the picture after the render
    // (scripts/finish_fx.py -> style_fx.py intro); Remotion draws no TitleCard. Absent = the old TitleCard.
    style?: string; introStyle?: string } | null;
  lowerThirds: LowerThird[];
  progress: ProgressSegment[];
  captions: CaptionPage[];
  callouts: Callout[];
  events: TimedEvent[];
  endCard: { from: number; to: number; text: string; subtitle?: string;
    // style "logo_drip": the dripping logo card is baked into the picture after the render (style_fx.py logo);
    // Remotion draws nothing for it. Absent = the usual SAVE THIS card.
    style?: string } | null;
  lists?: ListCardItem[];
  /** cut-time windows where the clip has its own baked-in text: nothing but a bare progress bar is drawn */
  noTextWindows?: { from: number; to: number }[];
  /** false = progress bar without the segment name under it */
  progressLabels?: boolean;
  /** cut-time windows where only the progress label text is blanked (the thin line stays) */
  progressLabelHide?: { from: number; to: number }[];
  progressLineHide?: { from: number; to: number }[];
  /** Alfonso 2026-12-19 (round 9, r9-2b): "dots" = one white dot per lift (done filled, current pulses on the beat), no label;
   *  absent / "line" = the thin white segmented line + label */
  progressStyle?: "line" | "dots";
  /** dots only: "top" row (old) or "left" vertical column at the left edge */
  progressPosition?: "top" | "left";
  /** Round 9 rep counter (kept 2026-12-19): style "number" (big number + REP) or "ticks" (row of ticks + number);
   *  one window per lift, `ticks` = cut-time seconds of each rep; x / y hand-set clear of his face */
  repCounter?: { style: "number" | "ticks"; windows: { from: number; to: number; total: number; ticks: number[]; x?: number; y?: number }[] };
  /** song beat grid in cut time (cut_map.json beat): period s, phase s; drives the dot pulse */
  beat?: { period: number; phase: number };
  /** pop-up cards: exercise bar, form tip, routine checklist (optional; absent = no pop-ups) */
  popups?: Popups;
  /** THE text look (config.yaml text_look, injected by render_final.py): white + 2 white glows + soft dark shadow */
  textLook?: TextLook;
};

export type CarouselProps = {
  brand: Brand;
  textLook?: TextLook;
  slide: {
    kind: "cover" | "exercise";
    title: string;
    detail?: string;
    cue?: string;
    index: number;
    total: number;
    image?: string; // file name inside the public dir
  };
};
