def calculate_reynolds_number(velocity, characteristic_length, fluid_density=None, dynamic_viscosity=None, kinematic_viscosity=None):
    """
    Calculates the Reynolds number.

    Args:
        velocity (float): The flow speed (m/s).
        characteristic_length (float): The characteristic linear dimension (m).
        fluid_density (float, optional): The density of the fluid (kg/m^3). Required if dynamic_viscosity is used.
        dynamic_viscosity (float, optional): The dynamic viscosity of the fluid (Pa·s or N·s/m^2).
        kinematic_viscosity (float, optional): The kinematic viscosity of the fluid (m^2/s).

    Returns:
        float: The Reynolds number (dimensionless).

    Raises:
        ValueError: If insufficient parameters are provided to perform the calculation.
    """
    if kinematic_viscosity is not None:
        if kinematic_viscosity == 0:
             raise ValueError("Kinematic viscosity cannot be zero.")
        return (velocity * characteristic_length) / kinematic_viscosity
    elif fluid_density is not None and dynamic_viscosity is not None:
        if dynamic_viscosity == 0:
            raise ValueError("Dynamic viscosity cannot be zero.")
        return (fluid_density * velocity * characteristic_length) / dynamic_viscosity
    else:
        raise ValueError("Must provide either kinematic_viscosity OR (fluid_density AND dynamic_viscosity).")
