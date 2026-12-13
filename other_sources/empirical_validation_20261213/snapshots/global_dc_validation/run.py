from pathlib import Path
import json, numpy as np, pandas as pd
P=Path(__file__).resolve().parent
G=3785.411784 # m3 per million US gallons
m=pd.read_csv(P/'meta_panel.csv'); s=pd.read_csv(P/'microsoft_fy25.csv'); h=pd.read_csv(P/'esif_monthly.csv')
assert len(m)==20 and len(s)==29 and len(h)==12
assert (m.c2025<=m.w2025).all() and (m.e2025>0).all()
m['withdrawal_m3']=m.w2025*G; m['consumption_m3']=m.c2025*G
m['withdrawal_intensity']=m.withdrawal_m3/m.e2025; m['consumption_intensity']=m.consumption_m3/m.e2025
m['consumed_fraction']=m.c2025/m.w2025.replace(0,np.nan)
# Conservative rounding sensitivity: +/- 0.5 Mgal, truncated at zero; not a measurement CI.
m['fraction_lo']=(m.c2025-.5).clip(lower=0)/(m.w2025+.5)
m['fraction_hi']=((m.c2025+.5)/(m.w2025-.5).where(m.w2025>.5)).clip(upper=1)
s['withdrawal_m3']=s.withdrawal_ml*1000; s['withdrawal_intensity']=s.withdrawal_m3/s.electricity_mwh
s['potable_m3_if_reported']=s.withdrawal_m3*(1-s.nonpotable_pct/100)
# Meta common-support 2025 retrospective temporal comparison, no 2025 water in training.
a=m.dropna(subset=['e2024','w2024']).copy()
a['actual']=a.withdrawal_m3
# fit a pooled volume-weighted coefficient to the identical 2024 cohort.
k=(a.w2024*G).sum()/a.e2024.sum()
a['pooled_2024']=k*a.e2025
a['site_2024']=a.w2024*G/a.e2024*a.e2025
a['volume_persistence']=a.w2024*G
# 100 GWh thresholds applied to 2024 only to test commissioning-like small bases; not proof of maturity.
def metrics(y,p):
 return {'WAPE':float(np.abs(y-p).sum()/y.sum()),'bias_fraction':float((p-y).sum()/y.sum()),'MAE_m3':float(np.abs(y-p).mean())}
res={'meta_named':len(m),'microsoft_named':len(s),'countries_union':len(set(m.country)|set(s.country)), 'meta_panel_complete_pairs':int(sum(m[f'e{y}'].notna().mul(m[f'w{y}'].notna()).sum() for y in range(2021,2026))), 'meta_positive_withdrawal':int((m.w2025>0).sum()),'meta_fraction_median':float(m.consumed_fraction.median()), 'meta_fraction_weighted':float(m.c2025.sum()/m.w2025.sum()),'meta_fraction_min_positive_withdrawal':float(m.consumed_fraction.min()),'meta_fraction_max':float(m.consumed_fraction.max()),'meta_fraction_robust_subset':m.loc[m.w2025>=10,'consumed_fraction'].quantile([.1,.5,.9]).tolist(),'meta_2025_cohort':len(a),'meta_2024_pooled_k':float(k),'meta_2025_metrics':{x:metrics(a.actual,a[x]) for x in ['pooled_2024','site_2024','volume_persistence']}}
for cutoff in [100000,500000]:
 b=a[a.e2024>=cutoff].copy(); kb=(b.w2024*G).sum()/b.e2024.sum(); b['pooled_2024']=kb*b.e2025
 res[f'meta_2025_sensitivity_{cutoff}']={'n':len(b),'metrics':{x:metrics(b.actual,b[x]) for x in ['pooled_2024','site_2024','volume_persistence']}}
# Transfer between operators: reported withdrawal/facility electricity, not IT WUE.
b=s.dropna(subset=['withdrawal_m3']).copy(); km=m.withdrawal_m3.sum()/m.e2025.sum(); ks=b.withdrawal_m3.sum()/b.electricity_mwh.sum()
res['cross_operator']={'meta_k':float(km),'ms_k':float(ks),'meta_to_ms':metrics(b.withdrawal_m3,km*b.electricity_mwh),'ms_to_meta':metrics(m.withdrawal_m3,ks*m.e2025),'ms_n':len(b),'ms_min':float(b.withdrawal_intensity.min()),'ms_max':float(b.withdrawal_intensity.max()),'ms_median':float(b.withdrawal_intensity.median())}
res['meta_const_1_8_consumption']=metrics(m.consumption_m3,1.8*m.e2025)
# Test a fixed 80% consumption fraction and leave-one-campus-out estimated fraction.
res['meta_fraction_prediction']={'fixed_0_8':metrics(m.consumption_m3,.8*m.withdrawal_m3),'loo_weighted':metrics(m.consumption_m3,m.withdrawal_m3*(m.consumption_m3.sum()-m.consumption_m3)/(m.withdrawal_m3.sum()-m.withdrawal_m3))}
# Cooling pathway: conditional on Q_flow thermal interpretation (air mean header conflicts with air std header).
h['air_delta_c']=h.air_return_c-h.air_supply_c; h['liquid_delta_c']=h.liquid_return_c-h.liquid_supply_c; h['liquid_heat_fraction']=h.liquid_q_kw/(h.air_q_kw+h.liquid_q_kw)
res['esif_conditional']={'air_delta_range':h.air_delta_c.agg(['min','max']).tolist(),'liquid_delta_range':h.liquid_delta_c.agg(['min','max']).tolist(),'liquid_fraction_range':h.liquid_heat_fraction.agg(['min','max']).tolist(),'mean_fraction':float(h.liquid_heat_fraction.mean())}
m.to_csv(P/'meta_2025_derived.csv',index=False); s.to_csv(P/'microsoft_derived.csv',index=False); a.to_csv(P/'meta_2025_predictions.csv',index=False); h.to_csv(P/'esif_derived.csv',index=False)
(P/'results.json').write_text(json.dumps(res,indent=2)+'\n'); print(json.dumps(res,indent=2))
# Google primary report page 96: withdrawal, discharge, consumption (not electricity).
g=pd.read_csv(P/'google_2025.csv'); assert len(g)==40
assert np.max(np.abs(g.withdrawal_mgal-g.discharge_mgal-g.consumption_mgal))<1e-8
g['consumed_fraction']=g.consumption_mgal/g.withdrawal_mgal
kg=g.consumption_mgal.sum()/g.withdrawal_mgal.sum(); kmf=m.c2025.sum()/m.w2025.sum()
res['google']={'named_sites':len(g),'combined_operator_locations':len(g)+len(m)+len(s),'countries_markets_union':len(set(g.country)|set(m.country)|set(s.country)), 'weighted_fraction_named':float(kg),'weighted_fraction_all_printed':10523/13562,'named_fraction_quantiles':g.consumed_fraction.quantile([.1,.5,.9]).tolist(),'subset_10mgal':g.loc[g.withdrawal_mgal>=10,'consumed_fraction'].quantile([.1,.5,.9]).tolist(),'google_to_meta':metrics(m.consumption_m3,kg*m.withdrawal_m3),'meta_to_google':metrics(g.consumption_mgal,kmf*g.withdrawal_mgal),'google_fixed_0_8':metrics(g.consumption_mgal,.8*g.withdrawal_mgal)}
res['meta_examples']=m[m.site.isin(['Prineville','Forest City','Clonee','Huntsville','Mesa'])][['site','withdrawal_intensity','consumption_intensity','consumed_fraction','fraction_lo','fraction_hi']].to_dict('records')
res['esif_march_remote_audit']={'raw_rows':12651,'unique_timestamps':12602,'excluded_conflicting_timestamps':49,'remaining':12553,'eligible_positive_heat_rows':12545,'air_delta_p05_p50_p95':[9.45,10.5,11.088],'liquid_delta_p05_p50_p95':[12.89,13.44,14.73],'liquid_fraction_p05_p50_p95':[0.8038113246768951,0.820726839131111,0.8352247359153087],'mean_air_kw':172.5332323634943,'mean_liquid_kw':787.4365332801948,'status':'executed via GitHub connector JS; reproduce using audit_esif.py with source file; raw bytes not retained locally'}
g.to_csv(P/'google_derived.csv',index=False)
(P/'results.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps({k:res[k] for k in ['google','meta_examples','esif_march_remote_audit']},indent=2))
# Retrospective rolling audit: one-year fit, same support for all models in each test year.
roll=[]
for year in range(2022,2026):
 prev=year-1
 d=m.dropna(subset=[f'e{prev}',f'w{prev}',f'e{year}',f'w{year}']).copy()
 for cutoff in [0,100000,500000]:
  z=d[d[f'e{prev}']>=cutoff]; y=z[f'w{year}']*G; e=z[f'e{year}']; p=z[f'w{prev}']*G; pe=z[f'e{prev}']; coeff=p.sum()/pe.sum()
  for model,pred in [('pooled',coeff*e),('site_intensity',p/pe*e),('volume_persistence',p)]:
   roll.append({'year':year,'prior_energy_cutoff_mwh':cutoff,'n':len(z),'model':model,**metrics(y,pred)})
pd.DataFrame(roll).to_csv(P/'rolling_validation.csv',index=False)
res['rolling_validation']=roll
(P/'results.json').write_text(json.dumps(res,indent=2)+'\n')
print(pd.DataFrame(roll).query('prior_energy_cutoff_mwh==0').pivot(index='year',columns='model',values='WAPE').round(3))
