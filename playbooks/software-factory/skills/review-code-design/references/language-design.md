# Language design considerations

Read the section for each language being reviewed. These are prompts to inspect actual callers, not language-wide style rules.

## TypeScript

Check whether types express real relationships and states, and public signatures hide unstable representation. Follow callers whose repeated assertions, guards, conversions or duplicated domain decisions expose a boundary cost. A guard's claim about a runtime value is a correctness question; its design cost is callers repeatedly compensating for a weak API contract.

Require demonstrated comprehension or caller cost for generic, overload or conditional-type complexity. Preserve useful inference and equally sound `type`/`interface`, function/class and modeling choices. `any`, assertions, local mutation and complex types are not findings by presence; inspect their containing invariant or adapter. Do not demand redundant validation, copies, annotations or a schema library where guarantees suffice.

## Rust

Assess module/API ownership through callers: leaked representation, unrelated responsibilities coupled to one edit, overbroad mutable access, duplicated policy and abstractions hiding their invariant. Compare borrowing, consuming, sharing, returning and retaining data with actual storage and escape needs. Show present costs from lifetime coupling, restrictive bounds, forced caller copies or resource retention.

A clone can intentionally detach a snapshot, release a lock or transfer work. Do not turn straightforward ownership into intricate borrowing or require builders, newtypes, traits, generics, derives or layers merely because they exist. Separate design burden from a reachable ownership or resource-lifetime correctness defect.

## Python

Follow call sites and initialization through duck-typed protocols, dictionaries versus named records and module-level mutable state. Does the shape express a real invariant, or force callers to remember keys, units and optional states? Neither dictionaries nor typed records are automatically preferable.

Inspect decorators, metaclasses, registries and dynamic lookup for hidden dispatch or ownership, and circular imports for ordering constraints. Do not demand explicit dispatch or a protocol if existing usage is clearer. Distinguish a documented shared state owner from writers scattered across modules. Ground corrections in consumers, not a demand for static typing.
