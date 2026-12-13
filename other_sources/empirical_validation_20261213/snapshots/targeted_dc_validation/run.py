"""Reproduce exploratory validation. Inputs are transcribed public tables/figure, not raw telemetry."""
import json
from pathlib import Path
import numpy as np
import pandas as pd
ROOT=Path(__file__).resolve().parent

def wape(y,p):
    y,p=np.asarray(y),np.asarray(p)
    return float(100*np.abs(y-p).sum()/np.abs(y).sum())

def model_metrics(y,p):
    y,p=np.asarray(y),np.asarray(p)
    return dict(wape_pct=wape(y,p),mae_gal=float(np.abs(y-p).mean()),bias_pct=float(100*(p-y).sum()/y.sum()),cvrmse_pct=float(100*np.sqrt(np.mean((y-p)**2))/y.mean()))

def ols(train,test,cols):
    X=train[cols].to_numpy(); Z=test[cols].to_numpy()
    mu=X.mean(axis=0); sd=X.std(axis=0);sd[sd==0]=1
    A=np.column_stack([np.ones(len(X)),(X-mu)/sd]);B=np.column_stack([np.ones(len(Z)),(Z-mu)/sd]); beta=np.linalg.lstsq(A,train.makeup_gal.to_numpy(),rcond=None)[0]
    return B@beta

def tower():
    d=pd.read_csv(ROOT/'tower_daily.csv');assert not d.duplicated('date').any(); assert len(d)==145
    assert (d.makeup_gal>0).all() and (d.cooling_load_ton_h>0).all()
    rows=[];preds=[]; summaries=[]
    for reg,dd in d.groupby('regime',sort=False):
        dd=dd.sort_values('date').reset_index(drop=True); dd=dd.assign(workday=(dd.day_code=='WD').astype(int))
        for scenario,n in [('primary',len(dd)),*([('baseline_first_64',64)] if reg=='baseline' else [])]:
            g=dd.iloc[:n].copy(); split=int(len(g)*2/3);tr,te=g.iloc[:split],g.iloc[split:]
            k=tr.makeup_gal.sum()/tr.cooling_load_ton_h.sum()
            models={'load_proportional':k*te.cooling_load_ton_h.to_numpy(),'load_affine':ols(tr,te,['cooling_load_ton_h']),'load_weather':ols(tr,te,['cooling_load_ton_h','dry_bulb_F','wet_bulb_F'])}
            for name,p in models.items():
                rows.append(dict(regime=reg,scenario=scenario,model=name,n_train=len(tr),n_test=len(te),train_end=tr.date.iloc[-1],test_start=te.date.iloc[0],test_end=te.date.iloc[-1],**model_metrics(te.makeup_gal,p),negative_predictions=int((p<0).sum())))
                for day,obs,pred in zip(te.date,te.makeup_gal,p):preds.append(dict(regime=reg,scenario=scenario,model=name,date=day,observed_makeup_gal=obs,predicted_makeup_gal=pred))
            summaries.append(dict(regime=reg,scenario=scenario,ratio_L_per_kWh_cooling=float(g.makeup_gal.sum()/g.cooling_load_ton_h.sum()*3.785411784/3.5168525),train_ratio_L_per_kWh_cooling=float(k*3.785411784/3.5168525),test_ratio_L_per_kWh_cooling=float(te.makeup_gal.sum()/te.cooling_load_ton_h.sum()*3.785411784/3.5168525)))
    pd.DataFrame(rows).to_csv(ROOT/'tower_metrics.csv',index=False);pd.DataFrame(preds).to_csv(ROOT/'tower_predictions.csv',index=False);return {'metrics':rows,'ratios':summaries}

def google():
    d=pd.read_csv(ROOT/'google_panel.csv');assert len(d)==128 and d.site.nunique()==40 and not d.duplicated(['site','year']).any()
    residual=float(abs(d.withdrawal_Mgal-d.discharge_Mgal-d.consumption_Mgal).max());assert residual<.051
    out=[]
    for year in [2023,2024,2025]:
        p=d[d.year==year-1];q=d[d.year==year];m=p.merge(q,on='site',suffixes=('_prev','_test'))
        for threshold in [0,10,100]:
            t=m[(m.withdrawal_Mgal_prev>0)&(m.withdrawal_Mgal_prev>=threshold)&(m.withdrawal_Mgal_test>0)]
            eligible=p[(p.withdrawal_Mgal>0)&(p.withdrawal_Mgal>=threshold)];pooled=eligible.consumption_Mgal.sum()/eligible.withdrawal_Mgal.sum()
            y=t.consumption_Mgal_test;w=t.withdrawal_Mgal_test
            models={'fixed_80':.8*w,'pooled_previous_year':pooled*w,'site_previous_year':t.consumption_Mgal_prev/t.withdrawal_Mgal_prev*w,'consumption_persistence':t.consumption_Mgal_prev}
            for name,pred in models.items():out.append(dict(test_year=year,prev_withdrawal_min_Mgal=threshold,n=len(t),model=name,wape_pct=wape(y,pred)))
    pd.DataFrame(out).to_csv(ROOT/'google_metrics.csv',index=False)
    return dict(max_balance_residual_Mgal=residual,metrics=out)

def mghpcc():
    d=pd.read_csv(ROOT/'mghpcc_monthly_approx.csv');a,b=d.water_kL_approx.to_numpy().reshape(2,12)
    # Error envelope: each estimated monthly value may vary by 100 kL. The difference in MAEs
    # can move by at most 400 kL (triangle inequality), not a statistical interval.
    return dict(n=len(d),first_year_mean_kL=float(a.mean()),second_year_mean_kL=float(b.mean()),annual_mean_wape=wape(b,np.repeat(a.mean(),12)),seasonal_lag_wape=wape(b,a),annual_mean_mae_kL=float(np.abs(b-a.mean()).mean()),seasonal_lag_mae_kL=float(np.abs(b-a).mean()),min_kL=int(min(a.min(),b.min())),max_kL=int(max(a.max(),b.max())))

def dalles():
    a=pd.read_csv(ROOT/'dalles_city_annual.csv');b=pd.read_csv(ROOT/'google_panel.csv');b=b[b.site=='The Dalles, OR'];c=a.merge(b,on='year');c['city_delivery_Mgal']=c.city_delivery_reported_gal/1e6;c['city_over_operator_withdrawal_pct']=100*c.city_delivery_Mgal/c.withdrawal_Mgal;c['operator_minus_city_Mgal']=c.withdrawal_Mgal-c.city_delivery_Mgal;c.to_csv(ROOT/'dalles_boundary_comparison.csv',index=False)
    return c[['year','city_delivery_Mgal','withdrawal_Mgal','consumption_Mgal','city_over_operator_withdrawal_pct','operator_minus_city_Mgal']].to_dict('records')
if __name__=='__main__':
    result={'tower':tower(),'google':google(),'mghpcc':mghpcc(),'dalles':dalles()};(ROOT/'results.json').write_text(json.dumps(result,indent=2));print(pd.read_csv(ROOT/'tower_metrics.csv').to_string(index=False));print(pd.read_csv(ROOT/'google_metrics.csv').query('prev_withdrawal_min_Mgal==0').to_string(index=False));print(result['mghpcc']);print(result['dalles'])
