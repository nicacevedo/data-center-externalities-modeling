"""Reproduce remote March raw audit. No download attempted automatically.
Usage: python audit_esif.py /path/to/NREL_HPCDC_201703.csv
Source pin: https://raw.githubusercontent.com/M-D-Murphy/Data-Centre-Waste-Heat/f2f733afb2e788a7a8ba1145f2f4d0762ecff133/NREL_HPCDC_201703.csv
Git blob: db350d5db33c32a9ec922fb160147d7d9eab3833
"""
import sys, hashlib, json, pandas as pd
from pathlib import Path
p=Path(sys.argv[1]); raw=p.read_bytes(); blob=hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest(); assert blob=='db350d5db33c32a9ec922fb160147d7d9eab3833', blob
x=pd.read_csv(p,encoding='utf-8-sig'); x.columns=['time','air_q','air_supply','air_return','liq_q','liq_supply','liq_return']; x['time']=pd.to_datetime(x.time,format='%m/%d/%y %H:%M'); assert x.notna().all().all(); conflict=x.time.duplicated(keep=False); y=x[~conflict].copy(); z=y[(y.air_q>=0)&(y.liq_q>=0)&(y.air_q+y.liq_q>0)].copy(); z['air_delta']=z.air_return-z.air_supply; z['liquid_delta']=z.liq_return-z.liq_supply; z['liquid_fraction']=z.liq_q/(z.air_q+z.liq_q)
print(json.dumps({'sha256':hashlib.sha256(raw).hexdigest(),'raw_rows':len(x),'unique_timestamps':x.time.nunique(),'excluded_conflicting_timestamps':x.loc[conflict,'time'].nunique(),'remaining':len(y),'eligible_positive_heat_rows':len(z),'quantiles':z[['air_delta','liquid_delta','liquid_fraction']].quantile([.05,.5,.95]).to_dict(),'means':z[['air_q','liq_q']].mean().to_dict(),'cadence_min_counts':x.drop_duplicates('time').sort_values('time').time.diff().dt.total_seconds().div(60).value_counts().to_dict()},indent=2))
