# Scran It

Turns a photo, voice note or barcode into calories and macros. One user for now, built so it can open to the public by changing settings.

## Rules that do not bend

1. **The model never supplies nutrition values.** It names foods and estimates grams. Code looks up the values and does the sums. A food with no good match is flagged, never guessed.
2. **A recipe is released as one unit:** model, prompt, output schema and food data version, pinned in `packages/recipe/release.yaml`.
3. **No recipe change ships without an accuracy run** logged in MLflow and compared with the live version.
4. **Logging a meal never depends on MLflow.** The approved recipe is packed into the API image.
5. **No secrets in the repo, in code or in logs.** This repo is public. Use managed identity in Azure and OIDC from GitHub Actions.
6. **Budget is £15 a month.** State the expected monthly cost before adding any Azure resource. Nothing runs always on without explicit approval.

## Stack

| Part | Choice |
|---|---|
| App | Expo (React Native, TypeScript). Daily use is the web build hosted on Azure Static Web Apps and added to the iPhone home screen, with no local server. Expo Go is only for live previews while developing |
| API | Python, FastAPI, Azure Container Apps, `min_replicas = 0` |
| Models | Microsoft Foundry: `gpt-6-luna` for vision and text, `gpt-transcribe` for voice |
| App data | Azure Cosmos DB free tier, plus Blob Storage for photos the user agrees to keep |
| Food data | CoFID from GOV.UK as a versioned SQLite file. Open Food Facts for barcodes, kept in a separate store |
| MLOps | Self-hosted MLflow 3 on Container Apps, with Azure SQL (free offer) and Blob |
| Live monitoring | Application Insights through OpenTelemetry |
| Infrastructure | Terraform |
| CI/CD | GitHub Actions |
| Sign-in | Microsoft Entra External ID with an allow list |

Development happens on Windows with no Mac. Give commands in PowerShell. Use only libraries included in Expo Go unless a change has been agreed.

## Layout

```
apps/mobile/        Expo app, including the web build
apps/api/           FastAPI service
packages/recipe/    prompts, output schema, release.yaml
packages/fooddata/  scripts that build the food file
evals/              test cases, scorers, MLflow runs
mlflow/             tracking server image
infra/modules/      reusable Terraform
infra/envs/prod/    live settings
docs/decisions/     one short note per significant choice
docs/learning/      concept notes
```

## How to work

- Plan first for anything touching more than one folder. Keep pull requests small and about one thing.
- Write tests with the code. Unit tests use saved model responses and never call a live model.
- Python: type hints, `ruff`, `mypy`, `pytest`. TypeScript: strict mode, `eslint`.
- Check current official docs before using an Azure, Terraform, MLflow or Expo feature. These change often, so do not rely on memory for options, limits, prices or model names.
- Record a significant choice in `docs/decisions/NNNN-title.md`: context, decision, alternatives, consequences. One page at most.

## Ask before doing

Stop and get a clear yes before:

- `terraform apply` or `terraform destroy`, or any command that creates, changes or deletes an Azure resource
- Adding anything that costs money
- Pushing to `main`, moving live traffic or changing a release rule
- Deleting data or test cases

Show the plan output and the cost in plain words when asking.

## Done means

Tests pass, the change was actually run, docs match the code, and anything not verified is stated plainly.
