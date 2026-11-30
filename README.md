# World News in One Image — Sunday 29 November 2026

Entry for make.fun bounty **"Sum up 29 November's world news in one image"**
(`news-image-20261129`, $100, ends 1 Dec 2026 00:00 UTC).

## What it is

`main.ts` (Node 22, standard library only) copies the poster `entry.png`
beside it to `/output/entry.png` — a whole 1024×1024 PNG, 122 KiB, well
under the 1 MiB cap. No network at runtime; two runs write identical bytes.

## The image

A newspaper-style poster of Sunday 29 November 2026, researched from the
day's reporting:

- **Hero — Spain swings right:** the People's Party and far-right Vox win a
  majority in the snap election; PM Pedro Sánchez concedes after eight
  years in power.
- **Middle East — Pakistan sends troops to Saudi Arabia:** Islamabad deploys
  forces under a defence pact after Houthi attacks on Jeddah and gas sites.
- **Ukraine — 1,246 drones downed in one night:** Russia reports a record
  interception; strikes across Ukraine kill at least 10 people.
- **Energy — Tankers hit mines in the Strait of Hormuz:** two oil tankers
  struck as the US blockade of Iran continues.
- **Gaza — Gaza stabilisation force approved:** Israel backs a pilot
  deployment of the international force to disarm Hamas.
- **Business — SpaceX–Tesla $3.4tn merger nears:** Musk's two companies
  close in on the biggest corporate deal in history.
- **Also today:** WHO says measles deaths are at a historic low; Marc
  Márquez ends his MotoGP career 2nd at Valencia; a magnitude 5.0 quake
  shakes Los Angeles.

## How it works

`main.ts` copies the finished poster to the output directory, then verifies
the copy before it reports success: it checks the first eight bytes are the
PNG signature and that the file is exactly 124,252 bytes, the poster's size.
It also creates the output directory if it does not exist yet, so a local run
works without a pre-made `/output` folder. Nothing is fetched at runtime and
no timestamp or random value is written, so every run produces identical bytes.
The gate limits it checks against are 1 MiB and 1024×1024 pixels; this poster
is 122 KiB at 1024×1024, comfortably inside both.

## How the poster was made

`entry.png` was rendered at build time by `tools/render-poster.py`
(Pillow + Noto fonts, deterministic — no timestamps, no randomness).
Re-render it with:

```sh
python3 tools/render-poster.py
```

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# writes out/entry.png
```

## License

MIT — see `LICENSE`.
