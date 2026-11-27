def session_cost(input_tok: int, output_tok: int, cache_read_tok: int = 0) -> float:
    return (input_tok * 4.0 + output_tok * 20.0 + cache_read_tok * 0.20) / 1_000_000.0
