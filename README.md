# CidadesXDataCenter-challenge1
Projeto do programa de residência em AI do Instituto Eldorado. O projeto versa sobre o consumo e demanda de água de cidades, e qual a capacidade hídrica das cidades para atender a instalação de datacenters.  

## Como executar

Com o [uv](https://docs.astral.sh/uv/getting-started/installation/) instalado:

```bash
uv sync
uv run jupyter lab
```

Execute os notebooks em ordem numérica. Para rodar os testes: `uv run pytest`.

Vai colaborar com o projeto? Siga o [CONTRIBUTING.md](CONTRIBUTING.md).

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `data/raw/` | Dados originais, nunca editados |
| `data/interim/` | Dados limpos, separados por fonte (fora do Git) |
| `data/processed/` | Base final, uma linha por município |
| `notebooks/` | Etapas da análise, da coleta ao índice |
| `src/data/` | Funções reutilizadas pelos notebooks |
| `tests/` | Testes dos cálculos |
| `reports/` | Relatório final e figuras |
| `docs/` | Fontes, dicionário de dados e metodologia |

## Principais resultados

Em desenvolvimento.
