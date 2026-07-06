# Djux App: Ai Prompts

Prompt templates, variables, and version metadata.

## Install

Add `ai_prompts` to `INSTALLED_APPS`, include `ai_prompts.urls`,
and run migrations.

```python
INSTALLED_APPS += ["ai_prompts"]
urlpatterns += [path("api/ai-prompts/", include("ai_prompts.urls"))]
```

## API

- `GET /api/ai-prompts/prompts/` - list records
- `POST /api/ai-prompts/prompts/` - create a record
- `GET /api/ai-prompts/prompts/<slug>/` - retrieve a record
- `PUT/PATCH /api/ai-prompts/prompts/<slug>/` - update a record
- `DELETE /api/ai-prompts/prompts/<slug>/` - delete a record

The primary model is `AiPrompt`. Records include `name`, `slug`,
`description`, `status`, and flexible JSON `metadata` fields.
