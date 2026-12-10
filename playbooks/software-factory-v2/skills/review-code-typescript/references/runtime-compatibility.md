# TypeScript runtime compatibility

Relate module resolution, emit or transpilation, imports/exports, declarations and package entry points to supported runtimes and consumers.

Compiler library declarations do not supply runtime APIs. Path aliases do not by themselves rewrite emitted imports; verify the actual bundler/loader before alleging a mismatch. Don't turn review into an unsolicited compiler-flag or module-system migration.
