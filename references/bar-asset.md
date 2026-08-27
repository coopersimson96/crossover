# @BAR: the caption bar screenshot

The bar must be real Instagram pixels: its fonts, icon weights, badge, and
spacing are what make the crossing believable. Rendered bars always read
as fake.

## The caption is the ad

Before you capture, write the brand's line: handle, verified badge, one
line of copy under 8 words about the crossing. The next post's header
row is the same brand (same handle, same avatar), so the feed reads as
one campaign.

## Capture

1. Open instagram.com in a desktop browser, logged in, on any feed post.
2. Optional: in the browser's inspector, edit the post's username and
   caption text in place to your brand (this changes only your local view;
   nothing is posted). Swap the avatar to a plain disc if it is a real
   brand you do not own.
3. Zoom the page so the post is 1080px wide (or capture at 2x and resize).
4. Screenshot from the top of the icon row (heart, comment, share) down
   through the caption and the NEXT post's header row (avatar, username,
   time). Include a sliver of the next post's image edge at the bottom.
5. Crop to exactly 1080 wide; height is whatever the capture gives
   (typically 420 to 460px). Save as PNG, `bar_<brand>_1080.png`.

## Checks

- The "Liked by" line names a made-up handle you invented (e.g.
  "sam.tries.stuff and 30 others"). Never a real account, never a
  friend's, never the one Instagram showed you.

- Background is one flat black; if you stitched two captures, sample the
  background colour from the capture itself so there is no seam.
- Text is crisp at 100%. Blurry text means you captured below 1x; redo.
- No real third-party brand is shown unless you are recreating that
  brand's own post.

## Placement

Top edge at y=880 on a 1080x1920 frame, full width, fully opaque.
`scripts/build_start_frame.py` does this.
