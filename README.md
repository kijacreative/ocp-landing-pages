# OCP landing pages

Static landing pages served at `lp.oakcliffpilates.com`. Each page lives in its own folder and is served at that path.

| Path | Page |
| --- | --- |
| `/59unlimited` | $59 one week unlimited, Arketa checkout embedded |
| `/ratelock` | 2027 rate lock, ended Dec 31, 2026: shows a closed message and links to oakcliffpilates.com/pricing |
| `/newyear` | New Year 2027 intro offers: one form, then `/newyear/thanks` with both checkout links ($59 week, 10 classes for $159). Sends leads to the Arketa "New Year 2027 Intro Offers" form (lead source `NY2027`), which triggers the emails and texts. Ad images and videos are in `newyear/ads/`. Emails are in `emails/newyear/`, built by `python3 tools/build-newyear-emails.py`; timing and subjects are in `emails.json` |
| `/upgrade25` | Redirects to the Framer page at https://www.oakcliffpilates.com/upgrade25. Source page kept here: intro offer clients, $25 off the first month with code UPGRADE25, at 2027 prices |
| `/blackfriday` | Black Friday Nov 17 to Dec 1, 2026: all five offers with Arketa checkout links, a countdown, and a "That's a wrap" state after the sale (preview with `?ended=1`) |
| `/smallbusinesssaturday` | Shop Small with OCP: free Small Business Saturday (Nov 28, 2026) feature sign-up for Dallas businesses, with logo and photo upload. Closes 12:00 AM Central, Thu Nov 26 (preview the closed state with `?closed=1`). `/shop-small` redirects here |
| `/welcome` | Redirects to the Framer page at https://www.oakcliffpilates.com/welcome. Source page kept here: first-timer landing page for the New Client Specials (1-Week Unlimited for $59, 10 classes for $159): first-class tips, a class guide, the studios, and UPGRADE25 memberships plus class packs for after the intro |
| `/cliffclub` | Cliff Club invite list sign-up plus every upcoming Cliff Club event, rendered from `cliffclub/events.json` |
| `/signatures` | Team email signatures (Kiel, Isabel, Charley, Stephanie, Amanda, general OCP) to copy into Gmail, Apple Mail or Outlook. `?p=isabel` opens one person. Not indexed |
| `/newleadform` | Branded intro offer sign-up form, made to be embedded. Sends leads to the Arketa "New Client Offers" intake form (lead source `introoffer`), then goes to `oakcliffpilates.com/intro-offers`. See "New lead form" below |
| `/newsletterform` | Homepage newsletter sign-up, made to be embedded below a CTA. Sends first name, last name and email to the Arketa "Newsletter Sign Up" intake form (lead source `newsletter`). See "Newsletter form" below |
| `/freeclass` | Free reformer Pilates class landing page. The form sends leads to the Arketa "Free Class" intake form (lead source `freeclass`), which triggers Arketa's email with the free class link, then goes to `/freeclass/thanks` with the link to claim it |
| `/ondemand` | OCP On Demand: the free Power Flow class, early-access sign-up, pricing and the three studios. The free class plays from the YouTube id in `VIDEO_ID` at the bottom of `ondemand/index.html` (`0X4lvmunmeY`); leave it empty and the poster reads "Dropping soon" with the button disabled. Sign-ups go to the Arketa "On Demand Early Access" intake form (`eT0BPPfWScplO9wQgJGk`). Collects first name, last name, email and phone (sent as E.164), matching that form's required fields, plus an unticked SMS opt-in. `/on-demand` redirects here |
| `/holidaydrives` | Holiday 2026 give-back: the Dallas Youth Sports Christmas Toy Drive (with TAX SZN and partners, through Dec 11) and the Youth180 Holiday Board Game Drive (150 games + 50 hot chocolate kits, through Dec 14), drop-off spots, the Amazon wish list, both flyers and a share button |
| `/snoop` | Snoop on the Stoop, 12 Days of OCP Christmas (Dec 12 to 23, 2026): the tree photo with the Snoop cutout on the title, and 12 day tiles. Fill in each day's studio and time in the `DAYS` object at the bottom of `snoop/index.html`; empty days show "Details soon". Today's tile is marked (preview a day with `?day=16`) |
| `/popups` | Studio pop-ups for local brands: Studio $100 and Spotlight $250, what's included, fit rules and the Arketa booking embed. `/popup` and `/pop-ups` redirect here. See "Studio pop-ups" below |
| `/popups/details` | Brand details form for booked pop-ups: business info, date, offer, logo and up to three photos. `?package=studio` or `spotlight` and `?studio=uptown` preselect. Not indexed |
| `/insider` | Trainer gift page: `?code=AMANDA20` shows the trainer's name and 20% off the first 3 months of the five 3-month commitment plans. Without a live code it asks for one. Not indexed. See "Trainer codes" below |
| `/insider/share` | The trainers' share kit: prewritten text and email, QR code and card image. `?code=AMANDA20` opens one trainer's. Not indexed |
| `/review` | Review request: pick your studio (Bishop Arts, Uptown, Lower Greenville) and go to its RevuBlast review link. `?studio=bishop`, `uptown` or `lower-greenville` outlines that studio. `?location=<Arketa location name>` skips the picker and goes straight to that studio's link (used by the review email's 4 and 5 stars) |
| `/reviews` | Branded Google reviews carousel, made to be embedded. Pulls all three studios' reviews live from the RevuBlast feed, with the overall rating, a studio filter and a Leave a review button. See "Reviews embed" below |

### New lead form

`/newleadform` replaces the Arketa intake-form iframe. It sends the same request Arketa's hosted form sends (`app.arketa.co/oakcliffpilates/intake-form/1nyC2xRredbNALgaeru9`), so leads land in Arketa with the form's lead source and lifecycle stage. Arketa doesn't document that endpoint. If a submission fails, the form links to the hosted Arketa form, and GA4 gets a `lead_form_error` event.

Embed it on any oakcliffpilates.com page, including www (other sites are blocked by `vercel.json`):

```html
<iframe id="ocp-newleadform" src="https://lp.oakcliffpilates.com/newleadform" title="Get your intro offer" style="width:100%;border:0;display:block;height:640px" loading="lazy"></iframe>
<script>
window.addEventListener('message', function (e) {
  if (e.origin !== 'https://lp.oakcliffpilates.com') return;
  if (e.data && e.data.type === 'ocp-newleadform:height') document.getElementById('ocp-newleadform').style.height = e.data.height + 'px';
  // After a sign-up, send the page to intro offers (backs up the form's own redirect).
  if (e.data && e.data.type === 'ocp-newleadform:redirect' && /^https:\/\/([a-z0-9-]+\.)*oakcliffpilates\.com\//.test(e.data.url)) location.href = e.data.url;
});
</script>
```

The script resizes the iframe to fit the form, so it never scrolls inside, and sends the page to intro offers after a sign-up. The form also redirects on its own the moment Arketa confirms. Framer's Embed only lets an iframe move the page right after a click, so if the browser blocks that, the form keeps a See intro offers button up rather than going blank. Options, added to the `src` URL:

- `?theme=light`: cream background and black button, for light pages (default is black and gold)
- `?bg=transparent`: no background, so the host page shows through
- `?compact=1`: hides the "Exclusive intro offers" heading, for pages that already have one
- `?next=<url>`: where to go after signing up. Any oakcliffpilates.com URL; default `https://www.oakcliffpilates.com/intro-offers`

Combine them with `&`, e.g. `/newleadform?theme=light&compact=1`. On a successful sign-up the form fires Meta `Lead` and GA4 `generate_lead`, and posts `{type: 'ocp-newleadform:lead'}` to the host page in case it wants its own tracking.

#### In Framer (replaces the iframe)

`framer/NewLeadForm.tsx` is the same form as a Framer code component, built like the Cliff Club form (`CliffClubForm.tsx`). It sends the same request to the Arketa "New Client Offers" form, so leads still get lead source `introoffer`, but it renders right on the Framer page: no iframe, no resize script, and Framer controls its width.

1. In Framer, go to Assets → Code → New Code File, name it `NewLeadForm.tsx`, and paste in `framer/NewLeadForm.tsx`.
2. Delete the `/newleadform` iframe embed and drag `NewLeadForm` into its place.
3. In the right panel, set:
   - Theme: Dark or Light
   - Heading: empty it to hide it if the section already has one
   - Button label, success title and text
   - Redirect after: default `https://www.oakcliffpilates.com/intro-offers`; empty it to stay on the page

On success it fires Meta `Lead` and GA4 `generate_lead` (if those tags are on the Framer site). If Arketa rejects a submission, it shows a link to the hosted Arketa form, and GA4 gets `lead_form_error`. `/newleadform` stays live for anywhere it's still embedded.

### Newsletter form

`/newsletterform` works like `/newleadform`, for the Arketa "Newsletter Sign Up" form (`app.arketa.co/oakcliffpilates/intake-form/sDlyg2aNzgykPPlIgjyh`). It's one row on desktop (first name, last name, email, Sign me up) and stacks on phones. Signing up counts as the email opt-in, which the fine print under the button says. On success it shows "You're on the list." and right away sends the whole page to `oakcliffpilates.com/intro-offers`, the way Arketa's hosted form does. A See intro offers button covers browsers that block the redirect.

To slide it open below a CTA, put the iframe in a box that starts closed and opens on click. The script keeps the box sized to the form:

```html
<div id="ocp-newsletter-slot" style="overflow:hidden;max-height:0;transition:max-height .4s ease">
  <iframe id="ocp-newsletterform" src="https://lp.oakcliffpilates.com/newsletterform?bg=transparent" title="Newsletter sign-up" style="width:100%;border:0;display:block;height:200px" loading="lazy"></iframe>
</div>
<script>
(function () {
  var slot = document.getElementById('ocp-newsletter-slot'), frame = document.getElementById('ocp-newsletterform'), h = 200;
  // Point this at the CTA button that opens the form.
  document.querySelector('#newsletter-cta').addEventListener('click', function (e) { e.preventDefault(); slot.style.maxHeight = slot.style.maxHeight === h + 'px' ? '0px' : h + 'px'; });
  window.addEventListener('message', function (e) {
    if (e.origin !== 'https://lp.oakcliffpilates.com' || !e.data) return;
    // After a sign-up, send the page to intro offers (backs up the form's own redirect).
    if (e.data.type === 'ocp-newsletterform:redirect' && /^https:\/\/([a-z0-9-]+\.)*oakcliffpilates\.com\//.test(e.data.url)) { location.href = e.data.url; return; }
    if (e.data.type !== 'ocp-newsletterform:height') return;
    h = e.data.height; frame.style.height = h + 'px';
    if (slot.style.maxHeight && slot.style.maxHeight !== '0px') slot.style.maxHeight = h + 'px';
  });
})();
</script>
```

Same options as the lead form: `?theme=light`, `?bg=transparent`, `?compact=1` and `?next=<oakcliffpilates.com URL>` (where it goes after signing up). On success it fires Meta `CompleteRegistration` and GA4 `sign_up`, and posts `{type: 'ocp-newsletterform:signup'}` to the host page. If Arketa rejects a submission, it links to the hosted form and GA4 gets `newsletter_form_error`.

### Reviews embed

`/reviews` shows Google reviews from all three studios in OCP's look: overall rating and review count, a filter for All studios / Bishop Arts / Uptown / Lower Greenville, and a carousel of review cards (stars, text with Read more, name, photo, studio, how long ago, a Google link). It reads the same public feed as the RevuBlast widget (`server.onlinereviews.tech/.../seats/<token>/reviews/widgets`) and loads 10 more per studio as people scroll. Reviews under 15 characters are skipped. **Leave a review** goes to `/review` (or straight to the filtered studio's Google link).

```html
<iframe id="ocp-reviews" src="https://lp.oakcliffpilates.com/reviews" title="Oak Cliff Pilates Google reviews" style="width:100%;border:0;display:block;height:560px" loading="lazy"></iframe>
<script>
window.addEventListener('message', function (e) {
  if (e.origin !== 'https://lp.oakcliffpilates.com') return;
  if (e.data && e.data.type === 'ocp-reviews:height') document.getElementById('ocp-reviews').style.height = e.data.height + 'px';
});
</script>
```

Options, added to the `src` URL and combined with `&`: `?theme=light` (cream, for light pages), `?bg=transparent`, `?compact=1` (hides the "Dallas loves it." heading), `?studio=bishop`, `uptown` or `lower-greenville` (starts on that studio) and `?min=4` (hides reviews under 4 stars). Embedding works on oakcliffpilates.com pages only (`vercel.json`). The studio tokens are in `STUDIOS` at the bottom of `reviews/index.html`.

### Email signatures

`/signatures` builds each signature from the list at the top of the script in `signatures/index.html` (names, titles, phones, emails, default booking links). Anyone can type a booking link before copying; it is remembered in that browser only. Photos are 300x300 JPEGs in `signatures/img/`, and `signatures/photos.json` says which file each signature uses.

"Change photo" crops the new photo in the browser and sends it to `api/signature-photo.js`, a Vercel function that commits it to `main` as `signatures/img/{person}-{timestamp}.jpg` and updates `photos.json` in the same commit. Vercel redeploys and the page unlocks Copy once the photo is live (about a minute). Old photos stay so emails already sent keep loading them. To turn it on (once), in Vercel > Project > Settings > Environment Variables (Production), add:

1. `SIGNATURE_UPLOAD_KEY`: a team passcode. People type it on the page to save a photo.
2. `GITHUB_TOKEN`: a fine-grained GitHub token limited to `kijacreative/ocp-landing-pages` with Contents: Read and write.

Then redeploy. Until both are set, saving a photo says "Photo saving is not set up yet".

### Cliff Club events

Add, edit or remove events in `cliffclub/events.json`; the page never needs touching. Past dates hide themselves (Dallas time) and the list sorts by date. Any value in `[brackets]` shows as written, and a bracketed `url` shows a disabled "Link coming soon" button. Optional `booked` (a number) fills the spots-left meter; without it the meter shows every spot open. Drop event photos (1200x540) into `cliffclub/img/` at the path in `image`; until a file exists, the card shows a labeled photo slot. The share image `cliffclub/img/og.jpg` comes from `tools/cliff-club-og.html`; re-render it with `./tools/render-cliff-club-og.sh`.

### Cliff Club invite list

Sign-ups land in the Google Sheet [Cliff Club List Sign-ups](https://docs.google.com/spreadsheets/d/1hp-_Xs9iiST08QYspq-KrlQyHbxIS_jg0vPQSO6n464/edit), tab `Sign-ups`, one row per person. A Google Apps Script web app receives the form and writes the row. To connect it (once):

1. Open the Sheet, then Extensions > Apps Script.
2. Replace the editor contents with `tools/cliff-club-list-apps-script.gs` and save.
3. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Deploy and approve the access prompt.
4. Copy the web app URL (ends in `/exec`) into `CLIFF_CLUB_LIST_ENDPOINT` at the top of the script in `cliffclub/index.html`, then deploy the site.

After editing the script, use Deploy > Manage deployments > Edit > New version so the same URL keeps working.

### Trainer codes

Each trainer has a code (first name + 20) for 20% off the first 3 months of a 3-month commitment unlimited plan. Share links are `https://oakcliffpilates.com/insider?code=AMANDA20`; Framer redirects `/insider` here and keeps the code.

To turn on a trainer:

1. In Arketa, create the code with the same settings as AMANDA20: 20% off, 3 billing cycles, the five 3-month commitment plans.
2. Open `https://app.arketa.co/oakcliffpilates/pricing/checkout/Mcyw508AqBelw94RDDYF?ref=THECODE` and check the total says $183.20. The terms under it must say "for 3 cycles"; if they say "until canceled", the code is set to discount forever. Arketa shows "will be applied" even for codes that don't exist, so go by the total.
3. Set `"live": true` in `tools/insider-trainers.json`, run `python3 tools/build-insider.py` (needs `pip install segno`) and deploy.

That writes the page's code list (`insider/trainers.js`), the card image and QR (`insider/cards/`), the print-ready card (`insider/kit/print/`, 3.5x2 in with 0.125 in bleed) and the email (`emails/insider/`). `insider/kit/trainer-brief.md` is the note to send trainers; `insider/kit/` isn't deployed.

Checkout must open in its own window or tab. Arketa keeps the `?ref=` code in a first-party cookie, so inside an iframe the discount is silently dropped.

Plan prices are typed into `insider/index.html`, `tools/build-insider.py` and the trainer brief. Update all three if rates change.

### Studio pop-ups

`/emails/popups/` is the kit for Isabel: the plan, outreach emails and follow-ups with copy buttons, the two booking confirmations and the Arketa descriptions. It's generated: edit `tools/build-popup-emails.py`, then run `python3 tools/build-popup-emails.py`.

**Booking.** `/popups` embeds the Arketa service "Book a Pop-Up at OCP" (`pK1AjFMMZTHrmTtN0pd1`), one booking tool for both packages. Arketa only allows embedding from its `/iframe/` URLs. The 1200x540 Arketa covers in `popups/arketa/` come from `tools/popup-arketa.html`; re-render with `./tools/render-popup-arketa.sh`.

**Brand details.** The form posts to a Google Apps Script that adds a row to the "Studio Pop-Ups" Sheet, saves files in one Drive folder per booking, emails Isabel and sends the brand a copy. Setup steps are at the top of `tools/popup-apps-script.gs`. Its `/exec` URL goes in `POPUP_FORM_ENDPOINT` in `popups/details/index.html`. Until then the live form shows "That didn't go through" with Isabel's email. A second submission from the same email is marked "Update"; use the newest row.

After editing `popups/css/popups.css` or `popups/details/form.js`, raise the `?v=` where the pages load it.

### Shop Small sign-ups

Each sign-up from `/smallbusinesssaturday` goes to a Google Apps Script web app (`tools/shop-small-apps-script.gs`) that adds a row to the "Sign-ups" tab of the Shop Small Sheet, saves the logo and photo to the Drive folder "Shop Small 2026 uploads" as `{business-slug}-logo.ext` and `{business-slug}-photo.ext`, emails isabel@oakcliffpilates.com every field with links to both files (subject `Shop Small sign-up: {Business name}`), and emails the business its confirmation. It turns away anything after 12:00 AM Central, Thu Nov 26. To connect it (once):

1. Make a Google Sheet named "Shop Small 2026 Sign-ups", then Extensions > Apps Script.
2. Replace the editor contents with `tools/shop-small-apps-script.gs` and save.
3. Choose `setup` in the function menu and Run it. Approve the access prompt. It makes the tab and the Drive folder and shares both with Isabel.
4. Deploy > New deployment > Web app. Execute as: Me. Who has access: Anyone. Deploy.
5. Copy the web app URL (ends in `/exec`) into `SBS_FORM_ENDPOINT` at the top of the script in `smallbusinesssaturday/index.html`, then deploy the site.

Until step 5 is done the live form shows "That didn't go through". Emails send from the Google account that deployed the script.

Exporting on Wednesday night: in the Sheet, File > Download > Comma-separated values (.csv). In Drive, right-click the "Shop Small 2026 uploads" folder > Download, and Drive zips every file.

The share image `smallbusinesssaturday/img/og.jpg` comes from `tools/shop-small-og.html`; re-render it with `./tools/render-shop-small-og.sh`.

The Instagram feed post `smallbusinesssaturday/social/post.jpg` (1080x1350) and story `smallbusinesssaturday/social/story.jpg` (1080x1920) come from `tools/shop-small-social.html`; re-render both with `./tools/render-shop-small-social.sh`.

### Shop Small business features

The 25 featured businesses live in `tools/shop-small-features.json` (copy edited for length, crop focus per photo, feature order). `python3 tools/build-shop-small-features.py "<Shop Small 2026 uploads folder>"` builds everything from it and the uploads:

- `emails/shop-small-features.html`, the Friday feature email, with its images in `emails/img/sbs/`
- `emails/shop-small-features-ghl.html`, the same email for HighLevel: opens with `Hi {{contact.first_name}},` and uses `{{unsubscribe_link}}`
- `smallbusinesssaturday/features/posts/`, one 1080x1350 post per business, numbered in feature order
- `smallbusinesssaturday/features/carousel/`, the carousel covers (`part-1-cover`, `part-2-cover`, `00-cover-all`) and the closing slide
- `smallbusinesssaturday/features/shop-small-slideshow.mp4`, cover, all 25 posts and the closing slide as one 4:5 video

Carousel 1 is `part-1-cover` then posts 01 to 18. Carousel 2 is `part-2-cover` then posts 19 to 27, then `zz-closing`. Add `--no-render` to rebuild only the images and email.

The root `/` redirects to oakcliffpilates.com. No build step: Vercel serves the folder as-is.

`blackfriday/` also holds the source for the holiday 2026 Lock-In and Black Friday campaign assets. Only `index.html` and `media/` are served; `.vercelignore` keeps the generator, canvas and drafts off the site. See `blackfriday/README.md`.

## Emails

| Path | What |
| --- | --- |
| `/emails/trial/` | Preview of the 1-week unlimited trial conversion sequence (9 emails) |
| `/emails/trial/<name>.html` | Each email's HTML, ready to paste into the sending platform |
| `/emails/welcome/` | Preview of the new client welcome series, each email with its text: email 00 sells the intro offers to new clients added in Arketa (00B to those who came in on a guest pass), emails 01 to 03 follow a New Client Special purchase. All point to `/welcome` |
| `/emails/ratelock/` | Preview of the 2027 rate lock series to members (6 sends Nov 3 to Dec 31, the first in 4 versions by membership), plus one-off sends to intro offer clients (UPGRADE25, links to `/upgrade25`), prepay members and class pack buyers |
| `/emails/first-visit.html` | Thank-you email sent after a client's first class, with Amanda's animated wave |
| `/emails/sad-to-see-you-go.html` | Goodbye email for cancelled members, with the COMEBACK $10-off offer |
| `/emails/happy-birthday.html` | Birthday email with a free 7-day guest pass for a friend |
| `/emails/we-miss-you.html` | Win-back email for lapsed clients, with the $10 gift card offer |
| `/emails/black-friday-early-access.html` | Black Friday early access, Tue Nov 17: all five offers with photos and their checkout links, plus a button to `/blackfriday`. Photos are `emails/img/bf-*.jpg` |
| `/emails/black-friday-gifts.html` | Black Friday gifts send, Fri Nov 20: the $100 gift card bonus (with how it works) and the 20-class gift bundle, plus a link to all five offers. Hero is `emails/img/bf-gifts-hero.jpg` |
| `/emails/black-friday-cyber-monday.html` | Black Friday Cyber Monday send, Mon Nov 30, to the full list: "One more day." The 10-class pack and gift bundle in full, then the other three offers as linked rows |
| `/emails/black-friday-ends-tonight.html` | Black Friday last-day send, Tue Dec 1, to the full list: "Ends tonight." All five offers as linked rows, one Shop the deals button |
| `/emails/black-friday-its-black-friday.html` | Black Friday day send, Fri Nov 27, to the full list: type-only hero ("It's Black Friday."), then all five offers with photos and checkout buttons |
| `/emails/black-friday-friday.html` | Black Friday "Black Friday is Friday" send, Wed Nov 25, to the full list: all five offers as a compact linked list with one Shop the deals button. Hero is `emails/img/bf-friday-hero.jpg` |
| `/img/arketa/holiday-gift-card-bundle.jpg`, `/img/arketa/holiday-20-plus-10-bundle.jpg` | Arketa product images for the holiday gift card bundle (Give $100, get $25) and the 20 + 10 bundle (30 classes for $560), 1560x876 plus 780x438 copies. Sources `tools/holiday-giftcard-arketa.html` and `tools/holiday-20plus10-arketa.html`, rendered by the matching `tools/render-holiday-*-arketa.sh`. The 20 + 10 product description is in `img/arketa/holiday-20-plus-10-overview.txt` |
| `/holiday/social/carousel/` | Instagram carousel for the holiday offers, five 1080x1350 slides (cover, gift card, 20 + 10, how it works, ends Dec 24) and `caption.txt`. Built from `tools/holiday-carousel.html` by `tools/render-holiday-carousel.sh`, with the studio tree photos in `tools/media/` |
| `/emails/holiday/` | Holiday offer emails (gift card $25 bonus and 20 + 10, through Dec 24): launch, last call, the 20 + 10 bundle confirmation, the gift card bonus-code delivery and the Jan 15 bonus reminder, each with a plain-text version. Built by `tools/holiday-emails.py`; see `emails/holiday/README.md` for placeholders |
| `/emails/toy-drive-preclass.html` | Holiday toy drive note to members, sent 1 hour before a booked class: bring a new, unwrapped toy (with TAX SZN Accounting, by Fri Dec 11), plus the Youth180 game drive wish list (ship by Mon Dec 14). Photo is `emails/img/toy-drive-box.jpg` |
| `/emails/amanda-expired-pack.html` | Personal note from Amanda to clients with expired class packs: the Black Friday 10-class pack, $150 through Dec 1. Plain letter style with her signature photo. Uses the `{{clientFirstName}}` merge tag |
| `/emails/black-friday-unlimited.html` | Black Friday unlimited send, Mon Nov 23, to non-members, lapsed clients and intro buyers: $199 All-Studio Unlimited for new members, then the $39 new-client week as the softer option. Hero is `emails/img/bf-unlimited-hero.jpg` |
| `/emails/black-friday-all-offers.html` | Black Friday all-offers send, Sat Nov 21, to the full list: all five offers with checkout buttons. Hero is `emails/img/bf-all-offers-hero.jpg` |
| `/emails/black-friday-start-here.html` | Black Friday "Start here" send, Sun Nov 29, to non-members: the $39 new-client week (code BLACKFRIDAY) and the 10-class pack, plus a link to all five offers. Hero is `emails/img/bf-start-here-hero.jpg` |
| `/emails/black-friday-gift-card-bonus.html` | Black Friday: sends automatically after a $100 gift card purchase. Thanks the buyer and gives code GIFTCARD100 for a bonus gift card up to $100 for a friend, via the Arketa gifting page |
| `/emails/black-friday-gift-card-bonus-50.html` | Same as the $100 version for a $50 gift card purchase: code GIFTCARD50 for a bonus gift card up to $50 for a friend |
| `/emails/black-friday-bundle-pickup.html` | Black Friday: sends after the 20-class gift bundle is bought. Shows the grip socks, hoodie and tote and asks the buyer to email info@oakcliffpilates.com with their pickup studio and hoodie size |
| `/emails/gift-card-delivery.html` | Follow-up to "We miss you": delivers the $10 gift card (code BOOKED) once a lapsed client books |
| `/emails/holiday-drives.html` | Holiday drives send: the toy drive and the Youth180 board game drive, with drop-off details, the Amazon wish list and links to `/holidaydrives`. Hero is `emails/img/holiday-drives-hero.jpg` |
| `/emails/december-at-ocp.html` | December events send: Pinkmas in the Park (Dec 6), Friday Night DJ Mat Class (Dec 11), Pilates & Rum Cocktails (Dec 17) and Ugly Sweater in the Park (Dec 20), each linking to its Arketa checkout. Event images are `emails/img/december-*.jpg` (the 1600x900 Arketa headers) |
| `/emails/pilates-in-the-park.html` | Free mat Pilates with Daisy at Halperin Park, Sun Oct 25, 9 AM, with the Arketa RSVP link |
| `/emails/pilates-and-pours.html` | Pilates + Pours evening edition with Amanda at Sixty Vines Uptown, Sun Nov 15, 5/6/7 PM, with the Triple Seat ticket links |
| `/emails/cliff-club-dj-mat-class.html` | Blast for the first Cliff Club pop-up: DJ mat class with Amber and DJ IAMYU, Fri Nov 20, 6 PM, OCP Lower Greenville, with the Arketa booking link |
| `/emails/cliff-club-dj-unlimited-vip.html` | Unlimited members only: free spot at the Nov 20 DJ mat class as a thank-you, with code CLIFFCLUBVIP |
| `/emails/shop-small.html` | Shop Small with OCP invite to local businesses: free spot in the Fri Nov 27 email and on Instagram, with a $0.00 receipt and a button to `/smallbusinesssaturday`. Form closes before Thu Nov 26 |
| `/emails/shop-small-features.html` | Shop Small feature send, Fri Nov 27, to the list: all 27 businesses with photo, logo, offer, code and dates, grouped by neighborhood. Generated, see "Shop Small business features" |
| `/emails/review.html` | Review request sent after a client's third class: a button to `/review`, plus each studio's direct review link. Built by `python3 tools/build-review-email.py` |
| `/emails/booking/` | Arketa booking confirmation, class reminder and 3-hour reminder (white, dark text) with the Cliff Club events block and, until Jan 1, 2027, the rate lock banner. The preview fills Arketa's merge tags with sample data. Built by `python3 tools/build-booking-emails.py` |
| `/emails/freeclass.html` | The free class email for Arketa to send when someone submits the Free Class form, with the claim link. Built by `python3 tools/build-freeclass-email.py` |
| `/emails/img/` | Images the emails load, so they can use absolute URLs |

The email HTML is generated. Edit `tools/build-trial-emails.py`, then run `python3 tools/build-trial-emails.py`.
The welcome series works the same way: edit `tools/build-welcome-emails.py` (it reuses the trial builder's blocks), then run `python3 tools/build-welcome-emails.py`. The texts live in that file too.
The rate lock emails work the same way: edit `tools/build-ratelock-emails.py`, then run `python3 tools/build-ratelock-emails.py`.
The booking emails work the same way: edit `tools/build-booking-emails.py`, then run `python3 tools/build-booking-emails.py` and paste each file into Arketa. The rate lock banner is only built in before Jan 1, 2027, so rebuild and re-paste all three after that date.
The free class images (`freeclass/img/free-class-1200x1200.jpg`, `freeclass/img/og.jpg`, `emails/img/free-class-1200x600.jpg`) come from `tools/freeclass-image.html`; re-render them with `./tools/render-freeclass-images.sh`.
The Arketa image for the Happy Birthday Guest Pass (`img/arketa/happy-birthday-free-class.jpg`, 1560x876, plus a 780x438 copy) comes from `tools/birthday-arketa.html`; re-render it with `./tools/render-birthday-arketa.sh`.
Never rename or delete anything in `/emails/img/` once an email has been sent: inboxes keep loading it.
