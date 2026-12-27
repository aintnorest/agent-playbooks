# TypeScript asynchronous ownership

Trace aliases, mutation visibility, listener/resource lifetime, promise completion and rejection ownership, discarded async callback results, stale writes and cleanup on relevant failure paths.

A returned promise may correctly transfer responsibility. `readonly` is not a deep runtime freeze. Concurrent promises do not imply cancellation or rollback. Establish the actual host/callback contract before claiming a failure or recommending new concurrency machinery.
