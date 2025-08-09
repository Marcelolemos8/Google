# This file will define the different types of soil and their properties.

class Soil:
    def __init__(self, name, bearing_capacity):
        self.name = name
        self.bearing_capacity = bearing_capacity

# Define some soil types
SOIL_TYPES = {
    "sand": Soil("Sand", 200),
    "clay": Soil("Clay", 100),
    "silt": Soil("Silt", 150),
    "gravel": Soil("Gravel", 300),
    "bedrock": Soil("Bedrock", 5000)
}
