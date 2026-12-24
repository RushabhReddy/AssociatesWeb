# capratikgujarathi.com

Static website for Pratik Gujrathi & Associates, Chartered Accountants, Pune.
Rebuilt from the original Framer design as plain HTML, CSS and a little JavaScript
so it can be hosted for free on GitHub Pages (or any static host).

## Layout

```
build.py            All page content and templates. Run it to regenerate the HTML.
index.html          Home
about/              About Us
services/           Services index and one folder per service
contact/            Contact form and addresses
thank-you/          Form submission landing page
404.html            Not-found page
assets/css/style.css
assets/js/main.js   Mobile nav, FAQ accordion, counters, process tabs
assets/img/         Compressed site images, logo and favicons
sitemap.xml, robots.txt, CNAME
```

## Editing content

All text lives in `build.py` in plain Python lists and dictionaries near the top
of the file (services, FAQ, team, stats, process steps, contact details). Edit
there, then regenerate the pages:

```bash
python3 build.py
```

Commit the regenerated HTML along with `build.py`. No Node, npm or other
dependencies are needed. Python 3.8 or newer is enough.

## Preview locally

```bash
python3 -m http.server 8000
```

Then open <http://localhost:8000/>. Absolute paths (`/assets/...`) are used, so
the site must be served from the domain root, not a sub-folder.

## Forms

The contact form and the newsletter box post to [FormSubmit](https://formsubmit.co),
a free form-to-email relay that needs no account. The receiving inbox is set by
`FORM_EMAIL` in `build.py`. The first submission triggers a one-time activation
email to that inbox; click the link in it and every later submission is delivered
normally. Successful submissions redirect to `/thank-you/`.

## Deploying to GitHub Pages

1. Push this repository to GitHub.
2. In the repository settings, open **Pages** and set the source to **GitHub Actions**.
   The workflow in `.github/workflows/deploy.yml` publishes the site on every push to `main`.
3. Under **Custom domain**, enter `www.capratikgujarathi.com` and keep **Enforce HTTPS** on.
4. At the domain registrar, point DNS at GitHub Pages:
   - `www` CNAME record to `<github-username>.github.io`
   - Apex `A` records to `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`

The `CNAME` file in the repository root keeps the custom domain setting across deploys.
