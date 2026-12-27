# Python concurrency ownership

Identify coroutines never awaited, tasks without a retained reference or an observer of their result, blocking work in a shared event loop, thread-to-loop calls bypassing the documented bridge, and swallowed `CancelledError` that defeats `TaskGroup`, timeouts or shutdown.

Establish framework bridging: sync versus async handlers, Django sync ORM calls and Flask's per-view loop. Check races on compound operations across threads: the GIL does not protect an application invariant, and free-threaded builds remove it. Check multiprocessing start-method and pickling requirements on supported platforms.

A returned task may transfer ownership, a sync handler is not automatically blocking, and a lock-free operation is not automatically racy. Find the actual scheduler and competing writer.
