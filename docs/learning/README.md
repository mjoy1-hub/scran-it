# Concept map

Status moves from **Not started** to **Seen** to **Used** to **Can explain**. The last step needs a correct explanation from memory.

## Azure

| Concept | The question it answers | Closest in GCP | Week | Status |
|---|---|---|---|---|
| Subscription and resource group | Where do things live, and who pays? | Billing account and project | 1 | Not started |
| Entra ID and role assignments | Who can do what, and where? | Cloud IAM | 1 | Not started |
| Managed identity | How does the API reach other services with no password? | Attached service account | 1 | Not started |
| Container Apps | Where does the API run, and how does it sleep? | Cloud Run | 1 | Not started |
| Revisions and traffic | How do we release without risking users? | Cloud Run revisions | 5 | Not started |
| Cosmos DB, partition keys and RUs | How is data split, and what does a read cost? | Firestore, loosely | 2 | Not started |
| Microsoft Foundry deployments and quota | How do we call a model and limit spend? | Vertex AI | 3 | Not started |
| Application Insights | What happened to that slow request? | Cloud Trace and Cloud Logging | 6 | Not started |

## API and containers

| Concept | The question it answers | Week | Status |
|---|---|---|---|
| [Image and container](images-containers-and-layers.md) | What exactly are we shipping to Azure? | 1 | Used |
| [Layers and caching](images-containers-and-layers.md) | Why is this build slow, or this image huge? | 1 | Used |
| Docker Compose | How do I run the whole thing on my PC? | 3 | Not started |
| [FastAPI routes and Pydantic models](fastapi-routes-and-pydantic.md) | How does a request become checked, typed data? | 1 | Used |
| Dependencies | How does every endpoint check who is signed in? | 2 | Not started |
| Async | Why does waiting on a model not block everyone else? | 3 | Not started |

## Infrastructure and delivery

| Concept | The question it answers | Week | Status |
|---|---|---|---|
| Terraform state | How does Terraform know what already exists? | 1 | Not started |
| Plan, apply and drift | What will change, and what changed behind our back? | 1 | Not started |
| Terraform modules | How would we add a second environment? | 5 | Not started |
| OIDC from GitHub to Azure | How does CI sign in with no stored password? | 1 | Not started |
| Approval gates and rollback | Who says yes, and how do we undo it? | 5 | Not started |

## MLOps

| Concept | The question it answers | Week | Status |
|---|---|---|---|
| Tracking server, backend and artifact stores | Where do runs actually live? | 3 | Not started |
| LLM tracing | Which step made this answer wrong or slow? | 3 | Not started |
| Prompt registry | Which prompt produced this result? | 3 | Not started |
| Custom scorers | How do we measure "good" for a meal? | 3 | Not started |
| Held-out test set | How do we avoid fooling ourselves? | 4 | Not started |
| Release rules in CI | What stops a worse version going live? | 5 | Not started |
| Online and offline evaluation | Why can good test scores still disappoint users? | 6 | Not started |
| Feedback loop | How do corrections become better tests? | 6 | Not started |
