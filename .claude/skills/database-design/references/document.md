# Document schemas

MongoDB unless stated. Contents: 1. Method · 2. Embed or reference · 3. Relationship patterns · 4. Structure patterns · 5. Trees · 6. Indexes · 7. Validation · 8. Transactions · 9. Changing the shape

## 1. Method

There is no normalization algorithm here; the workload decides. The same entities give different schemas for different access patterns.

1. Conceptual model with real cardinalities (1:few, 1:many, 1:millions).
2. Volume table (documents per entity, average size) and operations table (frequency, starting entity).
3. Choose the structure for the most frequent operations, then check that each is one read or one write of one document.

If most operations need `$lookup` or transactions, the data is relational: reconsider the store (**design-decisions**).

## 2. Embed or reference

Data that is read together is stored together. Embed by default; reference for a reason.

| Cardinality | Default |
|---|---|
| 1:1 | embed |
| 1:few, read with the parent | embed an array |
| 1:many (hundreds or more) | reference from the child, with an index on the parent id |
| 1:millions | reference from the child only, or buckets |
| N:M | array of ids on the side with few links, with a multikey index for the other direction |

Reference when any of these holds:

- the children grow without bound (a document is limited to 16 MB, and reads slow down long before that);
- they are queried or updated on their own;
- they are shared by many parents and change often;
- they are large and rarely read.

Two-way references need two writes per change. Without a transaction or a repair job, the sides disagree.

## 3. Relationship patterns

| Symptom | Pattern | Cost |
|---|---|---|
| Every read does a `$lookup` for the same few fields | **Extended reference:** keep the id and copy those fields | copies to update; copy only fields that rarely change |
| A long list, of which only the newest are shown | **Subset:** all in a collection, the top N embedded through `$push` with `$each`, `$sort`, `$slice` | two writes per change; edits and deletes must fix the subset |
| A few parents are far larger than the rest | **Outlier:** embed up to a cap, then flagged overflow documents | every reader must handle the flag |
| The same aggregate on every read | **Computed:** store sum and count, updated with `$inc` | drifts if a write path forgets it |
| Millions of tiny documents read by range | **Bucket:** one document per period, capped by count. Try native time series collections first | single readings are harder to query |

For each copied field, decide whether it follows changes (a phone number) or must not (the name on an invoice).

## 4. Structure patterns

- **Polymorphic:** different kinds in one collection with a `type` field, when they are listed together and share their main fields.
- **Attribute:** many sparse, searchable properties as `props: [{ k, v, u }]` with one index on `{ "props.k": 1, "props.v": 1 }`. Query with `$elemMatch`; otherwise key and value can match in different elements.

## 5. Trees

| Layout | Good for | Cost |
|---|---|---|
| Parent reference | children, moving a subtree (one update) | ancestors and subtrees need `$graphLookup` |
| Child references | top-down reading | arrays to maintain |
| Array of ancestors | subtrees and breadcrumbs in one query | a move rewrites every descendant |
| Materialized path | subtrees, depth-first order | a move rewrites every descendant; the regex must be anchored with `^` |

`parent` plus `ancestors` is a common combination.

## 6. Indexes

- Compound order: equality, sort, range. The leftmost-prefix rule applies.
- Compare `docsExamined` with `nReturned` in `explain("executionStats")`. Near 1 is good; thousands means a wrong or missing index. `COLLSCAN` on a frequent query is a defect.
- A compound index can hold at most one array field per document.
- Unique indexes enforce natural keys.
- Partial filters accept only some operators. `{ deleted_at: { $exists: false } }` is refused, so for soft delete store `deleted: false` and filter on it.

## 7. Validation

A collection accepts any document unless it has a validator. Add `$jsonSchema` with required fields, `bsonType`, ranges and `enum`.

- For a collection with existing bad data, start with `validationAction: "warn"`, fix the data, then switch to `"error"`.
- Validators cannot check references. Nothing stops a `restaurant_id` that does not exist, so state where orphans are handled.
- Types need care: `4.5` is a double, and a number stored as a string does not match a numeric range.

## 8. Transactions

- A write to one document is atomic. Put what changes together in one document.
- Put the condition in the update filter (`{ _id, n: { $lt: 60 } }`) instead of reading first and writing after.
- Use a transaction for writes that really span documents. It needs a replica set. Use `session.withTransaction`, which retries on `TransientTransactionError`.
- Where a short disagreement is harmless, name the job or retry that repairs it.

## 9. Changing the shape

- Add `schema_version` to documents in the new shape. Deploy code that reads both shapes before any code writes the new one.
- Upgrade documents on write or with a background job. Queries on the changed field cover both shapes until it finishes.
- Remove the old branch once a count confirms that no old document is left.
