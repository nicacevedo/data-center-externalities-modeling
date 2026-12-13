"""Design-document arithmetic; not observed WUE or comparable water accounting.
Source: SEIAA clearance mirror, proposal SIA/AP/INFRA2/576702/2026.
"""
import json
mw, fresh, recycled = 512, 246, 61
nameplate_mwh_day = mw * 24
assert fresh + recycled == 307
out = {'evidence': 'planned requirement / hypothetical nameplate hours',
       'power_requirement_mw': mw, 'nameplate_mwh_day': nameplate_mwh_day,
       'fresh_m3_day': fresh, 'recycled_m3_day': recycled,
       'total_m3_day': fresh + recycled,
       'fresh_per_nameplate_mwh': fresh/nameplate_mwh_day,
       'total_per_nameplate_mwh': (fresh+recycled)/nameplate_mwh_day,
       'illustrative_1_8_m3_mwh_scenario_m3_day': 1.8*nameplate_mwh_day,
       'illustrative_scenario_to_fresh_requirement_ratio': 1.8*nameplate_mwh_day/fresh,
       'warning': 'Different boundaries: constant cooling consumption coefficient vs planned fresh project requirement; not measured savings.'}
assert abs(out['fresh_per_nameplate_mwh']-0.02001953125)<1e-12
print(json.dumps(out, indent=2))
