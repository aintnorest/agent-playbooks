# Rust unsafe and foreign boundaries

Follow the invariant from construction and safe callers through aliasing, initialization, lifetimes, allocation/destruction, ABI, and relevant `Send`/`Sync` or pinning claims.

Safety comments must match the implementation, not substitute for its proof. Identify a violated invariant or concrete auditability burden; don't treat unsafe code itself as a defect or invent unsettled language guarantees.
