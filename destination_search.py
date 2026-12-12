
# BRUTE FORCE SEARCH
def brute_force_search(locations, pattern):

    pattern = pattern.lower().strip()

    results = []

    if not pattern:
        return list(locations)

    for location in locations:

        text = location.lower()

        for i in range(len(text) - len(pattern) + 1):

            if text[i:i + len(pattern)] == pattern:

                results.append(location)
                break

    return results


# RABIN-KARP SEARCH
def rabin_karp_search(locations, pattern):

    pattern = pattern.lower().strip()

    results = []

    if not pattern:
        return list(locations)

    base = 256
    prime = 101

    m = len(pattern)

    pattern_hash = 0

    h = pow(base, m - 1, prime)

    # Calculate pattern hash
    for char in pattern:

        pattern_hash = (
            base * pattern_hash + ord(char)
        ) % prime

    # Search through locations
    for location in locations:

        text = location.lower()

        if len(text) < m:
            continue

        window_hash = 0

        for char in text[:m]:

            window_hash = (
                base * window_hash + ord(char)
            ) % prime

        for i in range(len(text) - m + 1):

            if pattern_hash == window_hash:

                if text[i:i + m] == pattern:
                    results.append(location)
                    break

            if i < len(text) - m:

                window_hash = (
                    base * (window_hash - ord(text[i]) * h)
                    + ord(text[i + m])
                ) % prime

    return results
