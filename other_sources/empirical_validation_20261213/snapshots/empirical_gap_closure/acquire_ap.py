"""Fetch catalog-listed CSV resources on an internet-enabled host.
Raw files are not scientific-ready or licensed for automatic redistribution.
No authentication, no guessed endpoints, no overwrite of existing files.
"""
import argparse, csv, hashlib, json, os, pathlib, tempfile, urllib.request
from datetime import datetime, timezone
SOURCES = {
 'gwl_telemetry_2021_2025': 'https://nwdp.nwic.gov.in/dataset/ae3911ad-4c52-4b00-a882-980c7cf17f59/resource/b57798f7-9a87-423f-9b99-c7d15eacc902/download/gwl_tel_6_hourly_andhra_pradesh_gw_ap_2021_2025.csv',
 'gwl_manual_monthly_2002_2026': 'https://nwdp.nwic.gov.in/dataset/91109edb-db40-42e4-a341-ff869667897c/resource/7df4b96d-3af5-4b16-b714-74ff6426ff5f/download/ground_water_level_manual_monthly_andhra_pradesh_2002_2026.csv',
 'rainfall_telemetry_2021_2025': 'https://nwdp.nwic.gov.in/dataset/4fb85d85-3237-407e-b4be-d6d47983d88a/resource/eb413358-7913-4a4d-98ce-ac282d157c09/download/rainfall_tel_hr_andhra_pradesh_gw_ap_2021_2025.csv',
}
def profile(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        sample=f.read(16384); f.seek(0)
        if sample.lstrip().lower().startswith(('<','{')): raise ValueError('HTML/XML/JSON instead of CSV')
        dialect=csv.Sniffer().sniff(sample, delimiters=',;\t|')
        rows=csv.reader(f,dialect)
        header=next(rows)
        if len(header)<2: raise ValueError('not tabular CSV')
        count=0; wrong=0
        for row in rows:
            count+=1; wrong+=len(row)!=len(header)
        return {'header':header, 'rows':count, 'rows_wrong_width':wrong, 'delimiter':dialect.delimiter}
def acquire(name,url,out,limit):
    dest=out/(name+'.csv')
    if dest.exists(): raise FileExistsError(dest)
    fd,tmp=tempfile.mkstemp(dir=out,suffix='.part'); h=hashlib.sha256(); size=0
    try:
        with os.fdopen(fd,'wb') as f, urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'academic-data-acquisition/1.0'}),timeout=45) as response:
            for chunk in iter(lambda:response.read(1024*1024),b''):
                size+=len(chunk)
                if size>limit: raise ValueError('size cap exceeded')
                h.update(chunk); f.write(chunk)
            final_url=response.geturl(); content_type=response.headers.get('Content-Type')
        # Preserve downloaded bytes even if parse fails, for provenance.
        os.rename(tmp,dest)
        rec={'source':name,'url':url,'final_url':final_url,'content_type':content_type,'bytes':size,'sha256':h.hexdigest(),'path':str(dest),'retrieved_utc':datetime.now(timezone.utc).isoformat()}
        try: rec.update(profile(dest)); rec['status']='RAW_CSV_PROFILED_NOT_SCIENTIFIC_QA'
        except Exception as e: rec.update(status='RAW_BYTES_RETAINED_PARSE_FAILED',error=str(e))
        return rec
    finally:
        if os.path.exists(tmp):os.unlink(tmp)
def main():
    p=argparse.ArgumentParser();p.add_argument('--out',type=pathlib.Path,required=True);p.add_argument('--max-mib',type=int,default=2048);p.add_argument('--only',choices=SOURCES);a=p.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    manifest=[]
    for name,url in SOURCES.items():
        if a.only and name!=a.only:continue
        try: manifest.append(acquire(name,url,a.out,a.max_mib*1024**2))
        except Exception as e: manifest.append({'source':name,'url':url,'status':'NOT_ACQUIRED','error':str(e)})
    target=a.out/('acquisition_manifest_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.json'); target.write_text(json.dumps(manifest,indent=2)); print(target)
    return int(any(r['status']!='RAW_CSV_PROFILED_NOT_SCIENTIFIC_QA' for r in manifest))
if __name__=='__main__': raise SystemExit(main())
