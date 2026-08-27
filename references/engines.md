# Engines

The skill is engine-agnostic. The only thing the engine has to do is take a
start frame and animate it. The start frame, prompt template, and checks
never change; only the API call does.

## Model preference (best first)

| Model | Why | Where it runs |
|---|---|---|
| Seedance 2.5 | best motion and physics from a start frame, keeps flat graphics still, supports edit-after ("swap the floor to marble") | Higgsfield, kie.ai, fal |
| Gemini Omni Flash | fast, cheap, strong at keeping a still overlay unchanged; good for drafts and volume | Higgsfield, Google |
| Seedance 2.0 | reliable, 720p, widely available; spell the path out in ACTION | Arcads, kie.ai |
| Kling 3.0 | fallback; tends to add camera drift, so keep the CAMERA line | Arcads, kie.ai |
| Veo 3.1 | last resort: it rewrites the bar, adding a garbled extra caption line, and starts the action late | Arcads, kie.ai, Google |

Check the provider's current model list before assuming a model is there.
If the best model is missing, take the next row; do not change anything
else in the pipeline.

## The call, whatever the provider

1. Upload `start_frame.png`, get a URL or file id.
2. Create a video job: model, start frame reference, aspect 9:16,
   duration 6, resolution 720p or 1080p (take the highest the model
   offers), prompt from `references/prompt-template.md`.
3. Poll until done, download.
4. Repeat for take 2 in parallel.

Keep API keys in environment variables. Never paste a key into a prompt,
a file, or a chat.

## Provider notes

**Arcads** (`external-api.arcads.ai`): `POST /v2/videos/generate` with
`model` (`seedance-2.0`, `veo31`, `kling-3.0`), HTTP Basic auth with your
client ID as the username and your API key as the password (both from the
Arcads dashboard). Upload the start frame via
`POST /v1/file-upload/get-presigned-url`, pass the returned path in
`referenceImages` (Seedance) or `startFrame` (Veo). Seedance 2.0 is 720p
only; duration is an integer 4 to 15. Re-upload the start frame after 3
generations from one upload. Poll `GET /v1/assets/{id}` until `generated`
(`/v1/videos/{id}` returns 404 for Seedance jobs). Treat a 5xx from the
poll as retry, not terminal: a transient `502` mid-poll does not mean the
job failed, only that this one poll did. Fail the job only after the
`/v1/assets/{id}` response itself reports a failure status.

**Higgsfield** (MCP or web): `generate_video` with `seedance_2_5` or
`gemini_omni`, `medias: [{value: <start frame id>, role: "image"}]`,
pass `aspect_ratio: "9:16"` explicitly. If the server offers a preset
recommendation, decline it; presets restyle the frame.

**kie.ai**: `POST api.kie.ai/api/v1/jobs/createTask` with the model id
(`bytedance/seedance-2-5` renders 1080x1920 natively at about $3.40 per
6s take; `bytedance/seedance-2`; `bytedance/seedance-1.5-pro` for cheap
drafts; Veo and Kling ids per their docs), `first_frame_url` set to the
start frame. With a start frame, Seedance 2.5 wants
`aspect_ratio: "adaptive"` (it takes the frame's own 9:16); `"9:16"` is
rejected. Poll `GET /api/v1/jobs/recordInfo?taskId=` until `success`.
Download result videos with a browser User-Agent header (a bare script
UA gets a 403 from the file host). There is no model-list endpoint; if a model id is rejected, take the next
row of the table. Host the start frame on any public HTTPS URL you control (your own
bucket, Cloudflare R2, a Vercel static folder); free paste-hosts often
return an empty file with a 200, and the video job then fails.

## Forbidden prompt words

cinematic, professional, stunning, 8k, studio, perfect. They pull the
model toward stock-footage style and away from the flat graphic overlay
staying flat. Say "premium".

## Output finish

Retime first (SOLIDS only: cars, people, dropped objects): if first contact
is later than 1.0s, trim the lead-in so it lands at about 1.0s (skip the
trim when contact is already early); then a constant speed-up of 1.3x to
1.5x (`setpts=PTS/1.45`). LIQUIDS are not sped up: a thick pour reaching
the product in 2 to 3s is the ad. Never a variable
ramp, never slow-motion.

Native 1080x1920 take: re-encode only, H.264 CRF 20, nothing else.
720p take: upscale to 1080x1920 (lanczos) and add a light grain so the
upscale does not look plastic: `gblur=0.3, noise=alls=5,
eq=contrast=1.01`, H.264 CRF 20. Nothing else touches the pixels.
