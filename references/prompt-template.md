# Video prompt template

Fill SUBJECT and ACTION. Copy BAR, CAMERA, NEGATIVE verbatim, every time.
SUBJECT plus ACTION together stay under 90 words; the fixed lines add
about 110, so the whole prompt lands near 200. Every ACTION line names the physics: the speed
("at full speed, accelerating"), the weight ("heavy"), and the landing
reaction ("lands with a splash / a puff of dust / a bounce"). When the landing
target is a person, the ACTION line animates them too ("her mouth opens
wider as the water arrives, her head tilts back, she swallows").

Every ACTION line also states the crossing direction itself, not just the
fixed BAR line below: wording equivalent to "in front of the black caption
bar, between the bar and the camera, visibly covering the bar's text where
it overlaps, never behind it." This is mandatory for every subject, not
just pours. Discrete subjects (a car, a person, a dropped object) need it
spelled out hardest; models default them to going behind the bar more
often than they do a liquid (`references/subjects.md`).

```
SUBJECT: {what it is, its colour, where it starts: "a white sports car
parked at the top of the frame, seen from directly above"}.
ACTION: {the one event, immediately: "it launches forward at once and
drifts down the frame in one smooth sliding arc, tires smoking, passing
directly in front of the black caption bar in the middle and continuing to
the bottom edge"}. The action starts in the first second.
BAR: The black Instagram caption bar across the middle of the frame is a
flat graphic overlay. It stays perfectly still, sharp and unchanged for the
entire clip. The subject and anything it produces (smoke, splash, drips)
pass IN FRONT of it, between the bar and the camera, hiding the text and
icons where they overlap; the subject keeps its own shape and width, does
not spread across the bar, and never goes behind it.
CAMERA: Keep the camera locked in a flat-lay view, do not zoom, pan, or
rotate. Premium look, natural light.
NEGATIVE: bar moving, bar warping, text changing, new text, camera
movement, zoom, subject fading, subject passing behind the bar, slow
motion, hovering, floating, weightless, morphing, cuts.
No music, no voiceover.
```

## Worked prompts

**Drift**
SUBJECT: a white sports car parked at the top of the frame on gray concrete
covered in old tire circles, seen from directly above.
ACTION: it launches forward at once, fast and aggressive, and drifts down the
frame in one smooth sliding arc, rear tires smoking, passing in front of the black
caption bar in the middle, between the bar and the camera, visibly covering
its text where it overlaps and never behind it, continuing to the bottom
edge. The action starts in the first second.
(BAR / CAMERA / NEGATIVE verbatim)

**Paint pour**
SUBJECT: a tilted metal paint can at the top of the frame, thick glossy
cream paint just beginning to fall from its rim in one rounded stream.
ACTION: the stream falls straight down in one continuous glossy ribbon,
passing in front of the black caption bar in the middle, between the bar
and the camera, visibly covering its text where it overlaps and never
behind it, reaching the wood floor below and spreading into a round pool.
The action starts in the first second.

**Waterfall**
SUBJECT: the lip of a white-water waterfall at the top of the frame, mist
rising, dark rock on both sides.
ACTION: the water falls in a full white sheet straight down the frame,
passing in front of the black caption bar, between the bar and the camera,
visibly covering its text where it overlaps and never behind it, crashing
into the pool at the bottom with spray. The action starts in the first
second.

**Curtain drop**
SUBJECT: a heavy cream theatre curtain gathered at the top of the frame on
a brass rail, dark stage behind.
ACTION: the curtain drops in one smooth fall, its hem passing in front of
the black caption bar, between the bar and the camera, visibly covering its
text where it overlaps and never behind it, and landing in folds on the
stage floor at the bottom. The action starts in the first second.

**Dropped object**
SUBJECT: a hand at the top edge of the frame holding a white ceramic mug
above a wooden table far below.
ACTION: the hand lets go; the mug falls straight down at full speed without
pausing, passing in front of the black caption bar, between the bar and the
camera, visibly covering its text where it overlaps and never behind it,
keeping its own shape, and shatters on the table at the bottom with pieces
scattering. The action starts in the first second.

**Person jump (brand: outdoor)**
SUBJECT: a climber in a bright orange shell jacket crouched on a rock ledge
at the top of the frame, full body visible.
ACTION: they leap down at once, dropping straight down the frame in one
clean fall, passing in front of the black caption bar, between the bar and
the camera, visibly covering its text where it overlaps and never behind
it, keeping their full body visible, and landing in a crouch on the
sandstone floor at the bottom, dust puffing. The action starts in the first
second.

**Hand reach (brand: food)**
SUBJECT: a hand in a cream sleeve entering from the top edge of the frame.
ACTION: the hand reaches straight down, passing in front of the black
caption bar, between the bar and the camera, visibly covering its text
where it overlaps and never behind it, picks the sesame bagel off the
plate at the bottom and lifts it back up past the bar and out of the top
of the frame. The action starts in the first second.

**Person rappel (brand: outdoor)**
SUBJECT: a climber in a bright orange shell jacket and helmet on a single
orange rope against a red sandstone wall, leaning back in the harness,
feet on the rock, in the top third of the frame.
ACTION: they rappel down smoothly and continuously, feeding rope through
the device, knees flexing as their feet walk down the wall, the jacket
fluttering, passing in front of the black caption bar, between the bar and
the camera, visibly covering its text where it overlaps and never behind
it, with their whole body visible the entire time they cross it, and
touching down on the sandstone ground at the bottom with a small step and
a puff of dust. Real human motion, relaxed and fluid, like documentary
footage. The action starts in the first second.

**Pour into a mouth (brand: drink)**
SUBJECT: a clear glass bottle labelled SELA tilted at the top, sparkling
water starting to pour from its mouth in one clear rounded stream.
ACTION: the water pours down in one continuous free-flowing stream of
constant width, passing in front of the black caption bar, between the bar
and the camera, visibly covering its text where it overlaps and never
behind it, and lands in her open mouth at the bottom; her mouth opens wider
as the water arrives, her head tilts back a little, her throat moves as she
swallows, droplets run down her chin. Real liquid weight, natural flow. The
action starts in the first second.
