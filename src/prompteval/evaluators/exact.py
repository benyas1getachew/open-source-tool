def exact(output, expected, **opts):
    """exact string match after stripping surrounding whitespace."""
    a = output.strip()
    b = (expected or "").strip()
    if opts.get("ignore_case"):
        return a.lower() == b.lower()
    return a == b
