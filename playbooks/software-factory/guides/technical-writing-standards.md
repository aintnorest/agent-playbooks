# Technical-writing standards

## Scope

Active shared standards for clear, implementation-ready system and technical designs. This file owns how to describe mechanisms, interfaces, failures, and tradeoffs; the [product documentation process](product-documentation-process.md) owns which documents and sections a change needs and [how to bound non-goals](product-documentation-process.md#non-goals-and-boundaries).

Apply these standards at the boundary owned by the document. A system design references slice-local contracts rather than reproducing them, and a component does not need a database or network API merely to satisfy a writing rule. The [communication policy](communication-policy.md) also applies.

## Replace vague verbs with mechanisms

Do not use `handles`, `processes`, `manages`, `orchestrates`, `coordinates`, `facilitates`, `integrates with`, or `communicates with` as substitutes for a contract. Name the mechanism, protocol, validation, state change, and output instead; these are not forbidden words when their meaning is already concrete.

| Vague | Concrete |
| --- | --- |
| “The worker service handles incoming webhooks.” | “The worker service parses JavaScript Object Notation (JSON) from `POST /webhooks` and writes valid events to `queue_jobs`.” |

## Define boundaries through failure behavior

For each component, endpoint, command, or interface, define or reference the applicable failure contract:

1. Inputs it rejects and the returned failure.
2. Behavior when a dependency times out, rejects work, or exits unexpectedly.
3. State left behind after interruption or partial failure.
4. Retry, cleanup, or repair ownership.

Describe actual risks at that boundary. Do not invent persistence, retries, or dependencies to fill a section that does not apply.

## Attach concrete interfaces to components

Every named component or service points to its applicable concrete primitives:

- function or trait signature;
- command and flags;
- web route or remote-procedure endpoint;
- JSON or other payload schema;
- database table definition;
- primary storage engine and transaction guarantee.

Define each primitive in the document that owns it and reference it elsewhere. Use real symbols and types when they exist; mark new interfaces as proposed rather than presenting them as existing code. A component without a defined boundary is not implementation-ready.

## Label interface confidence in AI-written specifications

Label every concrete interface that the specification verifies or introduces:

| Tag | Meaning |
| --- | --- |
| `[EXISTS]` | Verified in the current codebase. |
| `[PROPOSED]` | New interface introduced by the design. |

Apply the label to the declaration, schema, command, function signature, or section that introduces the interface. Do not label general explanation or repeat the label on every sentence beneath a clearly labeled contract.

If an interface cannot be verified and the distinction matters, verify it or raise it as an open decision tagged `[NEEDS YOUR CALL]`. If the distinction does not matter, leave the interface unlabeled. Accepting consequential uncertainty alone does not resolve a prerequisite.

## Explain data flow instead of naming hierarchy

Trace one unit of data through the system:

```text
Input → validation or transformation → state change → output or side effect
```

Name the concrete representation at every boundary. State where ownership transfers, what becomes durable, and what can still be rolled back, where applicable.

## State tradeoffs rather than declaring a best choice

Use this form for a meaningful design choice:

> We choose Option A over Option B because we prioritize Advantage X at the accepted cost of Disadvantage Y.

Use `[NEEDS YOUR CALL]` for consequential choices still awaiting the developer's input or unfinished research. Identify recommendations as proposals, not settled facts; the tag does not approve the whole document. Do not hide a cost because one option is common or modern, and do not invent competing options for choices without a meaningful tradeoff.

For an open decision about observable behavior, give one concrete situation with alternative outcomes: “Given X, when Y: outcome A or outcome B?” Name the assumption behind each outcome so the developer can distinguish the choices.
