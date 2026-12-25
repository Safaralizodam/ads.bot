def parse_price(text):
    if not text or not text.isdecimal() or len(text) > 9:
        return None
    return int(text)
