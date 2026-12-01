# Physics with Era

Website for **Eranda Aththanayake's 2029 A/L Physics class**: a static single page, published with GitHub Pages.

## Put it online (one time, about 3 minutes)

1. Create a new repository on GitHub, for example `physics-with-era`.
   It must be **Public** for free GitHub Pages.
2. Upload everything in this folder, including the hidden `.github` folder, to the `main` branch.
   You can drag and drop it into **Add file → Upload files**, or run:
   ```bash
   git remote add origin https://github.com/<your-username>/physics-with-era.git
   git push -u origin main
   ```
3. In the repository, go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
4. Open the **Actions** tab. The "Deploy to GitHub Pages" run takes about a minute.
   The site will be at `https://<your-username>.github.io/physics-with-era/`.

Every later push to `main` re-publishes the site automatically.

## Using your own domain (optional)

1. **Settings → Secrets and variables → Actions → Variables → New repository variable**.
   Name it `SITE_DOMAIN` and set the value to, for example, `join.physicswithera.lk` (no `https://`).
2. At your domain provider, add a **CNAME** record pointing `join` to `<your-username>.github.io`.
3. **Settings → Pages → Custom domain**: enter the same domain and tick **Enforce HTTPS** once it's available.
4. Re-run the workflow from the Actions tab.

The workflow fills in the `__DOMAIN__` placeholders in `site/` (canonical URL, share image, sitemap)
and writes the `CNAME` file automatically. You never need to edit them by hand.

## Security and privacy (built in)

- **No third-party requests.** Fonts are self-hosted in `site/fonts/`, so visitors' browsers never contact Google or anyone else.
  The page has no analytics, trackers or cookies, and it stores no data.
- **Content-Security-Policy** (in a `<meta>` tag): scripts may only run from this site, and only the exact inline script that is shipped.
  `tools/prepare.py` recalculates the script hashes automatically on every deploy, so editing the script never breaks the site.
  Forms can't post anywhere, the page can't be embedded with `<object>`, and plain HTTP requests are upgraded to HTTPS.
- **Referrer policy** `strict-origin-when-cross-origin`, and every external link uses `rel="noopener noreferrer"`.
- **Registration form**: nothing is stored on the site. The details only go into a WhatsApp message that the student sends themselves.
  A note under the form says this in Sinhala and English.
- `site/_headers` adds HSTS, X-Frame-Options, Permissions-Policy and similar headers **if** the site is moved to Netlify or Cloudflare Pages.
  GitHub Pages can't send custom headers, so for those headers on GitHub, put the custom domain behind Cloudflare (free plan)
  and add the same headers there as a "Transform Rule".

**Account checklist (do once):**
1. Turn on **two-factor authentication** on the GitHub account (Settings → Password and authentication).
2. **Settings → Pages**: tick **Enforce HTTPS**.
3. **Settings → Branches → Add rule** for `main`: tick "Do not allow force pushes" and "Do not allow deletions".
4. Never commit passwords, API keys or students' personal data to this repository. It is public.

## SEO (built in)

- A descriptive `<title>` and meta description in English and Sinhala, a canonical URL, `robots` meta, `sitemap.xml` and `robots.txt`.
- Open Graph and Twitter cards (a 1200×630 share image) for WhatsApp, Facebook and X previews.
- Structured data (JSON-LD) for the website, the teacher (Person), the institute (EducationalOrganization)
  and the **Course** with its Galle, Kandy and online class schedules. This helps Google show rich results.
- `lang="si"`, alt text on every image, one `<h1>`, and width and height on images (no layout jumps).
- Fast loading: about 600 KB total, preloaded hero image and fonts, lazy-loaded photos below the fold, no blocking third-party CSS.

**Get on Google (do once, about 10 minutes):**
1. Go to **search.google.com/search-console** → Add property → **URL prefix** → enter the site address.
2. Choose **HTML tag** verification and copy only the code inside `content="..."`.
3. In GitHub: **Settings → Secrets and variables → Actions → Variables → New repository variable**,
   name `GOOGLE_SITE_VERIFICATION`, value = that code. Re-run the workflow, then click **Verify** in Search Console.
4. In Search Console → **Sitemaps**, submit `sitemap.xml`.
5. Create a free **Google Business Profile** for "Physics with Era" (category: Tutoring service) and put the website link on it.
6. Link to the site from the Facebook page, YouTube channel descriptions, TikTok bio and physicswithera.lk.
   Links from your own well-known pages help Google trust the new site.
7. A custom domain (for example `join.physicswithera.lk`, see above) ranks and looks better than a github.io address.

When class dates change, update the visible text **and** the `startDate` values in the JSON-LD in `index.html`.

## Folder layout

```
.github/workflows/pages.yml   automatic deploy
tools/prepare.py              fills in address, CSP hashes, Google verification (run by the workflow)
site/                         the website (this is what gets published)
  index.html  404.html  favicon.svg  apple-touch-icon.png  icon-512.png
  site.webmanifest  robots.txt  sitemap.xml  _headers  .nojekyll
  img/                        photos (WebP) and og.jpg share image
  fonts/                      self-hosted Archivo + Noto Sans Sinhala (SIL Open Font License)
```

---

## Developer notes

A static, single-page website for Eranda Aththanayake's 2029 A/L Physics class.
There is no build step, no server code and no database. Upload the folder as it is.

## Files (inside `site/`)

| File | What it is |
|---|---|
| `index.html` | The whole site: HTML, CSS and JS inline |
| `img/` | Optimised WebP photos, plus `og.jpg` (1200×630 social share image) |
| `favicon.svg` | Browser tab icon |
| `404.html` | "Page not found" page |
| `robots.txt`, `sitemap.xml` | For search engines |

Total size is about 380 KB.

## The address placeholder

Files in `site/` contain the placeholders `__DOMAIN__` and `__CSP_SCRIPT_HASHES__`. **On GitHub the workflow fills them in for you.**
If you host somewhere else, run `python3 tools/prepare.py --domain your.domain` on a copy before uploading. `__DOMAIN__` appears in
`index.html`, `robots.txt` and `sitemap.xml` (each once or more).
Replace it with the real host name, without `https://` and without a trailing slash, for example:

```bash
python3 tools/prepare.py --domain join.physicswithera.lk
```

(run that inside `site/`). This sets the canonical URL, the Open Graph and social share image URLs, the structured data, the robots file and the sitemap.

## Hosting

Any static host works, such as Netlify, Cloudflare Pages, Vercel, GitHub Pages, or a normal cPanel or Apache public folder.

- Serve over **HTTPS**.
- Configure `404.html` as the not-found page. Netlify and Cloudflare Pages pick it up automatically.
- Recommended cache headers: long cache for `/img/*`, short cache or `no-cache` for `index.html`.
- If this sits on a subdomain or path of physicswithera.lk, the existing site does not need any changes.

## External resources the page loads

- Nothing. The fonts are self-hosted and there are no analytics, no trackers and no third-party scripts.
  Add Google Analytics or a Meta Pixel here if the client wants them.

## How the registration form works

The form has **no backend**. When submitted, it checks that every field is filled in, builds a message
and opens WhatsApp (`wa.me/94771987808`) with the student's details already typed in.
The student then taps Send in WhatsApp.
If you'd rather collect sign-ups in a sheet or by email, replace the `fm.onsubmit` handler near the
end of `index.html`. Examples: Google Apps Script web app, Formspree, Netlify Forms.

## Things the client may want to update

- **Countdown target**: in `index.html`, search `new Date('2026-12-21T13:30:00+05:30')`.
  When it reaches zero, the strip switches to a "classes have started" message.
- **Class dates and venues**: search `id="classes"`. Also update the matching radio options in the form.
- **Ranks list**: the `R=[...]` array in the script (rank, district, name, index number).
- **Student stories**: the `<article class="st">` blocks. The full text of each story is in its `<template>`.
- **Features**: the `F=[...]` array (title, text, SVG icon path).

## Image quality note

Some photos came from the earlier draft at low resolution:

- `class-in-session.webp` is 350×220
- `notes-and-study-packs.webp` is 420×220
- `eranda-teacher.webp` is 265×490

Swap in the original photos at about 1600 px on the long side, saved as WebP at quality 80, before launch.
Keep the same file names.

## Accessibility and performance

- Animations stop when the visitor's system has "reduce motion" turned on.
- 3D card tilt only runs on devices with a mouse.
- The background animation pauses when the browser tab is hidden.
- All images except the hero photo are lazy-loaded.
