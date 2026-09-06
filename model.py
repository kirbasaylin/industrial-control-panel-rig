"""Preliminary DC voltage-drop and PSU budget; not ampacity or SCCR sizing."""
import csv,math
from pathlib import Path

def voltage_drop(current,one_way_m,area_mm2,rho=.0175):
    values=(current,one_way_m,area_mm2,rho)
    if any(not math.isfinite(x) for x in values) or current<0 or one_way_m<0 or area_mm2<=0 or rho<=0:
        raise ValueError('Invalid conductor calculation inputs')
    return current*2*one_way_m*rho/area_mm2

def analyze(path,psu_A=10.,reserve=.20):
    if not math.isfinite(psu_A) or psu_A<=0 or not 0<=reserve<1: raise ValueError('Invalid PSU assumptions')
    with Path(path).open(newline='') as f: loads=list(csv.DictReader(f))
    seen=set(); results=[]
    for row in loads:
        if row['tag'] in seen: raise ValueError('Duplicate load tag')
        seen.add(row['tag']); v=float(row['voltage_V']); a=float(row['current_A'])
        if not math.isfinite(v) or v<=0: raise ValueError('Invalid voltage')
        drop=voltage_drop(a,float(row['one_way_m']),float(row['area_mm2']))
        results.append(dict(tag=row['tag'],current_A=a,drop_V=drop,drop_pct=100*drop/v,
                            within_3pct_design_target=drop<=.03*v))
    total=sum(x['current_A'] for x in results)
    return dict(assumptions={'copper_rho_ohm_mm2_per_m':.0175,'temperature_C':20,
        'psu_A':psu_A,'reserved_fraction':reserve,'voltage_drop_target_pct':3},loads=results,
        total_current_A=total,usable_current_A=psu_A*(1-reserve),
        psu_budget_pass=total<=psu_A*(1-reserve),
        voltage_drop_pass=all(x['within_3pct_design_target'] for x in results),
        evidence='Preliminary arithmetic only. Branch drops exclude common feeder, connectors and transients.',
        sccr='UNDETERMINED',ampacity='NOT EVALUATED',protection_coordination='PENDING')

def validate_wires(path):
    with Path(path).open(newline='') as f: rows=list(csv.DictReader(f))
    ids=set()
    for r in rows:
        if not r['wire_id'] or r['wire_id'] in ids: raise ValueError('Missing or duplicate wire ID')
        ids.add(r['wire_id'])
        if not r['from'] or not r['to'] or r['from']==r['to']: raise ValueError('Invalid endpoint')
        voltage_drop(1,float(r['one_way_m']),float(r['area_mm2']))
    return len(rows)
