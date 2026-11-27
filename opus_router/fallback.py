def pick_model(quota_remaining_pct: float, require_max: bool = False) -> str:
    if require_max and quota_remaining_pct > 5.0:
        return "claude-opus-5-5-max"
    if quota_remaining_pct <= 10.0:
        return "claude-sonnet-5-5"
    return "claude-opus-5-5"
