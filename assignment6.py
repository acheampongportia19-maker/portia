
class PetroleumEngineering:
    def calculate(self):
            raise NotImplementedError("Subclasses must implement this method")
"""
A simple class to represent some concept in petroleum engineering.
Demonstrates Porosity, Permeability, Oil saturation, darcy's law and Gas volume factor
"""

# task 1 (Porosity)
class Porosity(PetroleumEngineering):
    def __init__(self, pore_volume, grain_volume, bulk_volume):
        self.pore_volume = pore_volume          #cubic feet
        self.grain_volume = grain_volume        # cubic feet
        self.bulk_volume = bulk_volume            #cubic feet

    def calculate(self):
        try:
            return (self.pore_volume / self.bulk_volume) * 100
        except ZeroDivisionError:
            return "Error: Bulk Volume cannot be zero."

    
    # task 2 
class permeability(PetroleumEngineering):
    def __init__(self, area, flowrate, pressure, viscosity, length):
        self.area = area                    #cm^2
        self.flowrate = flowrate            #cm^3/sec
        self.pressure = pressure            #atm
        self.viscosity = viscosity          #cp
        self.length = length                #cm

    def calculate(self):
         try:
            #permeability in darcy unit ~ (q*u*l)/(a*p)
            return (self.flowrate*self.viscosity*self.length)/(self.area*self.pressure)
         except ZeroDivisionError:
            return "Error: Area or Pressure difference cannot be zero."


# task 3
class gas_volume_factor(PetroleumEngineering):
    def __init__(self, temperature, correction_factor, pressure):
        self.temperature = temperature
        self.correction_factor = correction_factor
        self.pressure = pressure

    def calculate(self):
        #gas_volume_factore ~ (0.00504 * T * Z)/p
        return (0.00504 * self.temperature * self.correction)/self.pressure

#task 4
class oil_saturation(PetroleumEngineering):
    def _init_(self, oil_volume, pore_volume):
        self.Vo = oil_volume
        self.Vp = pore_volume


    def calculate(self):
        try:
            return (self.Vo / self.Vp) * 100
        except ZeroDivisionError:
            return "Error: Pore Volume cannot be zero."
        
#task 5
class HydrostaticPressure(PetroleumEngineering):
    """Hydrostatic Pressure: P = density * g * h"""
    def _init_(self, density, g, h):
        super()._init_("Hydrostatic Pressure")
        self.rho, self.g, self.h = density, g, h

    def calculate(self):
        return self.rho * self.g * self.h


#task 6
class GasVolume(PetroleumEngineering):
    """Real Gas Law: PV = ZnRT"""
    def _init_(self, P, Z, n, R, T):
        super()._init_("Gas Volume")
        self.P, self.Z, self.n, self.R, self.T = P, Z, n, R, T

    def calculate(self):
        try:
            return (self.Z * self.n * self.R * self.T) / self.P
        except ZeroDivisionError:
            return "Error: Pressure cannot be zero."
        
#task 7
class ReynoldsNumber(PetroleumEngineering):
    """Reynolds Number: Re = (ρ * v * d) / μ"""
    def _init_(self, rho, v, d, mu):
        super()._init_("Reynolds Number")
        self.rho, self.v, self.d, self.mu = rho, v, d, mu

    def calculate(self):
        try:
            return (self.rho * self.v * self.d) / self.mu
        except ZeroDivisionError:
            return "Error: Viscosity cannot be zero."


#Polymorphism Example
def print_formula_result(formula_object: PetroleumEngineering, formula_name: str):
    print(f"{formula_name} Result: {formula_object.calculate()}")

# main program
if __name__=="__main__":
    print('welcome to the PetroleumEngineering calculator !/n')
    # create objects for each formular with values
    formulas = [
        ('Porosity',  Porosity(pore_volume=5, grain_volume= 30, bulk_volume= 100)),
        ('permeablility', permeability(area= 200, flowrate= 56, pressure= 40, viscosity=10, length= 145)),
        ('gas_volume_factor', gas_volume_factor(temperature= 40, correction_factor= 27, pressure= 26 )),
        ('oil_saturation', oil_saturation(pore_volume= 146, bulk_volume= 234)),
        ('HydrostaticPressure',HydrostaticPressure(density= 154, g=5.6, h=2.4)),
        ('GasVolume', GasVolume(P= 234, Z= 2, n=0.6, T= 145)),
        ('Reynolds', ReynoldsNumber(rho= 34, v=356, d= 23, mu=34))
]

    #loop through each formular and print results
    for name, formular in formulas:
        print_formula_result(formular,name)