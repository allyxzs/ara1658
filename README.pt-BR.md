# ARA 1658 — Caderno de Ciência da Nutrição

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="ARA 1658 logo">

> Leia um rótulo como cientista, não como slogan.

## O que faz

Caderno de Ciência da Nutrição é um agente Python local e privado (nutrient plate chart, acento #4ade80), com interface completa EN/PT/ES (inglês padrão, preferência salva), API JSON e CLI. Zero dependências, só biblioteca padrão, sem rede externa, sem telemetria.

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

![Print](assets/print.png)

## Gráfico

![grafico](assets/grafico.svg)

## Como rodar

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

## Testes

```bash
make test    # core logic + trilingual (EN/PT/ES keys, selector, README links)
make check   # tests + deterministic chart diff + demo + example
```

## Privacidade

Tudo roda na sua máquina em 127.0.0.1:16580. Nenhum dado sai do dispositivo; a demo usa dados fictícios fixos e funciona totalmente offline.

## Limites honestos

Aritmética de rótulo para educação; fatores de energia são aproximações e necessidades variam. Não substitui nutricionista nem orientação médica.

## Licença

MIT © 2026 allyxzs — see [LICENSE](LICENSE).
