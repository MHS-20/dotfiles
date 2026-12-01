# Relational schemas

PostgreSQL unless stated. Contents: 1. Keys · 2. Relationships · 3. Deletes · 4. Recurring designs · 5. Denormalizing · 6. Indexes · 7. Concurrent writes · 8. Migrations on a live database

## 1. Keys

Default: surrogate `bigint GENERATED ALWAYS AS IDENTITY` primary key, plus `UNIQUE` on the natural key.

| Id strategy | Use it when |
|---|---|
| Identity column | default for a single database |
| Sequence with an increment | an ORM inserts in batches |
| UUID, time-ordered (v7) if available | ids are created outside the database, or must not be guessable |
| Natural key | stable and short (`IT`, `EUR`), or the pair in a join table |

- **Random UUIDs (v4) scatter inserts over the primary key index.** In InnoDB the table itself is stored in that order, so it fragments too.
- **Ids have gaps** and are not a clock. Do not count with `max(id)`, choose the next id with `max(id) + 1`, or order by id instead of a timestamp.
- **A sequential id in a URL can be enumerated.** Check authorization on every request; a UUID does not replace the check.

## 2. Relationships

| Cardinality | Store as |
|---|---|
| 1:1, always present and read together | columns in the same table |
| 1:1, optional dependent | shared primary key, or `UNIQUE` foreign key, on the optional side |
| 1:N | foreign key on the N side; `NOT NULL` if mandatory |
| N:N | join table with primary key `(a_id, b_id)` |
| N:N with data (quantity, date, price) | the join table becomes an entity with its own columns |
| Tree | nullable `parent_id` to the same table; recursive CTE to walk it. The foreign key does not prevent cycles |

- **A 1:1 without `UNIQUE` is a 1:N.**
- **A join table needs a key on the pair.** A surrogate id alone lets the same link in twice, and every count doubles.
- **The pair's index serves lookups by its first column only.** Add `(b_id, a_id)` if the other direction is queried.
- **Uniqueness is often scoped:** `UNIQUE (restaurant_id, number)`, not `UNIQUE (number)`. In a multi-tenant table, the tenant id usually belongs in the constraint.

## 3. Deletes

| `ON DELETE` | Use it for |
|---|---|
| `RESTRICT` / `NO ACTION` (default) | both sides exist on their own: a customer with bookings |
| `CASCADE` | parts with no meaning alone: order lines of an order |
| `SET NULL` | optional links |

A cascade is invisible in the code that runs the `DELETE` and can remove thousands of rows. State the choice even when it is the default.

**Soft delete** (`deleted_at timestamptz`) has four consequences to handle:

1. Uniqueness applies to live rows only: `CREATE UNIQUE INDEX ... ON customers (email) WHERE deleted_at IS NULL`. Otherwise a deleted account blocks its email.
2. Every query must filter. Put the filter in one place: a view, the data access layer, or row-level security.
3. Foreign keys still accept a deleted parent. Block new references in code.
4. It does not erase personal data when the law requires erasure.

Alternatives: an archive table when deleted rows are rarely read; a status when "cancelled" is a business state, not a deletion.

## 4. Recurring designs

| Need | Use | Avoid |
|---|---|---|
| Fixed status set owned by code | `text` + `CHECK` | numeric codes; JPA `EnumType.ORDINAL`, whose meaning shifts when a constant is inserted |
| Status with label, order, or changes without a release | lookup table + foreign key | |
| Child of several parent types | one nullable foreign key per parent + `CHECK (num_nonnulls(...) = 1)`, a table per parent, or a common supertype | `target_type` + `target_id`: no foreign key is possible, so orphans appear |
| Properties that every row has | real columns | EAV |
| Properties that vary by row | `jsonb` with `CHECK` on the fields that matter | EAV: every value is text, with no types, `NOT NULL` or foreign keys |
| User-defined fields at runtime | `jsonb`, or EAV with typed value columns | |
| Class hierarchy | single table + discriminator + `CHECK` per kind (default); joined tables when subclasses have many own fields or are referenced themselves | a hierarchy that differs only in data: use a `role` column |
| When did it change? | `created_at` default, `updated_at` by trigger | `updated_at` set by some code paths only |
| What changed? | audit table | |

- **Instants** use `timestamptz`. A future event at local time (an appointment) also needs its time zone, because the offset rules can change.
- **Money** is never `float`.
- **`CHECK` passes on `NULL`.** Combine it with `NOT NULL` when the value is required.

## 5. Denormalizing

Measure first: joins on indexed keys are cheap. Test for a real copy: must both values always be equal? If they may differ, it is a separate fact (rule 8).

Ways to keep a copy correct, safest first: compute it with an index; a materialized view (stale until refreshed); a trigger; application code in the same transaction, where one forgotten path makes it drift.

## 6. Indexes

- **PostgreSQL does not index foreign key columns.** Without an index, the join scans the child table, and so does every delete of a parent. An index whose first column is the foreign key is enough. InnoDB creates one itself.
- **Leftmost prefix:** `(a, b, c)` serves `a`, `a,b` and `a,b,c`, not `b` alone.
- **Column order:** equality columns first, then sort, then range.
- **Remove redundant indexes:** `(a)` is usually covered by `(a, b)`.
- **Partial index** for a small, frequently queried part: `WHERE status = 'PENDING'`. A full index on a column with two values rarely helps.
- **Expressions disable a plain index:** `lower(email) = ...` needs an index on `lower(email)`; `YEAR(created_at) = 2024` becomes a range.
- **`LIKE '%x'`** cannot use a B-tree index.
- **Check with the plan,** on realistic volumes. On a tiny table a sequential scan is correct.

## 7. Concurrent writes

| Situation | Use |
|---|---|
| A counter or balance | atomic update: `SET n = n + 1`, with a `CHECK` for the limit |
| "At most one", "no overlap" | unique or exclusion constraint; handle the violation |
| An edit that spans user think-time | `version` column: `UPDATE ... WHERE id = ? AND version = ?`; 0 rows means conflict |
| A short, contended operation | `SELECT ... FOR UPDATE`, rows locked in a fixed order |
| A job queue in a table | `FOR UPDATE SKIP LOCKED` |

- Writes that belong together share one transaction, opened by the service and not by each DAO.
- Never hold a transaction open across a remote call or user input.
- Check the affected row count; zero rows is not success.

## 8. Migrations on a live database

- Migrations are ordered files in the repository, run by a tool. An applied migration is never edited; a fix is a new one.
- An ORM may validate the schema. It does not generate the production schema.

**Expand and contract**, for a rename or a type change. Each step is a separate deploy and works with the code before and after it:

1. Add the new column, nullable.
2. Deploy code that writes both columns and reads the old one.
3. Backfill in batches, then verify that no row differs.
4. Deploy code that reads the new column and still writes both, so that a rollback is safe.
5. Deploy code that ignores the old column. Relax its `NOT NULL` first, or the inserts fail.
6. Add `NOT NULL` to the new column and drop the old one in a later migration.

**Locks in PostgreSQL:**

| Statement | Risk | Safer form |
|---|---|---|
| `CREATE INDEX` | blocks writes during the build | `CREATE INDEX CONCURRENTLY`, outside a transaction. A failed build leaves an `INVALID` index to drop |
| `ADD FOREIGN KEY` / `ADD CHECK` | scans the table under a lock | add as `NOT VALID`, then `VALIDATE CONSTRAINT` in a separate transaction |
| `SET NOT NULL` | scans the table under an exclusive lock | validate a `CHECK (col IS NOT NULL)` first, then `SET NOT NULL`, then drop the check |
| `ADD UNIQUE` | builds its index under a lock | build a unique index concurrently, then `ADD CONSTRAINT ... USING INDEX` |
| `ADD COLUMN` with a constant default | fast | a volatile default such as `gen_random_uuid()` rewrites the table |
| `ALTER COLUMN TYPE` | usually rewrites the table | expand and contract |

Any `ALTER TABLE` can wait behind a long query, and every later query then waits behind it. Set a short `lock_timeout` and retry.

Clean the existing data before adding a constraint, and say what happens to the rows that violate it.
