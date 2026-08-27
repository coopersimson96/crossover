---
name: crossover
description: >
  Make a scroll-stopping vertical video where something physically crosses
  the Instagram feed: a car drifts over the black caption bar, paint pours
  over it, a waterfall, a curtain drop, a dropped object, anything with real
  motion. The bar is a screenshot asset placed in the start frame; the video
  model animates the subject passing in front of it. Nothing is composited
  afterward. Use whenever someone asks for a "crosses the feed" video,
  "drift over the Instagram bar", "pour over the caption", "passes through
  the UI", or references the BMW drift / cheese-pull / falling-person reels.
  Works with any image-to-video model that accepts a start frame
  (Seedance 2.5, Gemini Omni Flash, Seedance 2.0, Kling 3.0).
---

# Crossover

One idea: **build the frame first, then let the video model do the crossing.**

Every failed attempt at this format fails the same way: someone generates
the subject, then tries to cut it out and paste it over the bar in an
editor. Edges go jagged, smoke goes see-through, the car gets chopped.
This skill never cuts anything out. The Instagram bar is a real screenshot,
placed into the first frame as a flat graphic. The subject sits above it.
The video model animates the subject driving, pouring, or falling in front
of the bar, the same way it would animate anything else in the frame.

### Hard rule: the subject crosses in front of the bar, always

The subject travels between the bar and the camera. It covers the bar's
text and icons where it overlaps, the whole time it is crossing. A take
where the subject passes behind the bar is a failed take, full stop, no
matter how clean the timing or the physics is otherwise. Fast contact and
a perfect landing do not save a take that goes behind the bar; that take
is dead and gets rolled again, not shipped. (Rappel v3 passed every
timing check and still failed on sight because the climber went behind
the bar; see `references/checks.md`, "In front".)

## It is an ad, not a demo

The crossing is the pattern interrupt; the brand is why it exists. Before
any asset, write the campaign line:

| Field | Example |
|---|---|
| Brand + handle | OAT & OLIVE, @oatandolive |
| Product | oat milk carton |
| Hero moment (the crossing) | the pour leaves the carton in the top post and lands in a latte in the post below |
| Caption copy (one line, under 8 words) | "pours like it means it" |
| Payoff | the latte in the post below fills; the carton is readable |

Rules of the brand layer:
- Both posts belong to the brand. The top post is the product; the post
  below is the same campaign (the latte, the finish line, the plate). One
  feed, one brand, one story in two frames.
- The subject is the product or a person using it. A car with no brand
  is a demo; a car wearing the tire brand's decal, drifting past the tire
  brand's caption, is an ad.
- The caption line is ad copy about the crossing itself. It gets read
  while the subject covers it, so it can be short and sly.
- People must move like people: a rappel, a step, a reach, a jump with a
  wind-up and a landing. A stiff figure sliding down the frame reads as a
  cutout. Say "real human motion, relaxed and fluid, like documentary
  footage" in ACTION and give the body something to do on the way down
  (feet walking the wall, arms balancing, rope feeding).
- People are allowed and often best: someone jumps from the top card into
  the bottom card, a hand reaches down out of the top post to grab the
  product in the post below, a runner breaks the tape in the post above
  and lands on the podium below. Keep hands and faces mid-size in frame;
  models break them at extreme close-up.
- Colour: one brand colour on the subject (the jacket, the carton, the
  can) so it reads against the black bar and ties both posts together.
- The logo lives ON THE VESSEL or the product (the cup, the bottle label,
  the jacket chest), never on a wall behind. A logo on the thing that
  crosses gets carried through the bar with it.
- The post below shows the product in a HAND (gloved or bare, entering
  from the bottom edge). A hand says "someone is about to eat this"; a
  plate says "stock photo".
- Plain backdrop, one colour, no set dressing. The bar and the product
  are the only two things on screen.
- Pours are slow and thick: a glossy ribbon that takes 2 to 3 seconds to
  reach the product reads as premium; a fast splash reads as a demo. The
  speed rule (Law 8, retime) is for solids; liquids keep their weight.
- The caption reads like a real post, not a tagline: "the best glaze in
  town", "pours like it means it". Lowercase, no hashtags in the bar.

## The three assets (build these before any video)

| Asset | What it is | How you get it |
|---|---|---|
| @BAR | A screenshot of a real Instagram caption bar: icons row, likes, username, caption, next post's header. Black background, 1080px wide. | Screenshot your own feed at 2x, crop the bar, swap the username and caption to your brand (see `references/bar-asset.md`). Never a rendered or typed bar. |
| @SCENE | The still that is the whole world of the video: the ground, the wall, the floor. Locked camera, flat-on or top-down. | Generate once with an image model, or photograph it. `references/subjects.md` has the prompt per subject. |
| @SUBJECT | The thing that crosses, staged at its START position, fully above the bar line. | Part of the @SCENE still (the car parked at the top, the can tilted with the stream just beginning). |

The start frame = @SCENE with @SUBJECT staged above the bar, with @BAR pasted
in at the bar line. That single PNG is the only input the video model needs.

## Defaults

| Setting | Default | Change when |
|---|---|---|
| Frame | 1080x1920 start frame, 9:16 output | never |
| Bar line | top of @BAR at y=880 (middle third of a 1920 frame) | the reference post you are recreating has it elsewhere |
| First contact | subject touches the bar by t=1.2s, never later than 2.0s | never; the impossible moment IS the hook |
| Duration | 6 seconds | the payoff needs longer (a pool spreading, a catch) |
| Engine | Seedance 2.5 if your provider has it, else Seedance 2.0; 2 takes in parallel | see `references/engines.md` for the provider table |
| Camera | locked, flat-lay, stated in every prompt | never |
| Speed | trim the lead-in so first contact lands at about 1.0s, then run the clip at 1.3x to 1.5x; the crossing beat should take under 0.6s | the subject is already fast on screen |
| Takes | 2 per scene (4 when the subject is a person: people hover mid-air in about 3 of 4 takes), pick one, never fix a bad take in an editor | a take fails the checks: roll a new take, change one thing |

## Pipeline

1. **Pick the subject and the one physical event** in five words ("white
   car drifts down over bar", "cream paint pours over bar"). Can't say it in
   five words? Not a scene.
2. **Build @BAR** once per brand (`references/bar-asset.md`).
3. **Generate @SCENE with @SUBJECT staged** using the subject's still prompt
   in `references/subjects.md`. The subject must be entirely above y=880 and
   have room to travel at least 90px below the bar's bottom edge.
4. **Paste @BAR** onto the still at y=880, full width, fully opaque.
   `scripts/build_start_frame.py scene.png bar.png start_frame.png`.
   Run `scripts/stage_check.py scene.png` first; it says PASS, WARN (late
   contact) or FAIL (subject already past the bar line).
5. **Write the video prompt** from the template in
   `references/prompt-template.md`. Fill in only the SUBJECT and ACTION
   lines; the BAR, CAMERA, and NEGATIVE lines are fixed and copied verbatim.
6. **Generate 2 takes** (`references/engines.md`).
7. **Gate every take** with `scripts/eval_take.py take.mp4 start_frame.png
   --bar-h <bar height> [--target x0,y0,x1,y1]`. It prints PASS/FAIL for
   contact time, subject presence, stream width above vs below the bar,
   bar stability, and target motion. Any FAIL = the take is dead; roll
   again, never trim around it. Then the eye at 2x per
   `references/checks.md`. Pick one.
8. **Retime** (`references/engines.md`, Output finish): trim the lead-in
   only if first contact is later than 1.0s; then speed 1.3x to 1.5x. Video models play these scenes slow; the posted clip
   should feel violent. Post it.

## Laws

1. The bar is a screenshot. Typed, rendered, or AI-drawn text is never used.
2. The crossing is generated, never composited. If a take is wrong, roll
   another take. The only edits allowed after generation are a trim and a
   constant speed-up.
3. The subject is above the bar in the start frame and touches it by 2.0s.
4. Camera locked; the prompt says so in the same words every time.
5. One variable per retry: prompt OR start frame OR seed, never all three.
6. Light subjects over the black bar (white car, cream paint, white water).
   A dark subject over a black bar reads as nothing happening.
7. Never the word "cinematic" in a prompt. Say "premium".
8. Physics reads real or the take is dead. The receiver moves too: a
   mouth opens, a head tilts, a hand adjusts, a doughnut takes the glaze.
   A still person or product under a moving pour is an instant fail
   (`--target` in the gate). Things fall at full speed and accelerate; liquids keep their width and ripple on landing; cars need a run-up, body roll, and smoke that trails, not a burnout in place; people bend their knees on landing; every landing has an impact (dust, splash, bounce). No hover, no slow motion, no floating, no morphing. The crossing itself is fast (under 0.5s for a solid), the payoff is where the clip lingers. Say the physics in the ACTION line and check it frame by frame (`references/checks.md`, Physics).
9. A stream is the same width above and below the bar. If it swells,
   thins, or splits at the bar, the take is dead (gate: width).
10. The bar's "Liked by" name is made up. Never a real account.
11. The subject crosses in front of the bar, between the bar and the
    camera, and visibly covers the bar's text where it overlaps. Behind-the-
    bar is a failed take, not a variant: it gets rolled again regardless of
    timing or physics, never shipped.

