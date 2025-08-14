def calculate_water_content(mass_of_water, mass_of_solids):
    """
    Calculates the water content of a soil sample.
    Water content (w) = (Mass of water / Mass of solids) * 100
    """
    if mass_of_solids == 0:
        return 0
    try:
        mass_of_water = float(mass_of_water)
        mass_of_solids = float(mass_of_solids)
        if mass_of_solids == 0:
            return float('inf') # Or handle as an error
        return (mass_of_water / mass_of_solids) * 100
    except (ValueError, TypeError):
        return None # Indicate error in input
