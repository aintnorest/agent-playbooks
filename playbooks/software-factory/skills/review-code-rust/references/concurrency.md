# Rust concurrency

Trace lock scope/order, blocking work, actual contention, task and resource lifetime, shutdown, cancellation and partial progress across repeated operations.

A short standard-mutex critical section that ends before awaiting can be appropriate. Cancellation-unsafety matters only when discarded progress violates this operation's contract. Don't condemn `Arc`, mutexes, dynamic dispatch, allocations or async code by their presence.
