# AeroAvionics Toolkit

A small, offline-capable study companion for Turkish-speaking avionics technicians and students. Search in Turkish or English, compare units, and organize personal practice notes. No account, package manager, API key or build step is required.

## Quick start

Open **index.html** in a modern desktop browser. For a stable local origin, run `python3 -m http.server 8000 --bind 127.0.0.1` from this directory and visit http://127.0.0.1:8000. For phones, serve the same file via HTTPS. A hosted page requires a connection to load. The downloaded HTML contains all runtime resources.

## Try it

| Tool | Example |
| --- | --- |
| ATA | Search for “ATA 34”, “pitot” or “elektrik” across 47 selected chapters. Category filters are study shortcuts. |
| Sözlük | Look up DFDR or search Turkish definitions without accents. |
| Birimler | Convert 1,000 ft to 304.8 m. Use 1000 without a thousands separator. |
| Elektrik | Choose any pair of positive DC quantities. 28 V and 2 A give 14 Ω and 56 W. |
| AWG | Compare 4/0 through 40 AWG using nominal solid round geometry. |
| NRC | Enter English observations and verified actions. Copy the formatted draft. Empty fields are omitted. |
| Parçalar | Add, edit, find, delete and export personal parts entries. |
| Notlar | Manage searchable study notes and export JSON. |

## Limits and privacy

This is an independent educational project. No manufacturer or authority endorses it. Never use it to authorize maintenance, select wire, certify work or replace controlled manuals. Chapter assignments and abbreviations vary. Use the current approved data for the aircraft and configuration.

The NRC tool formats text locally. It does not translate, validate or invent outcomes. Drafts disappear on reload. Save form edits before switching tools. Parts and notes use browser local storage when available. They are unencrypted, may be lost when site data is cleared and are not synchronized. Local file persistence varies by browser. Export before changing devices or origins. JSON is for external use, with no built-in import. Avoid confidential records, identifiers and proprietary documents. The application makes no external requests.

## Technical notes

The app uses SI conversion ratios and affine temperature conversions. For a resistive DC load it uses V = IR and P = VI. For gauge n (4/0 corresponds to −3), diameter in mm is 0.127 × 92^((36−n)/39). Area is πd²/4. Results are rounded for display.

Reference links for contributors

- [Common ATA chapters · flydocs](https://flydocssupport.kayako.com/article/905-ata-chapter)
- [FAA AIM · abbreviations](https://www.faa.gov/air_traffic/publications/aim_html/appendix_4.html)
- [NIST SP 811 · conversion factors](https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors)
- [American wire gauge · UCSB](https://web.physics.ucsb.edu/~phys13CH/awg.pdf)

## Development

Edit index.html directly. To run the optional browser tests with Python 3, install Playwright with `python3 -m pip install playwright`, run `python3 -m playwright install chromium`, then `python3 test_app.py`. Tests use a temporary browser profile.

Contributions are welcome. Include a public reference for technical changes, a reproducible example and a test when applicable. Use fictional sample data only. See LICENSE for MIT terms.
