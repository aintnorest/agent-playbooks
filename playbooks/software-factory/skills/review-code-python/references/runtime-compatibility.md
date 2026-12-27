# Python runtime compatibility

Compare changed behaviour with published import paths, `__all__` and `__init__.py` re-exports, installed scripts/plugins and known consumers.

Judge version guards, optional-dependency imports and platform branches in supported installation modes. Include Windows paths, newline translation, environment-variable case folding and default text encoding before Python 3.15.

Read-only code navigation reflects static resolution; it cannot prove runtime validation or rule out `getattr`, `importlib`, registries or external use.
