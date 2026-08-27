# Subjects: what crosses, and the still prompt that stages it

Every still is 9:16, locked flat camera, subject staged ABOVE the bar line
(top 45% of the frame), clear travel room below it. Backdrop is one flat
seamless colour with even soft light, shot like a straightforward phone
product photo: no marble, no props, no bokeh, no dramatic lighting, no
"premium" set dressing. Over-produced stills read as AI; flat ones read as
a brand's own post. Text only where the brand layer puts it (the vessel
label). Generate with any strong image model; keep the prompt under 120
words.

| Subject | Mode | Why it works |
|---|---|---|
| Light car drifting, top-down | over | solid, bright, produces smoke that reads on black |
| Paint / cream / cheese pour | over | one continuous ribbon, never breaks, high contrast |
| Waterfall / shower sheet | over | full-width white motion, forgiving of detail |
| Curtain drop | over | one big solid shape, satisfying landing |
| Dropped object + shatter/catch | over | short, gravity-driven, payoff at the bottom |
| Person rappelling down a wall from the top post to the bottom post | over | continuous, controlled, fluid; the best human crossing |
| Person jumping from the top post into the bottom post | over | brand-wearing human, full body, mid-size; the most ad-like crossing |
| Hand reaching down from the top post to grab the product below | over | product-first, short, very readable |
| Person falling full-frame | through | limbs break first; only if the reference demands it |

**Discrete subjects default to going behind the bar more than liquids do.**
A person, a car, or a dropped object is a single solid shape the model can
slot in front of OR behind the bar plane; a pour or a waterfall is a
continuous mass that has nowhere else to go. Spell out the in-front clause
hardest on discrete subjects (`references/prompt-template.md`): every
ACTION line for a person or object states the crossing direction in full,
not the shortened phrasing that gets away with it on a liquid. See
`references/checks.md`, "Occlusion direction", for why this only gets
caught by eye, never by the timing metrics.

**Known limit: small-in-frame rappelling/climbing subjects on seedance-2.0
at 6s.** These subjects hover 3.5-4s before crossing on seedance-2.0,
confirmed across two providers (Arcads and kie.ai), fresh stills each time,
and with explicit anti-hover language already in ACTION. It is a model
limitation, not a prompt or staging problem. Remedy: run a longer duration
(10-12s, where the model supports it) so there is real crossing time left
after the hover, not more 6s takes.

## The look line (open every still prompt with it)

"Casual phone photo, vertical, natural window light from one side,
slightly uneven seamless paper backdrop with a faint crease and soft real
shadows, no retouching, no studio look, no bokeh, no perfect symmetry."
Then the subject. Words that make a still read as AI: premium, studio,
glossy, dramatic, bokeh, marble, cinematic. Leave them out.

## Still prompts

**Drift scene**: "Top-down drone photo, vertical. A white sports car near the
top of the frame, mid-drift, angled and sliding with tire smoke trailing
behind it, on pale gray concrete covered in dark tire drift circles. Empty
lot below the car. Flat even daylight, sharp, no text." (Staged already
moving: a parked car makes weaker models burn out in place.)

**Paint pour scene**: "Premium product photo, vertical. A metal paint can
tilted at the very top of frame, thick glossy cream paint just beginning to
pour in a smooth stream ending in a rounded drip in the upper third of the
frame, mid-air. Neutral light gray wall, pale oak floor at the bottom, soft
daylight, no text."

**Waterfall scene**: "Vertical photo from directly in front of a tall narrow
waterfall. The lip and first metres of white water fill the top quarter of
the frame; dark wet rock walls on both sides; a still dark pool at the
bottom. Overcast soft light, no text."

**Curtain scene**: "Vertical photo of a theatre stage. A heavy cream velvet
curtain gathered up on a brass rail at the very top of the frame, dark
empty stage floor below, warm spotlights, no text."

**Drop scene**: "Vertical photo, eye level. A hand at the top edge holds a
white ceramic mug high above a plain wooden table at the bottom of the
frame. Plain gray wall behind, soft daylight, no text."

## Staging rule

Run `scripts/stage_check.py scene.png`. 
Measure before you generate video: subject's lowest pixel between y=730
and y=880 (above the bar, within 150px of it; a subject parked far up
arrives late),
landing zone below y=1420 (the bar's bottom, about y=1330, plus 90px). If the still
breaks either, regenerate the still. Do not fix it in the video prompt.

**Jump scene**: "Vertical photo, eye level, locked camera. A climber in a
bright orange shell jacket crouched on a rock ledge at the top of the
frame, about to leap down; below, a sunlit sandstone floor with a coiled
rope. Clean sky between them, no text."

**Reach scene**: "Vertical photo, locked camera. At the top edge a hand in
a cream sleeve reaches down into frame, open; at the bottom a plate with a
single golden sesame bagel on a marble counter. Plain wall between, soft
daylight, no text."

**Oat pour scene**: "Vertical photo, locked camera. A matte cream oat milk
carton tilted at the very top of the frame, the first of the milk just
leaving its spout; far below, a glass latte on a wooden cafe table waiting
for the pour. Neutral wall between, warm daylight, no text on the carton."
