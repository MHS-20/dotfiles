# Naming

Good names are the ones the code's audience (the people who work in the codebase) accepts and understands, not the author's taste. Readability is judged by readers, not writers. [CC2 ch. 4; PoSD ch. 14]

## Rules

- **Reveal intent.** A name should say why the thing exists and how it's used, so no comment is needed. `elapsedDays`, not `d`. [CC2 ch. 4] State in words what the variable represents; that phrase, trimmed, is usually the name. Name the problem, not the computing mechanism: `employeeData`, not `inputRec`; `printerReady`, not `bitFlag`. [CCo ch. 11]
- **Be precise.** Vague names (`data`, `info`, `result`, `count` with no noun, `tmp`, `manager`) carry little information. If two entities could plausibly share the name, it's too vague. [PoSD ch. 14 — Red flag: Vague Name]
- **Hard to name = design smell.** If you can't find a precise, intuitive name, the thing probably does several things or has no clear purpose; reconsider the design before settling for a weak name. [PoSD ch. 14 — Red flag: Hard to Pick Name]
- **No disinformation.** Don't encode the container type (`accountList` becomes a lie when it's a set); don't use names that differ only slightly; don't reuse a word for something different. [CC2 ch. 4]
- **Make distinctions meaningful.** `ProductInfo` vs `ProductData`, `a1`/`a2` mean nothing different. Noise words don't separate concepts. [CC2 ch. 4] If two variables could be swapped without breaking anything (`input`/`inputValue`, `recordNum`/`numRecords`), rename both. Names with different meanings need visible distance (`clientRecords`/`clientReports`, not `clientRecs`/`clientReps`); no names that sound alike, differ only by case, or by look-alike characters (`l`/`1`, `O`/`0`). Avoid numerals (`file1`, `total2`): use a collection or real distinctions. [CCo ch. 11]
- **One word per concept, consistently.** Pick `fetch` or `get` or `retrieve` and use it everywhere for the same idea; the same name always means the same thing. [CC2 ch. 4; PoSD ch. 14]
- **Specific kinds of variable** [CCo ch. 11]:
  - *Booleans* read as true/false and positive: `done`, `found`, `sourceFileAvailable`, not `status` or `sourceFile`; `found`, never `notFound` (`if (!notFound)`).
  - *Status variables* never contain "flag": `dataReady`, `reportType == ReportType.ANNUAL`, not `printFlag == 16`.
  - *Temporaries*: "temp" says you haven't named the role yet (`discriminant`, not `temp`).
  - *Loop indexes*: `i`/`j`/`k` only for short, unnested loops; nested or long loops get `teamIndex`/`eventIndex` (index cross-talk is a classic bug); a value used after the loop gets a real name (`recordCount`).
  - *Computed-value qualifiers* go last and consistently (`revenueTotal`, `revenueAverage`); prefer `customerCount` / `customerIndex` over the ambiguous `numCustomers` / `customerNum`.
  - *Constants* name the meaning, not the value: `MAX_DONUTS`, not `BAKERS_DOZEN`; never `FIVE`.
- **Length follows scope.** Variables: the longer the scope, the more descriptive (a loop `i` is fine; a field used 200 lines away is not). Functions and classes: the wider and more general the use, the shorter the name can be; narrow private helpers can afford longer, descriptive names. [CC2 ch. 4, 7]
- **Searchable, no unexplained values.** Name constants used in more than one place, and any number whose meaning isn't obvious (`MAX_RETRIES`, not `5`; `KILOGRAMS_PER_US_TON`, not `907.1847`, or a helper `usTonsToKilograms()`). An unnamed factor survives refactors it should not survive. [CC2 ch. 4; GCBC ch. 5]
- **No encodings.** No Hungarian notation, member prefixes (`m_`), or `I`-prefixes unless the project's convention requires them. [CC2 ch. 4] *Disagreement:* *Code Complete* recommends conventions that mark globals (`g_`), members (`m_`), constants and types where the language doesn't distinguish them. **Apply:** follow the language's and project's convention; in languages and IDEs that already distinguish scope (`this.`, `self.`, highlighting), don't add prefixes; in C or large C++ code bases a scope marker on globals is still useful. Any consistent convention beats none, and its value grows with team size and code lifetime. [CCo ch. 11]
- **Don't abbreviate** in modern languages. If you must: never drop just one letter, abbreviate the same word the same way everywhere, keep names pronounceable (the telephone test), no phonetic spellings (`hilite`, `b4`) or misspellings, and one natural language (and one English spelling) per code base. Don't shadow standard library or language names. [CCo ch. 11]
- **Parts of speech.** Classes and variables are nouns; functions are verbs; booleans read as predicates (`isEmpty`, `hasAccess`). [CC2 ch. 4]
- **Domain names.** Use solution-domain terms (queue, visitor, cache) for technical code; problem-domain terms (invoice, payout) for code modelling the domain, matching the project glossary. [CC2 ch. 4; PP Tip 80]
- **Context, not gratuitous prefixes.** Put related names in a class/namespace for context; don't prefix every class with the app name. [CC2 ch. 4]
- **Don't be cute.** No jokes, slang or puns. [CC2 ch. 4]
- **Rename when understanding changes.** A name that no longer fits is a bug waiting to happen; fix it (with the IDE/LSP so all references update). [PP Tip 74]
- **Units in names when the type doesn't carry them:** `timeoutMs`, `sizeBytes`, `getKineticEnergyJ()`. Better still, a type that carries the unit (`Duration`). [GCBC ch. 5, 7]
- **Names state side effects and assumptions:** `redrawAndGetPixel()`, `getOnlyImageSection()`, `sortInPlace()`. A name that hides them is a misleading contract. [GCBC ch. 6, 9]
- **Follow the casing convention exactly.** A class named `connectionManager` read as an instance field; `connectionManager.terminateAll()` was a static call that closed every chat on the server. [GCBC ch. 5]
- **Routine names cover everything the routine does,** side effects included. If the honest name is silly (`computeTotalsAndOpenOutputFile`), restructure so effects happen directly. Avoid wishy-washy verbs (`handle`, `process`, `perform`, `dealWith`) except "handle" for event handlers; a vague verb often means a vague purpose. Never distinguish routines by number (`outputUser2`). [CCo ch. 7]
- **Use opposites symmetrically** (`open`/`close`, `add`/`remove`, `begin`/`end`, `lock`/`unlock`, `min`/`max`); and fix one convention for common operations (getting an id was `employee.id.get()`, `dependent.getId()`, `supervisor()`, `candidate.id()` in one codebase, and nobody could remember which). [CCo ch. 7]
- **Modifier names show mutability:** a mutating method is an imperative command returning nothing (`moveLeft()`); a method on an immutable object returning a modified copy gets a declarative name ("I want this, but…": `toTheLeft()`, `withHeader()`, `incremented()`). `moveLeft()` that returns a value leaves readers guessing. [ODSG ch. 4, 6]
- **`get…` vs `find…`:** `getById()` throws when absent (the caller expects it to exist); `find…` may return empty. [ODSG ch. 6]
- **Name by role, not by type or mechanism.** `customers`, not `customerCollection`; `hasMatch`, not `bool`; a real concept, not `UserServiceImpl` or a pattern name (`FileTreeComposite` → `FileSystem`, `PermutationSorterStrategy` → `BubbleSort`). [CCC ch. 7, 12]
- **No `Helper`/`Utils` grab-bags.** `UserHelpers` with `getFullName` and `getCategory` hides two responsibilities; name and place each behaviour on the concept it belongs to. [CCC ch. 7]
- **No versioned names** (`findMatch_new`, `sortOld`, `sort20210117`, `workingSort`): keep one version; history lives in version control. [CCC ch. 6]
- **Name events after what happened, not what the handler does**: `onItemSelected`, not `handlePageChange`, so the emitter doesn't know its listeners. [CCC ch. 16]
- **Professional, culture-neutral names**: `deleteAllCustomers()`, not `erradicateAndMurderAllCustomers()`. [CCC ch. 6]
