# Contributing

Thanks for your interest in improving this repository.

## Project scope

This repository is a **public replication package** for three SSRN working papers on alpha research process, factor lifecycle management, and payoff-aware evaluation. It is deliberately narrow:

- It publishes code, synthetic data, tests, and generated outputs.
- It does **not** publish raw platform data or proprietary alpha expressions.
- It does **not** provide financial advice or a trading system.

## Development setup

1. Clone the repository.

```bash
git clone https://github.com/mumuopen/quant-research-replication-package.git
cd quant-research-replication-package
```

2. Use Python 3.10 or newer.

```bash
python --version
```

3. Run the synthetic demo.

```bash
python research_process_demo/run_demo.py
```

4. Run the tests.

```bash
python research_process_demo/test_demo.py
```

There are no third-party runtime dependencies. The demo and tests use the Python standard library only.

## Code style

- Keep the demo and tests runnable with the Python standard library.
- Prefer explicit, readable functions over clever one-liners.
- Keep generated outputs deterministic and reproducible.
- Do not add code that requires client data, platform credentials, or external services.

## Data policy

Do not add raw platform data, account information, API keys, or proprietary alpha expressions to this repository.

If a change requires request-only data, document that requirement in `replication_package/ACCESS_POLICY.md` and keep the public repository self-contained.

## Submitting changes

1. Open an issue describing the proposed change.
2. Fork or create a branch.
3. Make your change.
4. Run the demo and tests.
5. Submit a pull request with a short summary.

## Reporting problems

For bugs or reproducibility issues, open a GitHub issue with:
- your Python version,
- the command you ran,
- the output you observed,
- the output you expected.
