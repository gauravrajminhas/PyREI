from dataclasses import dataclass
from typing_extensions import Optional


class UnitMix:
    bedrooms: Optional[int]
    count: Optional[int]
    average_monthly_rent: Optional[float]
    average_square_footage: Optional[float]
    average_occupancy_rate: Optional[float]
    

class ApartmentUnit:
    pass

class MultiFamilyBuilding:
    name: str
    address: str
    num_units: int
    year_built: int
    
    UnitMixList: list[UnitMix]
    
    
    pass














