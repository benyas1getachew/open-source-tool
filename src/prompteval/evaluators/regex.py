import re


def regex(output, expected, **opts):
    """treat expected as a regex and search for it in the output."""
    flags = re.IGNORECASE if opts.get("ignore_case") else 0
    return re.search(expected or "", output, flags) is not None
