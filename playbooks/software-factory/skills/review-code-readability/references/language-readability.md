# Language readability considerations

Read the section for each language being reviewed. These are places where compact code tends to need a name or a comment; check the actual code, and leave short forms that read clearly in context.

## Any language

Embedded languages hide meaning in strings. Long SQL reads best laid out by clause, with result rows read into named records rather than positional columns. Regular expressions need a comment on what they match, or named groups or a verbose mode where the language has one. Shell commands built from strings need their intent stated. Bit masks, shifts and magic offsets need a named constant or a comment.

## TypeScript

Long optional-chaining and `??` chains with different fallbacks at each step, `reduce` building an object, nested ternaries, and destructuring with renames and defaults inside a signature hide what the result is. A non-null `!` or `as` assertion needs to say why the value can't be missing or another type. Conditional, mapped and template-literal types need a comment on what they compute. In tests, `test.each` tables need parameter names in the title so a failure names its case.

## Rust

Iterator chains beyond a few steps, especially with `filter_map`, `fold`, `flat_map` or `scan`, need intermediate names or a comment on the result. `?` hides error conversion through `From`; say where a conversion changes meaning. `expect` messages should say why the value can't fail, not repeat the call. Numeric `as` casts that truncate or change sign need a comment. `let`-`else`, `matches!` and nested `if let` are clear when short; a long chain of them needs its intent stated. A `mod.rs` or `lib.rs` that has grown beyond wiring is a file-organisation question.

## Python

Nested comprehensions, assignment expressions, slices with steps or negative indices, and `or` defaults that also replace falsy values need a name or a comment. Decorators that change a function's signature or behaviour, and `*args`/`**kwargs` forwarding, hide what callers pass; say what flows through.
