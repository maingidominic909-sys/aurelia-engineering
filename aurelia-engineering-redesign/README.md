# Aurelia Engineering — bespoke corporate website

A responsive, six-page website for a Kenya-focused engineering and construction company. This project uses plain HTML, CSS and JavaScript; no build step or runtime package is required.

## Preview

```bash
python server.py
```

Routes: `/`, `/about`, `/services`, `/projects`, `/equipment`, `/contact`.

## Art direction

The redesign uses a restrained midnight-navy, charcoal, warm-ivory and muted-bronze palette; Cormorant Garamond headlines; Manrope body and navigation; and a precise editorial grid. Page compositions differ by purpose: cinematic home page, editorial company overview, searchable engineering directory, reference-photo folio, equipment dossier and direct enquiry page. Service entries are presented as scannable rows, not a grid of repeated cards. Motion is restrained and reduced-motion preferences are respected.

## Content integrity and launch checklist

Edit `data.js` to update the brand, catalogue, equipment descriptions and verified business details. Do not publish unverified project records, client names, contacts, qualifications, certifications, fleet ownership, specifications or performance claims. These details are intentionally omitted or identified as pending verification. The contact map is omitted until a real office location is verified.

Photography is locally hosted and configured in `assets/africa/image-config.js`, with source, author and license records in `assets/africa/attribution.json` and the footer disclosure. It is third-party reference photography, not Aurelia projects, personnel or fleet evidence. Replace it with approved, licensed company photography where available. Keep explicit photo-pending labels when a relevant, licensed image cannot be verified.

The enquiry form is a front-end demonstration: it validates fields and stores a sample record in the visitor's browser only. It does not deliver enquiries to the company, and file attachments are not uploaded. Before launch, configure a secure server-side endpoint, email/CRM delivery, privacy notice and appropriate document handling. Publish telephone, email, WhatsApp, office address and social links only after company verification.

## Technical and audit notes

- All six routes are supported by the lightweight static server; service details and reference-image details use accessible in-page dialogs.
- The service directory contains 177 entries across 12 disciplines, with live search, category filtering, discipline navigation and service-prefilled enquiries.
- The portfolio is an editorial reference gallery, not a list of completed company projects. Images are labelled as third-party references.
- Equipment is organized by drilling, earthmoving/construction and water engineering. Ownership, access, availability and specifications are explicitly subject to confirmation.
- The image registry contains locally stored African-context photographs with source, author and license records. All 177 service rows now resolve to a relevant category-specific reference image; the registry permits reuse where the library does not contain 177 distinct service photographs. These remain third-party references, not Aurelia project evidence.
- Service image assignments use discipline-specific defaults when a row has no individually curated image. Review the actual visual fit before launch and replace reference photography with approved company images when available. Do not present reference imagery as company work.
- Current browser QA: all six routes returned HTTP 200; tested at 1440, 768 and 390 px widths with no horizontal overflow, missing image alt attributes or JavaScript exceptions. Images loaded in browser checks. Search/filtering, service details, project-reference filtering and modal, mobile navigation and enquiry validation were checked.
- Google Fonts are referenced externally with local serif/sans-serif fallbacks. Image assets are served locally; no external map or social-media embeds are used.
