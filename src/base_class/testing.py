import os
print(os.getcwd())

from multifamilybuilding import MultiFamilyBuilding

king247 = MultiFamilyBuilding("King 247", "123 Main St", 2020)
sumach170 = MultiFamilyBuilding("170 Sumach", "456 Elm St", 2018)


king247.__yearly_rent_roll_safe__()


