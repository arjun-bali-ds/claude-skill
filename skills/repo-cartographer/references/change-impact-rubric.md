# Change Impact Rubric

Use this rubric after generating the repository map.

## File Classification

- **required**: Must be edited to satisfy objective.
- **probable**: Might need updates depending on implementation path.
- **avoid unless asked**: Adjacent cleanup or refactors not necessary for objective.

## Risk Signals

- Security/auth paths
- Data model migrations
- Shared utility packages consumed by many services
- Build/release scripts
- External API boundary contracts

## Questions to Ask Before Editing

1. Which behavior is explicitly in-scope vs out-of-scope?
2. What is the required verification signal (tests, logs, UI behavior)?
3. Is backward compatibility required?
4. Any files/directories that must not be touched?
