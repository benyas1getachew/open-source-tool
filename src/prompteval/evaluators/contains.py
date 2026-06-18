def contains(output, expected, **opts):
    # true if expected shows up anywhere in the output
    return (expected or "") in output
