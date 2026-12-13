"""Reproduce a descriptive falsification of radial monotonic drawdown.
Source: Garcia et al. (2024), USGS OFR 2023-1081, table 4 and discussion.
https://pubs.usgs.gov/publication/ofr20231081/full
Reported drawdowns are USGS analytical response estimates, not raw sensors.
No coefficients transferred; no claims of generalization.
"""
import json
from itertools import product

# well, distance_ft, reported response estimate (ft), detection status
ROWS = [(1162,536,0,'not_detected'),(401,1330,0,'not_detected'),
        (539,7100,7.5,'detected'),(381,7130,0.6,'ambiguous'),
        (482,9700,13.3,'detected'),(1172,21000,0,'not_detected')]

def main():
    pos = [r for r in ROWS if r[3]=='detected']
    neg = [r for r in ROWS if r[3]=='not_detected']
    near, far = sorted(pos,key=lambda r:r[1])
    pairs = list(product(pos,neg))
    wins = sum(p[1]<n[1] for p,n in pairs)
    ties = sum(p[1]==n[1] for p,n in pairs)
    # Squared-error projection onto y_near >= y_far for two detections.
    pooled = (near[2]+far[2])/2
    result = dict(evidence='published analytical response estimates; descriptive only',
        detected_distance_ratio=far[1]/near[1], detected_drawdown_ratio=far[2]/near[2],
        minimum_max_abs_error_monotone_ft=(far[2]-near[2])/2,
        monotone_two_point_projection_ft=pooled,
        distance_detection_auc=(wins+ties/2)/len(pairs), pair_count=len(pairs),
        ambiguous_well_excluded=True, non_detection_not_zero_true_drawdown=True)
    assert result['detected_drawdown_ratio']>1 and far[1]>near[1]
    assert abs(result['minimum_max_abs_error_monotone_ft']-2.9)<1e-9
    assert abs(result['distance_detection_auc']-1/3)<1e-9
    print(json.dumps(result,indent=2))
if __name__=='__main__': main()
