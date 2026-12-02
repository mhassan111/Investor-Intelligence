docker run --rm --env-file .env -p 8000:8000 invint



# arch mismatch issue

Fix: build an amd64 image

Option A (recommended): build on Azure. ACR builds for amd64 by default, and only your source code uploads. Your connection should handle it now that IPv6 is off:

bash
az acr build --registry invintelligence --image invint:v2 .

Option B: build locally for amd64 and push:

bash
docker buildx build --platform linux/amd64 --provenance=false \
  -t invintelligence.azurecr.io/invint:v2 --push .