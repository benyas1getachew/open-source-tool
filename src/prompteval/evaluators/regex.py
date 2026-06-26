import re

from .base import EvalResult


def regex(output, expected, **opts):
    """treat expected as a regex and search for it in the output."""
    flags = re.IGNORECASE if opts.get("ignore_case") else 0
    m = re.search(expected or "", output, flags)
    return EvalResult.of(m is not None, detail=(m.group(0) if m else ""))
