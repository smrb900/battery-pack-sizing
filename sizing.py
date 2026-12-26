'''Compute illustrative pack series/parallel sizing and usable specific energy.'''
import argparse
from math import ceil, isfinite

def size_pack(voltage,energy_kwh,cell_v,cell_ah,cell_kg,usable_fraction,overhead):
    if not all(isfinite(x) and x>0 for x in [voltage,energy_kwh,cell_v,cell_ah,cell_kg]):
        raise ValueError('Positive finite voltages, capacity, energy and mass required')
    if not 0<usable_fraction<=1 or not isfinite(overhead) or overhead<0:
        raise ValueError('Usable fraction must be (0,1]; overhead must be nonnegative')
    series=ceil(voltage/cell_v)
    parallel=ceil(energy_kwh*1000/(series*cell_v*cell_ah*usable_fraction))
    energy_wh=series*parallel*cell_v*cell_ah*usable_fraction
    mass=series*parallel*cell_kg*(1+overhead)
    return {'series':series, 'parallel':parallel, 'cell_count':series*parallel,
            'nominal_voltage_v':series*cell_v, 'usable_energy_kwh':energy_wh/1000,
            'estimated_mass_kg':mass, 'usable_specific_energy_wh_kg':energy_wh/mass}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--voltage',type=float,default=48)
    p.add_argument('--energy',type=float,default=5)
    p.add_argument('--cell-voltage',type=float,default=3.2)
    p.add_argument('--cell-ah',type=float,default=50)
    p.add_argument('--cell-kg',type=float,default=1.2)
    p.add_argument('--usable',type=float,default=.8)
    p.add_argument('--mass-overhead',type=float,default=.2)
    args=p.parse_args()
    result=size_pack(args.voltage,args.energy,args.cell_voltage,args.cell_ah,args.cell_kg,args.usable,args.mass_overhead)
    for key,value in result.items():
        print(f'{key}: {value:.3f}' if isinstance(value,float) else f'{key}: {value}')

if __name__=='__main__':
    main()
