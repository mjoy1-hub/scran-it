# 1. Keep the API image in GitHub's container registry

**Date:** 2 January 2027

## Context

Azure Container Apps needs somewhere to pull the API image from. The whole project has £15 a month, and the code is already public.

## Decision

Publish to GitHub's registry (`ghcr.io`) as a public image, tagged with the full commit ID. There is no `latest` tag, so a release always names one exact build.

## Alternatives

- **Azure Container Registry, Basic:** private and close to where the API runs, and pulls use a managed identity. It costs about £4 a month, over a quarter of the budget. This is what a company would normally choose.
- **Docker Hub:** also free for public images, but needs another account and a stored token. GitHub Actions can already sign in to GitHub's registry.

## Consequences

- No cost and no stored password.
- Anyone can download the image, so nothing private may go in it. `.dockerignore` blocks every file that is not explicitly allowed.
- GitHub does not let a public package become private again. Going private means publishing under a new name.
- If GitHub's registry is down, Azure may not be able to start a sleeping API.
- Revisit this before the image contains anything we would not publish, such as food data with licence limits.
