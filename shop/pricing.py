from shop import settings

def with_tax(price):
    return price * (1 + settings.TAX_RATE)
