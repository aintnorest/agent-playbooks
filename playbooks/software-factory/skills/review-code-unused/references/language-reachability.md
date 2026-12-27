# Language reachability considerations

Read each section represented in the review. These are leads, not proof of use or disuse.

## TypeScript

Check package `exports`, published declarations and supported consumers, re-export chains, dynamic imports, framework file discovery, templates, generated consumers and side-effect imports. Establish build/runtime entry points and configurations before proposing removal of a module or export.

Compiler/linter unused-symbol checks cannot establish whole-module or public-API reachability; `noUnusedLocals` specifically reports unused local variables. Trace emitted/bundled artifacts to the candidate's source owner rather than treating generated output as an independent maintenance target.

## Rust

Check workspace consumers, public crate APIs and downstream callers, `cfg` feature/target gates, macro expansion/registration, build scripts, tests and applicable foreign entry points. A private item without supported references differs from a public item with unavailable downstream callers.

`dead_code` and related diagnostics support investigation but do not analyze every external or conditional use. Verify relevant configurations and macro/build connections before proposing removal.

## Python

Inspect package exports (`__all__`, `__init__.py`), installed console/plugin entry points, script imports, framework route discovery and plugin/registry decorators. Follow `importlib`, `getattr` and string-keyed dispatch to configured names; direct import searches miss dynamic consumers.

Pytest resolves fixtures by name from `conftest.py` without direct imports; fixtures can be reached transitively or automatically. Distinguish test-only reachability from production API use, checking published import paths and unavailable downstream packages before retiring an alias.
