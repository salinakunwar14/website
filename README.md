# Saha Sansar — Website

Django website for **Saha Sansar**, a healthcare communications agency in Pokhara, Nepal. The agency helps hospitals, laboratories, clinics and doctors build a clear, trustworthy online presence.

The site has three public pages (Home, Services, Packages), a contact form that saves enquiries to the database, and a Django admin where staff edit almost all page content and read enquiries.

---

## Tech stack

| Part | Tool |
| --- | --- |
| Backend | Django 6.1.4 |
| Database | SQLite (`db.sqlite3`, created by migrations) |
| Styling | Tailwind CSS 3.4.17, built into `static/css/site.css` |
| Static files (production) | WhiteNoise |
| Images | Pillow (used by Django for `ImageField` support) |
| Web server (production) | Gunicorn |
| Fonts | Google Fonts: Fraunces (display type and headings), DM Sans (body), DM Mono (numbers) |

---

## Project structure

```
sahasansar_web/
├── config/                 Django project settings
│   ├── settings.py         Settings, .env loader, email, static files, WhiteNoise
│   ├── urls.py             /admin/ and the core app routes
│   ├── wsgi.py / asgi.py   Server entry points
├── core/                   Main app
│   ├── models.py           Enquiry and all editable content models
│   ├── forms.py            EnquiryForm (contact form, honeypot spam trap)
│   ├── views.py            home, services, packages
│   ├── urls.py             /, /services/, /packages/
│   ├── admin.py            Admin setup for every model
│   ├── tests.py            Page, form and admin tests
│   └── migrations/
│       ├── 0001_initial.py             Enquiry table
│       ├── 0002_content_models.py      Content models
│       ├── 0003_enquiry_org_type_fk.py Organization types + link to Enquiry
│       └── 0004_seed_content.py        Default services, packages, team roles, steps, FAQs
├── templates/
│   ├── base.html           Shared layout: head/meta, header, footer, scripts
│   ├── home.html           Home page (hero, about, process, ethics, FAQ, contact)
│   ├── services.html       Services page
│   └── packages.html       Packages page
├── static/
│   ├── css/site.css        Built Tailwind stylesheet (committed)
│   └── images/             Logo, hero, section and share images
├── assets/css/input.css    Tailwind source + custom component classes
├── tailwind.config.js      Colours, fonts, radius, shadows, content paths
├── package.json            npm scripts for the CSS build
├── requirements.txt        Python packages
├── manage.py
└── .env                    Local secrets (not committed)
```

---

## URLs

| URL | Name | Template | What it shows |
| --- | --- | --- | --- |
| `/` | `home` | `templates/home.html` | All home sections + contact form |
| `/services/` | `services` | `templates/services.html` | All active services |
| `/packages/` | `packages` | `templates/packages.html` | All active packages with items |
| `/admin/` | — | Django admin | Enquiries and editable content |

`core/urls.py` registers the three public routes. `config/urls.py` mounts `/admin/` and includes `core.urls`.

---

## Shared layout (`templates/base.html`)

Every page extends `base.html`. It holds:

- **Head/meta**: page title, meta description, canonical link, Open Graph tags, Twitter card tags, `theme-color`, and share image `static/images/og-image.jpg`. Each page can override the title/description/OG/Twitter blocks.
- **Fonts and CSS**: Google Fonts preconnect/load and `static/css/site.css`.
- **Scroll progress line**: a thin blue line fixed at the top of the page. It fills from left to right as the page scrolls (`#scroll-progress`).
- **Header** (fixed at the top, white with a thin line and blur, shrinks from 5rem to 4rem after a small scroll):
  - Logo (`static/images/logo.jpeg`) with the text "SAHA SANSAR".
  - Desktop navigation (`md` and up): Home, Services, Packages, and a "Book a free call" button that links to `/#contact` (same words as the hero button). The current page link gets `aria-current="page"`.
  - Mobile menu button below `md`: opens a dropdown with the same links. Closes when a link is clicked.
- **Main** with a skip link ("Skip to content") for keyboard users.
- **Footer** (logo blue):
  - Logo and short agency description.
  - **Explore** column: Home, About us, Why Saha Sansar, How we work, FAQ (anchor links on the home page).
  - **Services** column: All services, Packages, Healthcare responsibility, Contact.
  - **Contact** column: email `sahasansar4u@gmail.com`, office address, working hours.
  - Bottom row: copyright year and a line saying the agency does not provide diagnosis, treatment or emergency services.
- **Back-to-top button**: a small white outlined square button with an up arrow and 6px corners (`aria-label="Back to top"`). It shows after 500 px of scroll and scrolls to the top (instant if the user prefers reduced motion).
- **Scripts**: only the mobile menu toggle and the back-to-top button. There are no scroll animations, no parallax, and no fade-in effects.

---

## Home page (`templates/home.html`)

The home page is one long page with anchored sections. The header and footer link to these anchors.

### 1. Hero — `#home`
- Plain deep blue background (`brand-deep`), taken from the logo. No gradient, no glow.
- Large left-aligned heading: "Digital communication for hospitals, labs, clinics & doctors." One colour, off-white `#F7F5F0`.
- Short paragraph about Saha Sansar's services.
- One button "Book a free call" (goes to `#contact`) and one plain underlined text link "Explore services" (goes to the services page). No arrows or icons.
- Right side: a real clinic photo (`static/images/hero.webp`, a doctor with a phone), straight in a rounded frame with a thin outline.
- Caption under the photo: "Close to your clinic, not a call centre." with the opening quote hanging outside the left edge (`.hang-quote`).

### 2. About us — `#about`
- Left column: heading "A local team with a healthcare focus." in deep navy, a short intro, and two plain text blocks (no cards): **Vision** and **Mission**. A short line at the bottom ("Serving hospitals, diagnostic labs, and clinics across Gandaki Province.") sits on the photo's bottom edge.
- Right column: a real clinic photo (`static/images/why-saha-sansar.webp`) in a rounded frame with a thin outline. On desktop the photo takes the height of the text column, so the bottoms line up.
- Three values below, as simple rows separated by lines (not cards in a row): **Connect**, **Care**, **Support**.

### 3. Why Saha Sansar — `#why`
- Light blue-grey band (`paper`).
- Left: heading "A team that understands healthcare." in deep navy (`brand-deep`, same as the hero) and intro line. Its top aligns with the first divider on the right.
- Right: four plain rows separated by lines, with a line above the first row and below the last row. Row titles use a muted navy `#2A4A66`:
  1. Made for healthcare
  2. Responsible by default
  3. Clear and practical
  4. Local, easy to reach

### 4. How we work and team — `#process`
- Heading "A simple, accountable process" and intro text.
- **Circular process diagram**: an inline SVG wheel with four step bubbles around a dashed ring:
  1. Listen (top)
  2. Assess (right)
  3. Create & approve (bottom)
  4. Measure & improve (left)
  - Blue arrows between the steps point clockwise and spin slowly (one turn every 14 seconds). The spin is off when the browser asks for reduced motion. The bubbles show labels only, no step numbers.
  - Centre text: "Our process — Repeats every round".
  - The bubble labels are fixed in the SVG. The step details come from the database.
- **Step rows**: the four steps from the `ProcessStep` model (title, description) as plain rows separated by lines, with no cards. Seeded steps match the SVG bubbles.
- **Team block**:
  - Team photo (`static/images/team.webp`) in a 4/12 column, capped at 384px wide, with a thin outline. The roles list sits to its right in an 8/12 column.
  - Heading "The people behind the work" and a two-column list from the `TeamRole` model (title + one-line description). Seeded roles: Business Development, Marketing, IT & Web, Graphic Design, Content Creation.

### 5. Healthcare responsibility — `#ethics`
- Deep blue section (`brand-deep`), plain background.
- Left: real photo (`static/images/responsibility.webp`) straight in a rounded frame.
- Right: heading "Communication that respects care", line "Four simple rules guide every project we take on.", and four plain rows separated by lines (no icons):
  1. Not medical care
  2. Reviewed by professionals
  3. Consent first
  4. Honest results
- Below the rules: "No shortcuts." in light green with a hanging quote.

### 6. FAQ — `#faq`
- Left (sticky on large screens): heading "Questions we hear from hospitals and clinics" and a short intro.
- Right: expandable questions (`<details>` items) built from the `Faq` model, with no numbers and a plus icon that turns to a close icon when open. Seeded with six questions covering what Saha Sansar is, who they work with, medical review, pricing and getting started.

### 7. Contact — `#contact`
- Left column:
  - Heading "Let's talk about your goals" and an intro paragraph.
  - Contact details with small icons: email, phone/WhatsApp ("Available on request"), office address (Bhadrakali Chowk, Pokhara-13, Gandaki Province, Nepal), working hours (Sunday–Friday, 10:00 AM – 6:00 PM). Numbers (\`13\`, the hours) use \`.num\`: DM Mono with a slashed zero.
  - A "What happens next" note below a thin top line.
- Right column: the enquiry form in a white card (`.card`).
  - Fields: Organization name, Organization type (dropdown), Your name, Email, Phone / WhatsApp (optional), Service needed (optional), Message.
  - Hidden honeypot field (`website`) inside a `.hp-field` wrapper to trap bots.
  - Server-side validation with plain-word messages, for example "That email address is not valid. Check it and try again." On error, the page shows "Some details need your attention. Please fix the fields marked below and try again." above the form, a clear sentence under each field, sets `aria-invalid`, and keeps what the user typed. The messages are defined in `core/forms.py`.
  - On success, the enquiry is saved and the page redirects to `/?sent=1#contact`, which shows "Thank you. Your message has been received." above the form.

The form also shows a CSRF token and a short consent line under the button.

---

## Services page (`templates/services.html`)

1. **Page header**: plain deep blue band. Breadcrumb (Home / Services), display title "Digital support built for healthcare teams", intro paragraph.
2. **Service list**: plain rows separated by lines, built from the `Service` model. Each row has the service title on the left and a short description on the right. There are no cards.
3. **Closing call to action**: "Not sure what you need?" with a "Book a free call" button (goes to `/#contact`).

Seeded services (9): Social Media Management, Healthcare Content Creation, Graphic Design & Branding, Website Development, Google & Local Visibility, Digital Campaigns, Doctor & Institution Profiles, Enquiry Tracking, Analytics & Reporting.

---

## Packages page (`templates/packages.html`)

1. **Page header**: plain deep blue band. Breadcrumb (Home / Packages), display title "Simple packages, shaped around you", intro paragraph (pricing coming soon).
2. **Package columns**: a 3-column grid built from the `Package` model (with its `PackageItem` list). No cards or shadows.
   - Each column has: optional note (shown on the featured column), package name, description, bullet list of items, and a price note at the bottom ("Pricing coming soon" by default).
   - The **featured** column gets a blue top line and shows its note as plain text; seeded featured package is **Growth** ("The balanced choice").
   - Seeded packages: **Starter**, **Growth** (featured), **Complete**.
3. **Closing call to action**: "Need something shaped for your team?" with a "Tell us what you need" button (goes to `/#contact`).
4. **Pricing note**: advertising budgets are separate, and final pricing depends on the agreed scope.

---

## Data models (`core/models.py`)

Most page content is stored in the database so it can be edited in the admin. Each content model has `sort_order` (lower shows first) and `is_active` (untick to hide from the site).

| Model | Fields | Used on |
| --- | --- | --- |
| `OrganizationType` | `name`, `sort_order`, `is_active` | Contact form dropdown. Seeded: Hospital, Laboratory, Clinic, Healthcare Professional, Other. |
| `Service` | `title`, `description`, `sort_order`, `is_active` | Services page rows |
| `Package` | `name`, `description`, `note`, `price_note`, `featured`, `sort_order`, `is_active` | Packages page columns |
| `PackageItem` | `package` (FK), `text`, `sort_order` | Item list in a package column |
| `TeamRole` | `title`, `description`, `sort_order`, `is_active` | Team roles in `#process` |
| `ProcessStep` | `title`, `description`, `sort_order`, `is_active` | Step cards in `#process` |
| `Faq` | `question`, `answer`, `sort_order`, `is_active` | FAQ section in `#faq` |
| `Enquiry` | `org`, `org_type` (FK, nullable), `name`, `email`, `phone`, `service`, `message`, `created_at`, `handled` | Saved from the contact form, viewed in admin |

Views pass only active records to templates, ordered by `sort_order`.

### What is in code, not the database

- All headings, paragraph copy, labels, the process wheel SVG, and icon SVGs.
- The team photo caption, contact details, office address and working hours.
- The FAQ and step-card layout (the text comes from the database).

To change those, edit the template. To change services, packages, team roles, step descriptions, FAQs or organization types, use the admin.

---

## Admin (`/admin/`)

All eight models are registered. List pages show key columns with inline editing for `sort_order`, `is_active`, `featured` and `handled`, plus filters and search. Packages have an inline editor for their items. Enquiries can be filtered by handled state, organization type and date, and searched by name, email, organization or message; `created_at` is read-only.

Create a login with:

```bash
python manage.py createsuperuser
```

Admin passwords must be at least 10 characters. Django also rejects passwords that are too common, numeric only, or too close to the username and email.

---

## Enquiry handling

- Every valid, non-spam message is saved as an `Enquiry`.
- Spam bots that fill the hidden `website` field get the normal success redirect, but nothing is saved.
- Enquiries are marked handled in the admin (`handled` checkbox).
- Email is optional. By default Django prints emails to the console. To send notifications, set `DJANGO_EMAIL_BACKEND` to an SMTP backend and the `EMAIL_*` variables in `.env` (see below).

---

## Design system

### Colours (`tailwind.config.js`)

| Token | Hex | Use |
| --- | --- | --- |
| `ink` | `#0F2233` | Darkest text |
| `brand` | `#1A73B5` | Logo blue: nav underline, links, small accents |
| `brand-deep` | `#0B3A63` | Hero and dark section background, main headings, primary buttons |
| `#2A4A66` | muted navy | Row and list titles (Why, About labels, services, steps, roles) |
| `brand-dark` | `#092C4D` | Button hover and pressed states |
| `leaf` | `#7CBF3F` | Logo green, kept for small accents |
| `lime` | `#BDE58A` | Highlight text and icons on blue |
| `paper` | `#F4F7FA` | Light blue-grey band (Why section); page background is white |
| `mist` | `#E3F0FA` | Soft blue fills, badges |
| `accent` | `#1668A8` | Links, labels, small accents |
| `body` | `#3D5060` | Body text |
| `muted` | `#516476` | Muted grey, same blue-grey family as `body` |
| `line` | `#D3DEE8` | Borders and dividers |
| `on-brand`, `on-brand-soft`, `on-brand-mute` | blues | Text on dark sections |
| `danger`, `danger-bg`, `danger-line` | reds | Form errors |
| `success` | `#9ED18B` | Success box border |

The palette comes from the logo: one dominant blue (`brand`) with blue tints, plus the logo green as a small highlight (`leaf`, `lime`). All greys share one blue-grey family.

Fonts: one family for the site. `font-heading` and `font-body` are both DM Sans. DM Mono (`font-num`) is used for numbers only, so zeros have a slash. Small text never uses a light weight. Letter spacing is normal (no squeezed headings). Corner radius tokens: `card`, `btn` and `field` are all 6px. Primary buttons use deep navy (`brand-deep`), and big headings on dark bands use off-white `#F7F5F0`. There is one small blue-tinted shadow token, `rest`, used on the contact form only.

### Custom classes (`assets/css/input.css`)

Page-level components and helpers are written as plain CSS in `assets/css/input.css` and built with Tailwind. They include:

- Layout: `.page-wrap`, `.section-pad`
- Display type: `.type-display` (fluid, up to 4.75rem), `.type-h2`, `.type-h3`, `.type-lead`, `.type-small`
- Type helpers: `.num` (DM Mono, slashed zero), `.hang-quote` (opening quotes hang outside the text edge)
- Buttons and the form card: `.btn`, `.btn-primary`, `.btn-secondary`, `.btn-light`, `.card`
- Form: `.field`, `.field-label`, `.field-error-msg`, `.hp-field`
- Interaction: `.row-link` (left-gutter accent bar on hover), `.row-label`, `.photo-figure` / `.figure-caption`, `.header-inner` / `.is-scrolled`
- Navigation and states: `.nav-link`, `.footer-link`, `.skip-link`, `.faq-item`, `.faq-icon`, `.back-to-top`, `.on-dark`

### Layout rules

- Every section sits inside `.page-wrap` (max 1600px, with side padding that grows with the screen) on the same left and right edges. Headings, text and photos start on those edges.
- All text is left-aligned. Buttons share one height and style and sit in one row.
- Use plain white or a real brand colour background. No cream, no gradient orbs, no glow.
- Prefer plain lists and lines over cards. Only the contact form uses a card.
- No uppercase micro labels above headings, no bullet dots between words, no numbered steps, no icons on buttons, no left accent lines.
- `html { scrollbar-gutter: stable }` and `body { overflow-x: clip }` keep the page from jumping or scrolling sideways.

### Motion

- All headings, text and photos are visible at once. There are no scroll fade-ins, no reveal system, and no IntersectionObserver.
- Motion is only tied to actions, with fast-in / slow-out timing (150ms in, 240ms out, ease-out):
  - Nav links shift colour on hover; the current page keeps a static navy underline.
  - Rows with `.row-link` (Connect/Care/Support, Why, process steps, services) show a 2px navy bar in the left gutter and darken only that row's label on hover. Text stays on the same left edge.
  - The sticky header shrinks from 5rem to 4rem after 10px of scroll. It is fixed, so the page does not jump.
  - The hero caption (`.figure-caption`) shifts 2px right when you hover its photo.
  - Buttons shift colour and lift 1px on hover. Form focus is a crisp navy border with a 2px ring, same 6px corners.
- The process wheel arrows spin once every 14 seconds. There are no bouncing arrows, floating icons, or scroll hijacking.
- With `prefers-reduced-motion: reduce`, the row bar, caption shift, button lift and wheel spin are off.

Tailwind scans only `./templates/**/*.html` for class names. If you add Tailwind classes in a Python file, add that path to `content` in `tailwind.config.js`.

### Images (`static/images/`)

| File | Used for |
| --- | --- |
| `logo.jpeg` | Header and footer logo |
| `hero.webp` | Home hero photo (doctor with a phone) |
| `why-saha-sansar.webp` | About section photo (doctor with a tablet) |
| `team.webp` | Team block photo in `#process` |
| `responsibility.webp` | Healthcare responsibility section photo |
| `og-image.jpg` | Social share image (1200×630) |

---

## Local setup

```bash
python -m venv venv
venv/Scripts/activate        # Windows (use source venv/bin/activate on Linux/macOS)
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Create the `.env` file by hand with at least `DJANGO_SECRET_KEY` before the first run (see below).

Open `http://127.0.0.1:8000/`.

Notes:

- `migrate` creates the database and runs the seed migration, so the pages have content straight away.
- Set `DJANGO_DEBUG=True` in `.env` for local work so Django serves static files. Without it, run `python manage.py collectstatic` first.
- The built stylesheet is committed at `static/css/site.css`, so Node is only needed when you change styles.

## Environment variables (`.env` in the project root)

The project reads `.env` with a small built-in loader (no extra package). Format: one `KEY=VALUE` per line; lines starting with `#` are ignored.

```
DJANGO_SECRET_KEY=change-me-to-a-long-random-string
DJANGO_DEBUG=False
DJANGO_ALLOWED_HOSTS=example.com,www.example.com
```

- `DJANGO_SECRET_KEY`: required. The site will not start without it. Use a long random string. Never commit `.env`.
- `DJANGO_DEBUG`: default `False`.
- `DJANGO_ALLOWED_HOSTS`: comma-separated host names. Default `localhost,127.0.0.1,testserver`.
- `DJANGO_EMAIL_BACKEND` (optional): for example `django.core.mail.backends.smtp.EmailBackend`, plus `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `EMAIL_USE_TLS`, `DEFAULT_FROM_EMAIL`.

## Stylesheet build (Tailwind)

```bash
npm install
npm run build:css      # writes static/css/site.css (minified)
npm run watch:css      # rebuild on save while developing
```

Tailwind config is in `tailwind.config.js`; source CSS is in `assets/css/input.css`. Rebuild and commit `static/css/site.css` whenever template classes or `input.css` change, because the templates load the built file, not Tailwind at runtime.

## Tests

```bash
python manage.py collectstatic --noinput
python manage.py test
```

`collectstatic` is needed once so the hashed static files exist for the tests (WhiteNoise manifest storage). The tests cover:

- All three pages load (HTTP 200), each has a unique title, one `<h1>`, OG tags, a skip link, and no Tailwind CDN script.
- The contact form has CSRF and all named fields.
- Valid form submission saves an enquiry and redirects; the success message shows.
- Invalid submission shows errors, keeps input and sets `aria-invalid`.
- The honeypot drops spam silently.
- All models are registered in the admin, and their list and add pages load.

## Production checklist

- Set `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS`, and keep `DJANGO_DEBUG=False`.
- Run `python manage.py migrate` and `python manage.py collectstatic`.
- Run with Gunicorn: `gunicorn config.wsgi:application`.
- Serve over HTTPS.
- Back up `db.sqlite3` (or switch `DATABASES` to a server database) if you expect regular enquiries.
