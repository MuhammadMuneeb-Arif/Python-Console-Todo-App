# ADR: In-Memory Only Storage for Phase I Todo Application

## Context
For the Phase I implementation of the Todo application, we needed to decide on the storage approach. The requirements specified that the application should operate entirely in memory with no external dependencies, no file storage, and no persistence across sessions.

## Decision
We chose to implement a pure in-memory storage solution using Python dictionaries and global variables, with no persistence mechanism. The storage is completely reset when the application exits.

## Status
Accepted

## Rationale
- Meets the requirement for no external dependencies
- Simplicity of implementation for Phase I
- Fast in-memory operations
- Clear alignment with the "in-memory only" requirement
- Enables focus on UI and business logic without database complexity

## Approach
- Global dictionary `_todos` to store todo objects by ID
- Global counter `_next_id` for auto-incrementing IDs
- All data lost when application exits
- No file I/O or external storage systems

## Consequences
### Positive
- Extremely simple implementation
- Fast performance
- No external dependencies
- Meets Phase I requirements exactly

### Negative
- Data not persisted across sessions
- Not suitable for production use
- Single-process only
- Data lost if application crashes

## Alternatives Considered
- File-based storage (JSON/CSV) - rejected as it violates "no persistence" requirement
- Database storage (SQLite) - rejected as it adds complexity and violates "no external dependencies"
- In-memory with export option - rejected as it adds complexity beyond Phase I scope

## Notes
This decision is appropriate for Phase I but will likely need reevaluation for Phase II if persistence is required.