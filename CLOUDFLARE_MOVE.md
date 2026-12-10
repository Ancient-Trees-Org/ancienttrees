# Cloudflare in front of ancienttrees.app (Hidde, 2026-12-10: "Ja, begin")

Why: block AI bots that ignore robots.txt, limit how often one address can pull the app feed, see who scrapes. DECISIONS.md 2026-12-10.

The Cloudflare account already exists (Web Analytics, 2026-07). The July attempt stalled on DNSSEC at TransIP: it is still on (DS 40716 13 2 at the .app registry, 2026-12-10). So DNSSEC goes off FIRST, or the domain goes dark after the nameserver change.

## Records at TransIP on 2026-12-10 (asked from ns1.transip.nl)

| Name | Type | Value | Cloudflare |
|---|---|---|---|
| ancienttrees.app | A | 185.199.108.153, .109.153, .110.153, .111.153 (GitHub Pages) | proxied (orange) |
| www | CNAME | burgmanshidde-ancienttrees.github.io | proxied |
| open | CNAME | burgmanshidde-ancienttrees.github.io | proxied |
| ancienttrees.app | MX | 1 smtp.google.com | DNS only |
| ancienttrees.app | TXT | v=spf1 include:spf.improvmx.com include:_spf.google.com ~all | |
| ancienttrees.app | TXT | google-site-verification=CH4fUN7h40kIUPyjLE_ZdyZZf9UlhdEuJRgcgc1wMA8 | |
| ancienttrees.app | TXT | google-site-verification=uVA_hyHOJQWM3wH90g2QwP5qw2pk1WlPrtZ-lZKq2Hc | |
| _dmarc | TXT | v=DMARC1; p=none; rua=mailto:info@ancienttrees.app | |
| google._domainkey | TXT | v=DKIM1;k=rsa;p=MIIBIjANBgkq... (2048-bit, split in two strings) | |
| resend._domainkey | TXT | p=MIGfMA0GCSqGSIb3... | |
| send | CNAME | send.forge.rmta.net | DNS only (grey) |
| rsend | CNAME | rsend-euw1.forge.rmta.net | DNS only (grey) |
| verification | TXT | 2cd28dd3-a3b2-425d-b7e8-5cdcdf1cea66 | |

The last two were missed by the dig sweep and found in the TransIP panel (Hidde pasted it, 2026-12-10). Panel TTLs: A, www, open, send, rsend, resend DKIM, _dmarc, verification 1 day; MX, root TXT, google DKIM 5 min.

Names that answered nothing: mail, api, app, auth, links, click, email, em, bounce, track, status, blog, mta-sts, _acme-challenge and the usual DKIM selectors. A name not on this list can still exist: compare with the TransIP panel before step 3.

## Status 2026-12-10

- Step 1 done: DNSSEC off, DS gone at the .app registry, 1.1.1.1 and 8.8.8.8.
- Step 2 done: zone added (Free), the 5 missing records added by the session in Hidde's Chrome; `out/tmp/dns_compare.py` found 0 differences between ns1.transip.nl and dolly.ns.cloudflare.com for every mail and name record.
- Cloudflare's nameservers: dolly.ns.cloudflare.com, duke.ns.cloudflare.com.
- Steps 3 to 5 done: nameservers switched, zone active, SSL Full, AI training and agents blocked, /api/ rate limit (50 per 10 s), DNSSEC back on with Cloudflare's key (tag 2371), DS verified at the registry.

## Steps

1. Hidde, TransIP: switch DNSSEC off for ancienttrees.app. Wait until `dig +short DS ancienttrees.app` is empty (hours, up to a day).
2. Hidde, Cloudflare: Add a domain, ancienttrees.app, Free plan. Cloudflare imports the records; the session compares them with the table above, line for line, and sets proxied / DNS only as listed.
3. Hidde, TransIP: replace the three TransIP nameservers with the two Cloudflare gives.
4. Session, once Cloudflare says Active: SSL/TLS "Full"; Always Use HTTPS; Security > Bots "Block AI bots" on; one rate limiting rule on /api/; NOT Bot Fight Mode (it cannot spare our own checks or the app). Check: site, sign-in mail (Resend), a mail to info@ (Google), GitHub Pages' certificate, pagecheck --live.
5. Hidde, Cloudflare then TransIP: switch DNSSEC on in Cloudflare and paste its DS record at TransIP.
6. Session: privacy page names Cloudflare (it sees visitors' IP addresses), data/privacy-map.json, DECISIONS.md, LOG.md.
