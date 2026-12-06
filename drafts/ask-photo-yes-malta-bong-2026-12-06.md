# Ask: did you take it? Malta carob and Rhodes bald cypress (2026-12-06)

Two app photographs of trees we map came off on 2026-12-06 while we ask (copyright claims cc-004 and
cc-005, data/copyright-claims.json). No submissions row, so hold_reply.py could not queue them; a
session sends each as a one-mail batch through Resend. Text is hold_reply.py's standard `doubt_photo`.

## 1. To the account `p_f9a2c5e54ba586d5faf7f49b` (people.uid finds the address), mlt_001

Subject: Your photo of the Xemxija Old Carob Tree

Thanks for your photo of the Xemxija Old Carob Tree! We can't tell from the photo who took it, and we
only put a photo on the map with the photographer's permission.

Did you take it yourself? Just reply to this mail and let us know.

Thanks again,
Ancient Trees

## 2. To the account `p_4ef71b74f814d07e898bb5c1`, bng_001

Subject: Your photo of the Rhodes Bald Cypress

Thanks for your photo of the Rhodes Bald Cypress! We can't tell from the photo who took it, and we
only put a photo on the map with the photographer's permission.

Did you take it yourself? Just reply to this mail and let us know.

Thanks again,
Ancient Trees

On a yes: `python3 scripts/copyright_claims.py --decide <claim> rejected "the reader took it"`, then
`--restore <claim>`, with `permission` {words, date, maker} on the photo.
