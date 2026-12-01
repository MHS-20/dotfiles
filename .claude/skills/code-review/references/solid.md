# SOLID check

SOLID is five design principles for keeping code maintainable as it grows. Apply them outside heavily object-oriented code too: the ideas (separating concerns, depending on stable abstractions) also apply to modules and functions.

1. **Single Responsibility Principle (SRP).** A class, module or function should have one reason to change. *Check:* can you describe what the unit does without "and"? If a change to validation and a change to storage would both force an edit to the same unit, it has more than one responsibility.
2. **Open/Closed Principle (OCP).** It should be possible to add behavior without rewriting existing, tested code. *Check:* does adding a new case (a payment type, an export format) mean editing a long if/else or switch chain, or can it be added alongside the existing code?
3. **Liskov Substitution Principle (LSP).** A subtype must work anywhere its base type is expected. *Check:* does any subclass or implementation override a method to throw, do nothing, narrow the accepted inputs, or widen the outputs beyond what the base type promises?
4. **Interface Segregation Principle (ISP).** Clients shouldn't depend on methods they don't use. *Check:* does an interface force implementers to stub out methods? Prefer several small, focused interfaces.
5. **Dependency Inversion Principle (DIP).** High-level logic depends on abstractions, not on concrete details. *Check:* does core business logic import a concrete database, HTTP or file-system client directly, making it hard to test or swap?

For every violation, report:
- the principle
- the exact location (file and function)
- the concrete cost, e.g. "every new export format requires editing this 400-line function", not just "violates SRP"
- a suggested fix

Don't flag a principle when applying it would add indirection with no current benefit, such as an interface with one implementation and no planned second one. Simplicity wins over speculative flexibility.
