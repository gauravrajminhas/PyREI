from dataclasses import dataclass
from typing_extensions import Dict, Optional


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
    year_built: int
    
    UnitMixList: list[UnitMix]
    ApartmentUnits: Dict[str, ApartmentUnit]
    
    
    
    ## I need to validate that the count in the unit MixList matches the count of units in the ApartmentUnits dictionary. If they don't match, I want to raise an error.    
        
    def __validateMultiFamilyBuildingUnitsCount__(self):
        total_units = sum(unit_mix.count for unit_mix in self.UnitMixList if unit_mix.count is not None)
        if total_units != len(self.ApartmentUnits):
            raise ValueError(f"Total units in UnitMixList ({total_units}) does not match the number of ApartmentUnits ({len(self.ApartmentUnits)}) for building {self.name}.")      
        
        
        
    ## I need to validate that the monthly rent in the unit MixList matches the average monthly rent of the units in the ApartmentUnits dictionary. If they don't match, I want to raise an error.
    def __validateMultiFamilyBuildingAverageMonthlyRent__(self):
        total_rent = sum(unit.average_monthly_rent for unit in self.ApartmentUnits.values() if unit.average_monthly_rent is not None)
        average_rent = total_rent / len(self.ApartmentUnits) if self.ApartmentUnits else 0
        for unit_mix in self.UnitMixList:
            if unit_mix.average_monthly_rent is not None and unit_mix.average_monthly_rent != average_rent:
                raise ValueError(f"Average monthly rent in UnitMixList ({unit_mix.average_monthly_rent}) does not match the calculated average monthly rent ({average_rent}) for building {self.name}.")    
            
    
    def __yearly_rent_roll_safe__(self):
        self.__validateMultiFamilyBuildingUnitsCount__()
        self.__validateMultiFamilyBuildingAverageMonthlyRent__()
        total_rent = sum(unit.average_monthly_rent for unit in self.ApartmentUnits.values() if unit.average_monthly_rent is not None)
        return total_rent * 12
    
    def __yearly_rent_roll__(self):
        total_rent = sum(unit.average_monthly_rent for unit in self.ApartmentUnits.values() if unit.average_monthly_rent is not None)
        return total_rent * 12  
     