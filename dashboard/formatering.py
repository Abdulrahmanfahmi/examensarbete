def tal(x):
    """Skriver tal som 11 399 (med mellanslag och riktigt minustecken)."""
    return f"{int(x):,}".replace(",", " ").replace("-", "−")


def tal_med_tecken(x):
    """Skriver tal som +1 853 eller −2 300."""
    return f"{int(x):+,}".replace(",", " ").replace("-", "−")
