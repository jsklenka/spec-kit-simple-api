# Data Model: Hello + Health API

## Entities

- **HelloResponse**
  - Fields:
    - `message: string` (example: "Hello, world!")
  - Validation:
    - Non-empty string

- **HealthResponse**
  - Fields:
    - `status: string` (example: "ok")
  - Validation:
    - Enum: {"ok"}

## Relationships

- None (independent responses)

## State Transitions

- None (stateless responses)
