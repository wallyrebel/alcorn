"""Per-run request limit shared by all publisher editorial stages."""


class ModelBudgetExceededError(RuntimeError):
    """Defer remaining work without treating it as an editorial rejection."""


def model_call_count(writer) -> int:
    count = getattr(writer, "calls_used", 0)
    return count if isinstance(count, int) else 0
