# Schema and migration review

Check what applies to the change. For each failure, name the concrete consequence.

## Model
- [ ] The main queries, volumes and growth are known, or the assumptions are stated.
- [ ] Cardinality and optionality match the domain; N:N links that carry data are entities.
- [ ] Nothing grows without bound in a row or document; no id lists in a column.
- [ ] Copies are deliberate, and something keeps each in step. Historical facts are stored as such.

## Integrity
- [ ] Natural keys are `UNIQUE`, with the right scope (tenant, parent, live rows only).
- [ ] Required columns are `NOT NULL`; ranges and statuses have a `CHECK` or validator.
- [ ] Every relationship has a foreign key with a deliberate `ON DELETE`, or a stated reason for none.
- [ ] Each rule left to the application is listed, with its protection against concurrent writes.
- [ ] Types are precise: instants, money, ids.

## Indexes
- [ ] Each frequent query has an index, confirmed with the plan on realistic volumes.
- [ ] Foreign keys are indexed (PostgreSQL).
- [ ] Each index names the query it serves; none is redundant.

## Migration
- [ ] Old and new code both work at every step.
- [ ] Existing rows satisfy the new constraints, or a cleanup step exists.
- [ ] Locks and table rewrites were checked for the engine version and table size; `lock_timeout` is set.
- [ ] Backfills run in batches and can be restarted.
- [ ] There is a rollback path; steps that lose data are marked and confirmed by the user.
- [ ] No applied migration was edited.

## Data and code
- [ ] Personal data is identified, with its retention and erasure.
- [ ] ORM mappings match the schema, and no N+1 query was added.
- [ ] The schema docs are updated (**doc-corpus**).
