# Sipi Falls Adventure • redesign preview
Static website in English, suitable for GitHub Pages and hosting on the original domain. No backend, accounts, API keys, analytics or automatic messages.
## Preview
Enable GitHub Pages: Settings → Pages → Deploy from a branch → main / (root). All paths are relative, including assets and subpages.
Preview uses `noindex` deliberately so it does not compete with the original website. Booking links open WhatsApp, phone dialler or email; they do not confirm a reservation.
## Launch (only after Francis approves)
1. Confirm all photos are authorised, activity details, public contact info, booking arrangements, map point, and any safety, privacy and legal requirements. No prices or testimonials have been invented. Strip EXIF from new photos.
2. Keep the existing page paths and back up the original site. Review any old URL that requires redirects and preserve the original domain. Run `python3 prepare_production.py` to generate a separate `production/` folder; it enables indexing, adds self-canonical links and sitemap. Do not do this on the preview.
3. Deploy production to the original domain via the owner's approved hosting process. Verify HTTPS, canonical URLs, robots, sitemap and mobile booking. Add the sitemap in Search Console and use URL Inspection for priority pages. Never publish duplicate indexed copies.
4. Improve discovery by targeting high-intent queries on dedicated pages: Sipi Falls guided hike, Sipi Falls abseiling, local coffee tour Uganda, Mount Elgon hiking guide. Build original useful content, answer real visitor questions, maintain accurate business details and reputable references. No promise of first ranking or AI citations. Track search visibility, qualified enquiries, organic clicks and bookings.
## Photos and source
Existing public business photos and logo from sipifallsadventure.com, resized and encoded locally with metadata removed. The source URLs are in assets/sources.json. Reconfirm permissions with owner before production. Activity copy rewritten from the original site. The preview is not an approval or a live migration.

## Text revision
Full corrected English copy is under `content/` and rendered by `python3 build.py`. The original homepage's company, landscape, activities and cultural story are retained under Our story; the former About page was an unfilled template. Individual activity pages and accommodation retain descriptions, durations, itineraries and reference rates. The demo flags unclear facts, historic offers, uncertain figures and safety-dependent access for Francis to verify before launch; no confirmation of current prices or safety conditions is implied.

## SEO and zipline preview revision
Activity-specific search titles and descriptions, visible direct-enquiry buttons, and an English travel guide have been added without shortening the corrected original activity text. The new zipline page uses an explicitly labelled Sipi landscape until Francis supplies authentic activity photos, exact location, operator arrangements, eligibility, duration and confirmed rates. The travel guide suggests itineraries, not confirmed packages. Keep all preview pages noindex; retain original URLs at production launch.
