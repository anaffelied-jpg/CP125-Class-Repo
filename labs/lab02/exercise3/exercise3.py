
def get_rate_per_kg(destination):
    """
    Returns 5.0 for Domestic, 15.0 for International.
    """
    # TODO: Implement this function
    pass
    if destination == "Domestic":
        return 5.0
    else :
        return 15.0


def get_express_charge(is_express):
    """
    Returns 10.0 if is_express is True, otherwise 0.0.
    """
    # TODO: Implement this function
    pass
    if is_express == "Express Delivery":
        return 10.0
    else :
        return 0.00


def calculate_shipping_quote(weight, destination, is_express):
    """
    Calculates final quote: (weight * destination)- is_express "Express Delivery"
    """
    # TODO: Implement this function
    pass
    final_quote = (weight * destination)- is_express
    return final_quote
print(f"final_quote is :{calculate_shipping_quote}")


