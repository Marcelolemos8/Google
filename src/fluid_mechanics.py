def calculate_reynolds_number(velocity, characteristic_length, density=None, dynamic_viscosity=None, kinematic_viscosity=None):
    """
    Calculates the Reynolds number (Re) for fluid flow.

    The Reynolds number is a dimensionless quantity used to predict fluid flow patterns.

    It can be calculated using either:
    1. Dynamic viscosity: Re = (density * velocity * characteristic_length) / dynamic_viscosity
    2. Kinematic viscosity: Re = (velocity * characteristic_length) / kinematic_viscosity

    Args:
        velocity (float): The flow speed of the fluid (m/s).
        characteristic_length (float): The characteristic linear dimension (m) (e.g., pipe diameter).
        density (float, optional): The density of the fluid (kg/m^3). Required if dynamic_viscosity is used.
        dynamic_viscosity (float, optional): The dynamic viscosity of the fluid (Pa·s or kg/(m·s)).
        kinematic_viscosity (float, optional): The kinematic viscosity of the fluid (m^2/s).

    Returns:
        float: The Reynolds number.

    Raises:
        ValueError: If insufficient parameters are provided to perform the calculation.
    """

    if kinematic_viscosity is not None:
        if kinematic_viscosity == 0:
             raise ValueError("Kinematic viscosity cannot be zero.")
        return (velocity * characteristic_length) / kinematic_viscosity

    elif dynamic_viscosity is not None and density is not None:
        if dynamic_viscosity == 0:
            raise ValueError("Dynamic viscosity cannot be zero.")
        return (density * velocity * characteristic_length) / dynamic_viscosity

    else:
        raise ValueError("Must provide either (kinematic_viscosity) or (density and dynamic_viscosity) to calculate Reynolds number.")
