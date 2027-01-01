# FastAPI routes and Pydantic models

**The problem.** Anything can call an API with anything. We need each address to lead to the right code, and the data going in and out to have a known shape.

**How it works.** A route such as `@app.get("/health")` ties a method and path to a Python function. A Pydantic model lists the fields and their types. FastAPI reads the function's type hints, so a model used as a parameter checks the incoming data, and a model used as the return type checks the outgoing data. Bad input gets a 422 error before our function runs. Bad output is our bug, so it becomes a 500.

**How we use it.** `GET /health` returns a `Health` model with `status` and `version`. The version is the commit that was deployed, so the app and the deploy workflow can prove which build is live. The same models produce the docs page at `/docs`.

**At a larger scale.** Routes split into several files with `APIRouter`, the app's TypeScript types are generated from the API's OpenAPI schema, and breaking changes get a versioned path.

**Official docs.** [Response models](https://fastapi.tiangolo.com/tutorial/response-model/) and [request bodies](https://fastapi.tiangolo.com/tutorial/body/)
