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
| Fonts | Google Fonts: Fraunces (headings), DM Sans (body), Caveat (hand-written notes) |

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
- **Header** (sticky, light paper colour):
  - Logo (`static/images/logo.jpeg`) with the text "SAHA SANSAR".
  - Desktop navigation (`md` and up): Home, Services, Packages, and a "Get in Touch" button that links to `/#contact`. The current page link gets `aria-current="page"`.
  - Mobile menu button below `md`: opens a dropdown with the same links. Closes when a link is clicked.
- **Main** with a skip link ("Skip to content") for keyboard users.
- **Footer** (dark forest green):
  - Logo, short agency description and hand-written line "Made with care in Pokhara."
  - **Explore** column: Home, About us, Why Saha Sansar, How we work, FAQ (anchor links on the home page).
  - **Services** column: All services, Packages, Healthcare responsibility, Contact.
  - **Contact** column: email `sahasansar4u@gmail.com`, office address, working hours.
  - Bottom row: copyright year and a line saying the agency does not provide diagnosis, treatment or emergency services.
- **Back-to-top button**: shows after 500 px of scroll and scrolls to the top (instant if the user prefers reduced motion).
- **Scripts**: header shadow on scroll, mobile menu toggle, back-to-top, and a `reveal` animation that fades sections in when they scroll into view (IntersectionObserver, with a fallback that shows them at once).

---

## Home page (`templates/home.html`)

The home page is one long page with anchored sections. The header and footer link to these anchors.

### 1. Hero — `#home`
- Dark forest green background.
- Small label: "Pokhara-13, Gandaki Province • B2B healthcare agency".
- Main heading: "Digital communication for hospitals, labs, clinics & doctors." with an underline scribble effect.
- Short paragraph about Saha Sansar's services.
- Two buttons: "Book a free call" (goes to `#contact`) and "Explore services" (goes to the services page).
- Hand-written note with an arrow: "A free call, a simple plan."
- Right side: photo card (`static/images/hero.webp`) with a "Pokhara / Nepal" stamp and the caption "Close to your clinic, not a call centre."

### 2. About us — `#about`
- Heading "A local team with a healthcare focus." and a short intro.
- Two paper-note cards with tape: **Vision** ("A trusted growth partner") and **Mission** ("Clear, ethical communication").
- Three numbered values below: **01 Connect**, **02 Care**, **03 Support**.

### 3. Why Saha Sansar — `#why`
- Left: photo card (`static/images/why-saha-sansar.webp`) with tape and a small "Pokhara — Local team, close to your clinic." badge.
- Right: heading "A team that understands healthcare.", intro line, and four numbered points:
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
  - Green arrows between the steps point clockwise and spin slowly (one turn every 14 seconds). The spin is off when the browser asks for reduced motion.
  - Centre text: "Our process — Repeats every round".
  - The bubble labels are fixed in the SVG. The detailed cards come from the database.
- **Step cards**: a two-column grid of cards built from the `ProcessStep` model (number, title, description). Seeded steps match the SVG bubbles.
- **Team block**:
  - Team photo (`static/images/team.webp`) in a paper-frame style with tape and the caption "The people behind the work — five roles, one focus."
  - A grid of role cards from the `TeamRole` model (title + one-line description). Seeded roles: Business Development, Marketing, IT & Web, Graphic Design, Content Creation.

### 5. Healthcare responsibility — `#ethics`
- Dark green section.
- Left: photo card (`static/images/responsibility.webp`) with an "Approved before it goes live — Every post, every time." badge.
- Right: heading "Communication that respects care", line "Four simple rules guide every project we take on.", hand-written "No shortcuts.", and four rules with shield icons:
  1. Not medical care
  2. Reviewed by professionals
  3. Consent first
  4. Honest results

### 6. FAQ — `#faq`
- Left: heading "Questions we hear from hospitals and clinics", short intro, hand-written "Ask us anything."
- Right: expandable questions (`<details>` items) built from the `Faq` model, numbered 01, 02, … with a plus icon that turns to a close icon when open. Seeded with six questions covering what Saha Sansar is, who they work with, medical review, pricing and getting started.

### 7. Contact — `#contact`
- Left column:
  - Heading "Let's talk about your goals", hand-written line, and an intro paragraph.
  - Contact details with icons: email, phone/WhatsApp ("Available on request"), office address (Bhadrakali Chowk, Pokhara-13, Gandaki Province, Nepal), working hours (Sunday–Friday, 10:00 AM – 6:00 PM).
  - A "What happens next" note.
- Right column: the enquiry form in a paper-note card with tape.
  - Fields: Organization name, Organization type (dropdown), Your name, Email, Phone / WhatsApp (optional), Service needed (optional), Message.
  - Hidden honeypot field (`website`) inside a `.hp-field` wrapper to trap bots.
  - Server-side validation. On error, the page shows a summary box and a message under each field, uses `aria-invalid`, and keeps what the user typed.
  - On success, the enquiry is saved and the page redirects to `/?sent=1#contact`, which shows "Thank you. Your message has been received." above the form.

The form also shows a CSRF token and a short consent line under the button.

---

## Services page (`templates/services.html`)

1. **Page header**: breadcrumb (Home / Services), hand-written line "One team for the whole picture.", title "Digital support built for healthcare teams", intro paragraph.
2. **Service cards**: a responsive 3-column grid (2 on tablet, 1 on mobile) built from the `Service` model. Each card has the service title, a large background number (01, 02, …), and a short description. Every second/third card in a row is offset down on large screens for a staggered look.
3. **Closing call to action**: "Not sure what you need?" with a "Book a free call" button (goes to `/#contact`) and the note "A simple hello is enough."

Seeded services (9): Social Media Management, Healthcare Content Creation, Graphic Design & Branding, Website Development, Google & Local Visibility, Digital Campaigns, Doctor & Institution Profiles, Enquiry Tracking, Analytics & Reporting.

---

## Packages page (`templates/packages.html`)

1. **Page header**: breadcrumb (Home / Packages), hand-written line "Start small, grow steadily.", title "Simple packages, shaped around you", intro paragraph (pricing coming soon).
2. **Package cards**: a 3-column grid built from the `Package` model (with its `PackageItem` list).
   - Each card has: optional hand-written note, package name, description, checklist of items, and a price note at the bottom ("Pricing coming soon" by default).
   - A package marked **featured** gets the dark green style, a slight upward shift on desktop, and shows its hand-written note; seeded featured package is **Growth** ("The balanced choice").
   - Seeded packages: **Starter**, **Growth** (featured), **Complete**.
3. **Closing call to action**: "Need something shaped for your team?" with a "Tell us what you need" button (goes to `/#contact`) and the note "We'll shape it with you."
4. **Pricing note**: advertising budgets are separate, and final pricing depends on the agreed scope.

---

## Data models (`core/models.py`)

Most page content is stored in the database so it can be edited in the admin. Each content model has `sort_order` (lower shows first) and `is_active` (untick to hide from the site).

| Model | Fields | Used on |
| --- | --- | --- |
| `OrganizationType` | `name`, `sort_order`, `is_active` | Contact form dropdown. Seeded: Hospital, Laboratory, Clinic, Healthcare Professional, Other. |
| `Service` | `title`, `description`, `sort_order`, `is_active` | Services page cards |
| `Package` | `name`, `description`, `note`, `price_note`, `featured`, `sort_order`, `is_active` | Packages page cards |
| `PackageItem` | `package` (FK), `text`, `sort_order` | Checklist inside a package card |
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
| `ink` | `#14251F` | Darkest text |
| `forest` | `#1E3A0E` | Headings, dark sections, buttons |
| `forest-deep` | `#16290A` | Hero background |
| `paper` | `#FBF8F2` | Page background |
| `mint` | `#EAF4DF` | Soft green fills, badges |
| `accent` | `#377018` | Links, numbers, small accents |
| `caution` | `#E9B04B` | Hand-written text on dark backgrounds |
| `body` | `#55655F` | Body text |
| `muted` | `#5F6F69` | Secondary text |
| `line` | `#E5E7DF` | Borders and dividers |
| `on-forest`, `on-forest-soft`, `on-forest-mute` | greens | Text on dark sections |
| `danger`, `danger-bg`, `danger-line` | reds | Form errors |
| `success` | `#B9D9A8` | Success box border |

Fonts: `font-heading` = Fraunces, `font-body` = DM Sans, `font-hand` = Caveat. Corner radius tokens: `card` (12px), `btn` (10px), `field` (8px). Shadows: `rest` and `raised`.

### Custom classes (`assets/css/input.css`)

Page-level components and helpers are written as plain CSS in `assets/css/input.css` and built with Tailwind. They include:

- Layout: `.page-wrap`, `.section-pad`
- Text: `.type-display`, `.type-h2`, `.type-h3`, `.type-lead`, `.type-small`, `.eyebrow`, `.eyebrow-dark`, `.hand`, `.scribble` / `.scribble-light`
- Paper style: `.note`, `.tape`, `.tape-center`, `.photo-print`, `.stamp`
- Buttons and cards: `.btn`, `.btn-primary`, `.btn-light`, `.btn-ghost`, `.card`, `.card-hover`
- Form: `.field`, `.field-label`, `.field-error-msg`, `.hp-field`
- Navigation and effects: `.site-header`, `.nav-link`, `.footer-link`, `.mobile-nav-link`, `.skip-link`, `.faq-item`, `.faq-icon`, `.back-to-top`, `.reveal`, `.reveal-delay-1`, `.reveal-delay-2`, `.on-dark`

Tailwind scans only `./templates/**/*.html` for class names. If you add Tailwind classes in a Python file, add that path to `content` in `tailwind.config.js`.

### Images (`static/images/`)

| File | Used for |
| --- | --- |
| `logo.jpeg` | Header and footer logo |
| `hero.webp` | Home hero photo |
| `why-saha-sansar.webp` | "Why Saha Sansar" section photo |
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
