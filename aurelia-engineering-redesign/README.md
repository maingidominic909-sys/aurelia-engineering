# Aurelia Engineering

A six-page, photo-led engineering site built with static HTML, CSS and JavaScript.

```sh
python server.py
```

Preview at `http://localhost:8000`. Routes: `/`, `/about`, `/services`, `/projects`, `/equipment`, `/contact`. The existing Vercel rewrite serves the entry point for direct navigation; set the Vercel project root to this directory. No build step or application dependencies are required.

## Content and launch notes

- Edit `data.js` for service and equipment information and verified contact details. The original logo artwork and brand blue (`#258bd0`) are preserved.
- The service directory supports live search, discipline filtering, deep links, service details and enquiry prefills. Equipment enquiries prefill the selected item; the reference gallery has filters and photo details.
- Photography and clearly labelled AI-generated illustrations are locally hosted WebP. `assets/africa/image-config.js` contains the gallery registry and site credit entries; `assets/africa/attribution.json` records original photo sources and licences. The photographs are third-party Kenyan and East African references. Neither reference photos nor illustrations depict Aurelia work, personnel or fleet. Use approved company photos and verified project records if supplied.
- No verified telephone, email, office address or submission endpoint is present. The contact form validates fields and downloads a text brief without storing or transmitting it. Setting a verified `email` enables an email-draft handoff, not server-side delivery. For in-site delivery, configure an approved endpoint and privacy handling before launch.
- Display and body fonts are self-hosted under their included Open Font Licenses.

## Checks

```sh
node --check app.js
node --check data.js
node --check assets/africa/image-config.js
```

The six routes were checked in Chromium at 320, 390, 540, 768, 1024, 1440 and 1920 px for direct navigation, overflow and image loading. Interaction checks covered mobile navigation, service search and deep links, native dialogs, reference filtering and photo cycling, form validation and download, and equipment enquiry prefilling. There is no repository lint or build script.
