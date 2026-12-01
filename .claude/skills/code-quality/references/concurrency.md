# Concurrency and race conditions

**Shared state is incorrect state.** Any mutable data reachable from more than one thread, process, async task or request is a bug until proven otherwise. [PP Tip 57]

## Spot it

- List every piece of shared mutable state: module-level variables, statics, singletons, caches, files, DB rows, in-memory registries.
- **Read-modify-write without atomicity** (`count = count + 1`): two threads both read 42 and both write 43. Only a few of thousands of interleavings fail, so tests rarely catch it. [CC2 ch. 22]
- **Check-then-act**: deciding on state that can change before you act (`if not exists: create`, `if balance >= x: withdraw`).
- **Dependencies between synchronized methods**: each call is atomic but another thread acts between them (`if (!map.containsKey(k)) map.put(k, v)`). Fix by one combined operation (server-side locking: `putIfAbsent`), or lock both on the client side. [CC2 ch. 22]
- **Lazy initialization / double-init** of singletons and caches: two threads both see "not yet created"; prefer eager creation or a provider unless the cost is measured. [CCC ch. 5]
- **Lost updates** in the database from concurrent transactions without proper isolation or version checks.
- **Hidden side effects in reads**: a getter that also redraws, refreshes or caches is a race when another thread calls it. [GCBC ch. 6]
- **Static state in "pure" helpers**: fine single-threaded, corrupted under threads; use instance state or locals. [CC2 ch. 10]
- **Random, unreproducible failures are often concurrency bugs.** Don't dismiss one-off failures as flukes. [PP Tip 58; CC2 ch. 22]

## Fix it, in this order

1. **Don't share.** Pass data instead of sharing it; give each thread its own copy; keep threads as independent as possible; limit the scope of any shared data. Copies often cost less than lock contention (measure). [CC2 ch. 22; PP Tip 50]
2. **Make it immutable** (deeply: immutable collections, not just `final` fields). Immutable data can be shared freely. An immutable class has only final fields that reference immutable objects; its "mutators" return a new object (copy-on-write). Full copies make updates linear-time; persistent collections share structure. [GCBC ch. 7; SGS ch. 8]
3. **Use the platform's safe primitives:** atomics, concurrent collections, channels/queues, actors, transactions with the right isolation level, optimistic concurrency with version checks, unique constraints. [PP Tip 59; CC2 ch. 22 (know your library)]
4. **Hand-rolled locking last**, with the reasoning written down.

## Rules

- **Write down the concurrency policy before locking.** For users: is the class thread-safe? For maintainers: which calls may run in parallel (different objects? different groups of linked objects?) and which must be serialized. One global lock is always correct but serializes everything; per-object locks fit isolated objects; stateless and immutable classes need none. If every method could have its own lock because they touch disjoint fields, the class has poor cohesion: split it first. [SGS ch. 8]
- **Lock a private monitor object**, not `this` or whole `synchronized` methods: clients can lock your object too and interfere. [SGS ch. 8]

- **Keep concurrency code separate** from business logic (single responsibility): it has its own life cycle and harder failures. [CC2 ch. 22]
- **Keep synchronized sections small**: guard only the real critical section; never do I/O or call unknown code while holding a lock.
- **Lock ordering:** acquire multiple locks in a consistent global order to avoid deadlock (`a.connectTo(b)` racing `b.connectTo(a)` is the textbook case). Order by a unique ID from an atomic counter; an identity hash code is not unique. If the objects have no IDs, guard the acquisition sequence with one global lock (an explicit lock, since nested `synchronized` blocks release in reverse order). [SGS ch. 8]
- **Re-check a lock that lives in a mutable field.** `synchronized (this.group)` reads the field, then locks; another thread may replace `group` in between, and you end up holding a stale monitor. After acquiring, verify the field still points to it, else release and retry (the optimistic, CAS-like loop). [SGS ch. 8]
- **Unsynchronized reads aren't always just stale.** A Java `long`/`double` read can tear into two 32-bit halves; mark it `volatile` or read under the lock. A slightly old but consistent value is acceptable only for pure reads; writing based on stale shared state loses data. [SGS ch. 8]
- **Know the execution model** you're in: producer–consumer (bounded queues), readers–writers (starvation), dining philosophers (deadlock/livelock). [CC2 ch. 22]
- **Startup and shutdown are hard**: make sure a blocked consumer sees the shutdown signal, and a parent doesn't wait forever on a deadlocked child. [CC2 ch. 22]
- **Assume concurrency for money, inventory, counters, unique IDs and quotas**, even if today's caller is single-threaded.
- **Analyze the workflow** to find what can really run in parallel before adding threads; concurrency only helps when there is waiting to overlap. [PP Tip 56; CC2 ch. 22]
- **Testing threaded code:** get it working single-threaded first; make thread counts configurable; run with more threads than cores; inject random yields/sleeps to shake out orderings. [CC2 ch. 22]
- If you can't tell whether something is accessed concurrently in this codebase, say so instead of assuming it's safe (see **never-guess**).
