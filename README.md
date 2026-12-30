# Anonymize Faces website

Support site on GitHub Pages: home page with FAQ and contact, Privacy Policy and Terms of Use, in 7 languages.

- Home page texts: `i18n/<lang>.json` (English is the reference; every language needs the same parts).
- Policy and terms: `legal/<lang>/*.md`, shown word for word.
- Look: `assets/site.css`. Page structure and settings: `build.py`.
- After any change run `python3 build.py`. Never edit the generated `.html` files by hand.
- The App Store listing and the app link to `/privacy_policy` and `/terms_of_service` (also under `/de/` etc.). Keep those addresses.
