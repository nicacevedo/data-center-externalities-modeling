"""Static screening, not groundwater forecast. Python 3 standard library only."""
from pathlib import Path
import csv, math, json, hashlib
P=Path(__file__).resolve().parent
with (P/'mandal_2024.csv').open() as f: rows=list(csv.DictReader(f))
HAM=10000; DAYS=365
out=[]; diagnostics=[]
for r in rows:
    v=lambda k: float(r[k])
    A=v('extractable_ham')*HAM; Q=v('total_extraction_ham')*HAM
    assert abs(v('recharge_total_ham')-v('natural_discharge_ham')-v('extractable_ham'))<.02
    assert abs(sum(v(k) for k in ('recharge_monsoon_rain_ham','recharge_monsoon_other_ham','recharge_nonmonsoon_rain_ham','recharge_nonmonsoon_other_ham'))-v('recharge_total_ham'))<.03
    base=100*Q/A
    assert abs(base-v('reported_stage_pct'))<.02
    # Record rather than repair rounding/assessment differences.
    diagnostics.append(dict(mandal=r['mandal'],sector_sum_minus_reported_total_ham=sum(v(k) for k in ('irrigation_ham','industrial_ham','domestic_ham'))-v('total_extraction_ham'),computed_stage_pct=base,reported_stage_pct=v('reported_stage_pct')))
    for demand in (246,1000):
        for theta in (0,.25,.5,.75,1):
            q= demand*DAYS*theta
            out.append(dict(mandal=r['mandal'],site=r['site'],freshwater_scenario_m3_day=demand,local_gw_fraction=theta,annual_increment_m3=q,base_stage_pct=base,stage_increment_pp=100*q/A,scenario_stage_pct=100*(Q+q)/A,share_reported_future_availability_pct=100*q/(v('net_future_ham')*HAM),additional_local_gw_to_90pct_m3_day=(.9*A-Q)/DAYS,additional_local_gw_to_100pct_m3_day=(A-Q)/DAYS))
assert len(out)==30
for r in out:
    assert r['stage_increment_pp']>=0
    if r['local_gw_fraction']==0: assert math.isclose(r['scenario_stage_pct'],r['base_stage_pct'])
with (P/'static_sensitivity.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=out[0]);w.writeheader();w.writerows(out)
# Characteristic diffusion times in homogeneous confined idealization (not local fit).
diff=[]
for d in (100,1000,5000):
    for T in (5,50):
        for S in (4e-5,.001):
            diff.append(dict(distance_m=d,transmissivity_m2_day=T,storativity=S,characteristic_time_days=d*d*S/(4*T)))
with (P/'diffusion_sensitivity.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=diff[0]);w.writeheader();w.writerows(diff)
# Recycled water is internal flow; do not add it to external withdrawal.
assert 246+61==307 and 22+39==61
summary={'status':'STATIC_SCREEN_ONLY','diagnostics':diagnostics,'equal_pulse_246_full_local':[r for r in out if r['freshwater_scenario_m3_day']==246 and r['local_gw_fraction']==1], 'reported_pipeline_mld_if_continuous':45*0.028316846592*86400/1000,'water_balance_design_m3_day':{'fresh':246,'internal_recycled':61,'gross_use':307,'domestic_wastewater':22,'equipment_cleaning_wastewater':39},'input_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [P/'mandal_2024.csv',P/'source_ledger.csv']}}
(P/'results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
