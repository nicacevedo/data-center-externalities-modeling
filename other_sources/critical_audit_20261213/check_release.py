"""Audit numerical release without editing snapshots; optionally run adversarial verifier tests."""
import argparse, hashlib, json, pathlib, shutil, subprocess, sys, tempfile
import numpy as np
import pandas as pd
from verify_strict import verify

def main(root, fault=False):
    p=root/'snapshots/global_dc_validation'; q=root/'snapshots/targeted_dc_validation'
    m=pd.read_csv(p/'meta_panel.csv').dropna(subset=['e2024','w2024','e2025','w2025']); rng=np.random.default_rng(170)
    n=10000; a=np.maximum(0,m.w2024.to_numpy()+rng.uniform(-.5,.5,(n,len(m))));b=np.maximum(0,m.w2025.to_numpy()+rng.uniform(-.5,.5,(n,len(m))));e=m.e2024.to_numpy();f=m.e2025.to_numpy()
    pp=[a.sum(axis=1)[:,None]/e.sum()*f,a/e*f,a]; w=np.stack([np.abs(b-x).sum(axis=1)/b.sum(axis=1) for x in pp],axis=1)
    g=pd.read_csv(p/'google_2025.csv'); h=pd.read_csv(q/'google_panel.csv').query('year==2025').copy(); h['key']=h.site.str.split(',').str[0].str.replace('.','',regex=False).str.lower();g['key']=g.site.str.replace('.','',regex=False).str.lower(); j=g.merge(h,on='key',validate='one_to_one'); cols=[('withdrawal_mgal','withdrawal_Mgal'),('discharge_mgal','discharge_Mgal'),('consumption_mgal','consumption_Mgal')]
    res=json.loads((p/'results.json').read_text()); correction={k:{'old_value_mislabeled_m3':res['google'][k]['MAE_m3'],'actual_unit':'million US gallons','corrected_MAE_m3':res['google'][k]['MAE_m3']*3785.411784,'WAPE_unchanged':res['google'][k]['WAPE']} for k in ['meta_to_google','google_fixed_0_8']}
    out={'meta_rounding_sensitivity':{'draws':n,'cohort':len(m),'models':['pooled','site_intensity','volume_persistence'],'minimum_WAPE':w.min(axis=0).tolist(),'maximum_WAPE':w.max(axis=0).tolist(),'persistence_wins':int((w.argmin(axis=1)==2).sum()),'scope':'independent uniform rounding perturbations, not confidence intervals or exhaustive bounds'},'google_overlap':{'matched':len(j),'identical_all_three':int(np.logical_and.reduce([np.isclose(j[x],j[y]) for x,y in cols]).sum()),'scope':'normalized site keys, same source year, not independent validation'},'unit_corrections':correction}
    if fault:
        out['fault_injection']={}
        for case in ['no_op','corrupt_csv']:
            with tempfile.TemporaryDirectory() as td:
                dst=pathlib.Path(td)/'release';shutil.copytree(root,dst);f=dst/'snapshots/global_dc_validation/run.py'
                if case=='no_op':f.write_text('pass\n')
                else:
                    with f.open('a') as wfile:wfile.write("\nwith (P/'meta_2025_predictions.csv').open('a') as f: f.write('corrupted\\n')\n")
                mf=dst/'registry/SHA256SUMS';lines=mf.read_text().splitlines();rel=f.relative_to(dst).as_posix();mf.write_text('\n'.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+rel if l.endswith('  '+rel) else l for l in lines)+'\n')
                old=subprocess.run([sys.executable,str(dst/'reproducibility/verify.py')],capture_output=True,text=True);new=verify(dst)
                out['fault_injection'][case]={'old_exit':old.returncode,'strict_status':new['status'],'strict_failures':new['jobs']['global_dc_validation/run.py']['failures']};assert old.returncode==0 and new['status']=='FAIL'
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('release',type=pathlib.Path);p.add_argument('--fault',action='store_true');a=p.parse_args();print(json.dumps(main(a.release,a.fault),indent=2))
