"""Clean-input numerical replay. Does not verify empirical provenance or source rights."""
import argparse, hashlib, json, math, pathlib, shutil, subprocess, sys, tempfile
JOBS=[
 ('empirical_gap_closure','umatilla_check.py',[],['umatilla_result.json'],True),
 ('empirical_gap_closure','vizag_check.py',[],['vizag_result.json'],True),
 ('vizag_data_gap_closure','run.py',['mandal_2024.csv','source_ledger.csv'],['results.json','static_sensitivity.csv','diffusion_sensitivity.csv'],False),
 ('global_dc_validation','run.py',['meta_panel.csv','microsoft_fy25.csv','esif_monthly.csv','google_2025.csv'],['results.json','meta_2025_derived.csv','microsoft_derived.csv','meta_2025_predictions.csv','esif_derived.csv','google_derived.csv','rolling_validation.csv'],False),
 ('targeted_dc_validation','run.py',['tower_daily.csv','google_panel.csv','mghpcc_monthly_approx.csv','dalles_city_annual.csv'],['results.json','tower_metrics.csv','tower_predictions.csv','google_metrics.csv','dalles_boundary_comparison.csv'],False)]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def equal(a,b):
    if isinstance(a,dict) and isinstance(b,dict):return a.keys()==b.keys() and all(equal(a[k],b[k]) for k in a)
    if isinstance(a,list) and isinstance(b,list):return len(a)==len(b) and all(equal(x,y) for x,y in zip(a,b))
    if type(a) in (int,float) and type(b) in (int,float):return math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-8) or (math.isnan(a) and math.isnan(b))
    return a==b

def verify(root):
    root=root.resolve(); manifest=root/'registry/SHA256SUMS'; listed=set(); failures=[]
    for line in manifest.read_text().splitlines():
        digest,rel=line.split('  ',1); f=root/rel
        if rel in listed or not f.resolve().is_relative_to(root) or not f.is_file() or sha(f)!=digest:failures.append(rel)
        listed.add(rel)
    required={f.relative_to(root).as_posix() for f in (root/'snapshots').rglob('*') if f.is_file()}
    failures.extend(sorted(required-listed))
    out={'manifest_failures':failures,'jobs':{},'excluded':['ESIF March raw telemetry: not replayed; prior reported results hardcoded in global script','AP live acquisition: not run','Umatilla and initial Vizag: published-number arithmetic only']}
    if failures:out['status']='FAIL';return out
    for name,script,inputs,outputs,stdout_json in JOBS:
        src=root/'snapshots'/name; record={'status':'FAIL','failures':[],'files':{}};out['jobs'][name+'/'+script]=record
        with tempfile.TemporaryDirectory() as td:
            dst=pathlib.Path(td)
            try:
                for f in [script,*inputs]:shutil.copy2(src/f,dst/f)
                assert not any((dst/f).exists() for f in outputs)
                p=subprocess.run([sys.executable,str(dst/script)],cwd=dst,text=True,capture_output=True,timeout=120)
                record['exit_code']=p.returncode
                if p.returncode:raise RuntimeError(p.stderr[-1500:])
                if stdout_json:(dst/outputs[0]).write_text(p.stdout)
                for f in outputs:
                    if not (dst/f).is_file():record['failures'].append('missing generated '+f);continue
                    if f.endswith('.json'):
                        a=json.loads((src/f).read_text());b=json.loads((dst/f).read_text())
                        if name=='global_dc_validation':
                            a.pop('esif_march_remote_audit',None);b.pop('esif_march_remote_audit',None)
                        ok=equal(a,b)
                    else:ok=sha(src/f)==sha(dst/f)
                    record['files'][f]=ok
                    if not ok:record['failures'].append('mismatch '+f)
                record['status']='PASS' if not record['failures'] else 'FAIL'
            except Exception as exc:record['failures'].append(str(exc))
    out['status']='PASS' if all(x['status']=='PASS' for x in out['jobs'].values()) else 'FAIL'
    return out
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('release',type=pathlib.Path);p.add_argument('--out',type=pathlib.Path);a=p.parse_args();r=verify(a.release);s=json.dumps(r,indent=2)+'\n';print(s);a.out and a.out.write_text(s);sys.exit(r['status']!='PASS')
