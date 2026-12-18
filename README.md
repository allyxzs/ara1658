# ARA 1658 — Nutrition Science Notebook

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1658 logo">

> Read a label like a scientist, not a slogan.

## What it does

Nutrition Science Notebook is a local-first Python agent for macronutrients and label reading. It serves a dark premium dashboard (nutrient plate chart, accent #4ade80) with a complete EN/PT/ES interface (English by default, preference saved), a JSON API and a CLI. Zero dependencies, standard library only, no external network, no telemetry.

## Demo

```bash
./bin/ara1658 demo
./bin/ara1658 analyze exemplo/rotulo.json
```

Input (`exemplo/rotulo.json`):

```json
{
  "protein_g": 12,
  "carbs_g": 45,
  "fat_g": 9,
  "fiber_g": 6,
  "sodium_mg": 480,
  "serving_g": 100
}
```

Output:

```json
{
  "serving_g": 100.0,
  "kcal": 309.0,
  "kcal_per_100g": 309.0,
  "protein_kcal_percent": 15.5,
  "carbs_kcal_percent": 58.3,
  "fat_kcal_percent": 26.2,
  "fiber_g_per_100g": 6.0,
  "sodium_mg_per_100g": 480.0,
  "fiber_density_g_per_100kcal": 1.94,
  "sodium_mg_per_100kcal": 155.3,
  "reading": "high fiber"
}
```

![Screenshot](assets/print.png)

## Chart

![grafico](assets/grafico.svg)

## Run it

```bash
./bin/ara1658 serve        # http://127.0.0.1:16580
./bin/ara1658 --version
./bin/ara1658 grafico assets/grafico.svg
make check
```

## API

- `GET /api/health` → `{"ok":true,"agente":"ara1658","porta":16580}`
- `GET /api/demo` → deterministic offline demo result
- `POST /api/analyze` → JSON body like `exemplo/rotulo.json`, returns the analysis

## Tests

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacy

Everything runs on your machine at 127.0.0.1:16580. No data leaves the device; the demo uses fixed fictional data and works fully offline.

## Honest limits

Label arithmetic for education; energy factors are approximations and needs vary. It does not replace a dietitian or medical advice.

## License

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
