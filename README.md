# Courses & Certifications

Verified digital badges, certificates and diplomas earned by **Felipe Masiero** in Artificial Intelligence, Computer Science and software development.

Every credential in this repository links to the **issuer's official verification page**, keeps the **original file**, and records a **SHA-256 hash** so its authenticity and integrity can be checked by anyone.

## Credentials

<!-- CREDENTIALS:START -->
| | Credential | Issuer | Type | Issued | Valid until | Verification |
|:-:|---|---|---|---|---|---|
| ![AI Foundations](credentials/openai-academy-ai-foundations/thumb.png) | [**AI Foundations**](credentials/openai-academy-ai-foundations) | OpenAI Academy | Badge | 2026-12-19 | 2027-06-19 | [Verify](https://oaiacademy.credential.net/91f13d42-d783-452e-adb2-45c18d8915b6) |
| ![Applied AI Foundations](credentials/openai-academy-applied-ai-foundations/thumb.png) | [**Applied AI Foundations**](credentials/openai-academy-applied-ai-foundations) | OpenAI Academy | Badge | 2026-12-19 | 2027-06-19 | [Verify](https://oaiacademy.credential.net/d4196f01-9199-45ab-b09c-bfc6cc57095f) |

**2 credentials**
<!-- CREDENTIALS:END -->

## Skills

<!-- SKILLS:START -->
`AI and LLM fundamentals` · `AI workflow design` · `Capability selection` · `Context setting` · `Multi-step task decomposition` · `Output evaluation` · `Prompt writing` · `Responsible AI use` · `Reusable AI workflow planning` · `Workflow review checkpoints`
<!-- SKILLS:END -->

## How to verify a credential

1. Open the **Verify** link. It points to the credential on the issuer's own platform.
2. Check that the recipient name, title, issue date and credential ID match this repository.
3. Optionally confirm the file is unaltered: run `shasum -a 256 <file>` and compare it with the value in the credential's page or in [`credentials/INDEX.json`](credentials/INDEX.json).

## Repository structure

| Path | Purpose |
|---|---|
| [`credentials/`](credentials) | One folder per credential: original files, `credential.json` metadata and a generated detail page |
| [`credentials/INDEX.json`](credentials/INDEX.json) | Machine-readable index of all credentials with file hashes (generated) |
| [`scripts/`](scripts) | `build.py` regenerates tables, pages and hashes; `new_credential.py` scaffolds a new entry |
| [`docs/HOW_TO_ADD.md`](docs/HOW_TO_ADD.md) | Step-by-step guide to adding credentials and strengthening their credibility |
| [`.github/workflows/`](.github/workflows) | CI that fails if generated files are out of date |

## Adding a credential

```bash
python scripts/new_credential.py "Issuer" "Course name" --type badge
# copy the files into the new folder, fill in credential.json
python scripts/build.py
```

See [docs/HOW_TO_ADD.md](docs/HOW_TO_ADD.md) for details.

## Notice

Badge names, logos and images belong to their respective issuers and are shown here only as proof of completion.
