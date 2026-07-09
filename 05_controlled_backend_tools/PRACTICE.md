# Controlled Backend Tools: Practice Exercises

## Exercise 1: Add a timeout

Wrap `scale_service` from `01_wrapped_backend_with_validation.py` in a function that aborts the mock backend call if it takes longer than 1 second.

## Exercise 2: Idempotency key

Modify `disable_user` in `02_readonly_vs_write_tools.py` to require an `idempotency_key`. Reject or return the same result if the same key is used twice.
