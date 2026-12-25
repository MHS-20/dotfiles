# Good / bad pairs

Short pairs for the rules that are easiest to get wrong. Python-ish pseudocode; the ideas apply to any language.

## Flag argument → two functions

```python
# bad: what does True mean at the call site?
render_report(data, True)

# good
render_summary(data)
render_full_report(data)
```

## Define the error out of existence

```python
# bad: every caller must guard against KeyError
def remove_session(sid):
    del sessions[sid]          # raises if already gone

# good: the contract is "afterwards, sid has no session"
def remove_session(sid):
    sessions.pop(sid, None)
```

## Aggregate handlers instead of one per call

```python
# bad: try/except around every parameter read in every handler
# good: handlers just call get_param(); it raises BadRequest(msg);
#       the dispatcher catches BadRequest once and returns a 400 with msg.
```

## Magic value → explicit absence

```python
# bad
def find_index(items, x) -> int:   # returns -1 if missing
# good
def find_index(items, x) -> int | None:
```

## Shallow pass-through → deeper module

```python
# bad: TextDocument.insert(pos, s) just calls self.buffer.insert(pos, s)
# good: callers use the buffer's abstraction directly, or TextDocument
#       adds real behavior (undo, change events) that justifies the layer.
```

## Primitive obsession → small type

```python
# bad
def charge(user_id: str, amount: float, currency: str):...
# good
def charge(user: UserId, amount: Money):...   # Money validates and carries its currency
```

## Check-then-act race

```python
# bad: two requests can both see "not taken"
if not db.username_exists(name):
    db.insert_user(name)

# good: let the database enforce it atomically
try:
    db.insert_user(name)        # UNIQUE(username)
except UniqueViolation:
    raise UsernameTaken(name)
```

## Comment that restates vs comment that informs

```python
# bad
retries += 1  # increment retries

# good
# The upstream API rate-limits per minute, so back off at least 60 s
# before the 3rd attempt; shorter waits only burn quota.
BACKOFF_AFTER_SECOND_FAILURE_S = 60
```

## Tell, don't ask

```python
# bad
path = ctxt.get_options().get_scratch_dir().get_absolute_path()
open(os.path.join(path, name), "w")

# good
ctxt.create_scratch_file(name)
```
