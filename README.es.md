# ARA 1658 — Cuaderno de Ciencia de la Nutrición

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1658 logo">

> Lee una etiqueta como científico, no como eslogan.

## Qué hace

Cuaderno de Ciencia de la Nutrición es un agente Python local y privado (nutrient plate chart, acento #4ade80), con interfaz completa EN/PT/ES (inglés por defecto, preferencia guardada), API JSON y CLI. Cero dependencias, solo biblioteca estándar, sin red externa, sin telemetría.

## Demostración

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

![Captura](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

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

## Pruebas

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacidad

Todo funciona en tu máquina en 127.0.0.1:16580. Ningún dato sale del dispositivo; la demostración usa datos ficticios fijos y funciona totalmente sin conexión.

## Límites honestos

Aritmética de etiqueta para educación; los factores de energía son aproximaciones y las necesidades varían. No sustituye a un dietista ni el consejo médico.

## Licencia

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
