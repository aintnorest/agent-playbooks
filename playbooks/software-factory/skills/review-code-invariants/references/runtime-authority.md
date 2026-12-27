# Runtime authority

Read the section for each language on a traced path before judging enforcement.

## TypeScript

Types vanish at runtime. A host-issued-handle type accepts same-shaped objects arriving through JSON, structured clone, worker/sandbox bridges or RPC stubs. Check runtime validation or a host-side lookup at entry. Object spreads can carry caller-controlled fields; `Object.create` can expose host bindings through the prototype chain. A branded type is structural enforcement only if its sole constructor checks the rule.

## Rust

Newtypes, private fields and validating constructors can enforce a rule structurally within a crate. Public fields, unchecked `From` conversions and unchecked `Deserialize` implementations reopen entry. Serde identifiers remain caller-controlled until verified. At FFI, IPC and command boundaries, trace who supplies each identifier and whether the handler re-derives scope from host state.

## Python

Type hints, `TypedDict`, plain dataclasses and runtime-erased `NewType` do not validate input. Validation libraries protect only construction paths that actually invoke them. Check identity-binding decorators, middleware and dependency-injection hooks for handlers registered without them. Module-level or request-global state can leak one caller's identity into another request.
