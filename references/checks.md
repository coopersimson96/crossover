# Checks: run on every take before anyone sees it

Run `scripts/eval_take.py take.mp4 start_frame.png --bar-h <bar height>`
(add `--target x0,y0,x1,y1` when a person or product must move). It
prints contact time, presence, stream-width continuity across the bar,
bar stability, and target motion, each PASS/FAIL. A take that fails any
line is not shown to anyone. Then the eye at 2x.

Step through the crossing frame by frame at 2x. Metrics are floors; the
eye is the gate.

Limit: `eval_take.py`'s contact and bar-stability checks are diff-based and
assume a flat, low-texture background. On a textured scene (rock,
sandstone, canyon) frame-to-frame texture shimmer and compression noise can
trip the subject mask before the subject is anywhere near the bar, giving a
false early `contact` PASS; and its fixed-crop "bar still" corner-diff can
false-positive FAIL on a thin or sparse subject (a thin liquid stream) that
never actually reaches that patch. `stage_check.py` documents the same
limitation for staging checks. There, measure by eye: step through the
crossing frame by frame and read the real contact point and bar state
directly.

| Check | Pass | How |
|---|---|---|
| Bar still | bar region differs from the start frame by < 6 gray levels in subject-free frames | diff the bar region at t=0 and t=end |
| Bar sharp | text at t=end as legible as t=0 | crop the caption line at 2x, both ends |
| First contact | subject touches y=880 by t=2.0s (target 1.2s) | scrub |
| Occlusion direction | at every crossing frame the subject's pixels sit on top of the bar band; the bar's text and icons are covered where they overlap; the subject never appears behind the bar | eye only, at every crossing frame, 2x |
| In front | subject and its smoke/splash cover the bar's text; nothing shows through the subject body | 2x crop of every crossing frame |
| No camera move | ground texture away from the subject shifts < 2px over the clip | phase-correlate two textured patches |
| Physics: weight | a falling subject speeds up as it falls (later frames move more pixels than earlier ones); it never drifts sideways without cause | measure the subject's y at 4 evenly spaced crossing frames |
| Physics: landing | the landing has a reaction: dust, splash, ripple, bounce, knees bending; nothing lands like a photo being placed | watch the payoff at 1x and 2x |
| Physics: shape | solids keep their shape, liquids keep their width, smoke trails behind motion, nothing morphs | 2x crops through the crossing |
| Width continuity | a stream is the same width just above and just below the bar (ratio <= 1.20) | eval_take.py width |
| Presence | the subject is on screen in >= 90% of frames; it never parks off-frame | eval_take.py presence |
| Target motion | when the landing target is a person or product, it moves (mouth opens, head tilts, doughnut takes the glaze) | eval_take.py --target |
| No stall | a falling subject never slows or hovers; bar-top to bar-bottom in under 0.5s | scrub the crossing frame by frame |
| Event complete | the landing / pool / shatter happens on screen before the clip ends | watch to the end |

## Occlusion direction overrides every other PASS

`eval_take.py`'s diff-based checks measure contact TIME, not contact
DIRECTION: a subject that arrives on schedule but slides behind the bar
scores identically to one that crosses in front of it. Rappel v3 passed
every timing check and still failed because the climber went behind the
bar. Occlusion direction is not machine-checkable; the eye is the gate,
every time, no exceptions. Step through the crossing frames at 2x and
confirm the subject's pixels sit ON TOP of the bar band, covering the text
where they overlap. If the subject goes behind the bar at any point during
the crossing, the take is dead, even if every other check in the table
above is a clean PASS.

## When a take fails

- Floaty or weightless motion: add "heavy, falls at full speed and
  accelerates, lands with a real impact" to ACTION and "floating, slow
  motion, weightless" to NEGATIVE; roll again.
- Subject morphs, changes size, or grows extra parts mid-crossing: stage a
  bigger, simpler subject in the still; roll again on the strongest model.

- Bar gains new text or a rewritten caption: the model is redrawing the
  overlay (Veo 3.1 does this every time). Switch model; no prompt fixes it.
- Bar drifts or warps: add "the bar is a flat printed overlay" to BAR line,
  roll again. Twice: the start frame's bar is too low-contrast against the
  scene; darken the scene under it.
- Subject passes behind the bar (thin subjects like a pour do this most):
  keep the BAR line's "on top of the text and icons, covering them" wording,
  add "the stream covers the caption text as it falls" to ACTION, roll
  again. Twice: widen the subject in the still (a thicker stream).
- Subject fans out or flattens across the bar as if coating it: the prompt
  said "covering"; use the template's "keeps its own shape and width"
  wording, roll again.
- Subject fades or goes translucent: subject too dark or too small; restage
  the still with a lighter, larger subject.
- Subject steers away from the bar and exits a side edge: say where the
  path goes ("straight down through the middle of the bar") and forbid the
  side exit in ACTION; stage the subject centred above the bar. Weaker
  models need the path spelled out; roll again.
- Subject moves but does not travel (car burns out in place, object
  wobbles): the model cannot invent the path from a parked start. Stage
  the subject ALREADY IN MOTION in the still (car mid-slide with smoke
  trailing, stream already falling) so the video only has to continue it.
  Vehicles need the strongest model in the table; weaker ones stall.
- A fix removed one failure and a new one appeared underneath: that is
  progress, not a loop. Keep the fix, address the new failure with the
  next single change.
- Subject hovers or slows mid-fall (models love a slow-motion beat): add
  "falls at full speed without pausing or slowing" to ACTION and
  "slow motion" to NEGATIVE; roll again. The retime step hides a little,
  never a 2-second hover.
- Late first contact: move the subject closer to the bar in the still
  (its lowest edge within 150px of y=880) and open the ACTION line with
  "immediately". Prompt words alone do not fix a subject parked far away.
- Smoke, spray or mist lingers and covers the bar at the end: add "the
  smoke clears within a second of the subject leaving the bar" to ACTION;
  roll again. Pick the take where the bar is fully visible at the end.
- Camera moves: keep the CAMERA line verbatim; roll again; twice means the
  still has too little texture, add ground detail.
Two identical failures means the start frame or prompt is wrong, not the
seed.
