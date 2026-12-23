# About this build

This documentation was built on **2026-12-23 23:52 UTC** from commit 37036d2 on branch main, for **wary 0.0.4** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.4) is ahead of the latest release on PyPI (0.0.3): these docs describe unreleased code.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 37036d23c238100ff80a4d7e513e89d1dcfe463e |
| Branch              | main                                     |
| Tags at this commit | 0.0.4                                    |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/wary       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/wary                                                               |
| Run          | 51467299963                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | 2d7b967da2972590c4451e98e13091e20eb69bce (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                             |
|---------------|-----------------------------|
| theme         | auto (Sphinx theme shibuya) |
| accent        | #20691f                     |
| api_generator | autosummary                 |
| ignore        | tests/, scrap/, examples/   |
| agent_outputs | true                        |
| aggregates    | md                          |
| ai_artifacts  | true                        |

## Package on PyPI

Latest release: 0.0.3, older than the documented version (0.0.4).

## Reproduce

```bash
git clone https://github.com/thorwhalen/wary && cd wary
git checkout 37036d23c238100ff80a4d7e513e89d1dcfe463e
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
