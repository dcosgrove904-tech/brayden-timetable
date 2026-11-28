"""Nightly copy of Brayden's routine + day plans from Reilly HQ db into data.json.
Usage: python3 sync.py <dump_dir> <repo_dir>
<dump_dir> holds ArtifactData out_dir dumps: timetables/brayden.json and dayplans/*.json
Prints CHANGED or UNCHANGED."""
import json, sys, os, glob, datetime
dump, repo = sys.argv[1], sys.argv[2]
def load(p):
    d = json.load(open(p)); return d.get('data', d) if isinstance(d, dict) and 'data' in d and isinstance(d['data'], dict) else d
path = os.path.join(repo, 'data.json'); D = json.load(open(path)); old = json.dumps(D, sort_keys=True)
tt = os.path.join(dump, 'timetables', 'brayden.json')
if os.path.exists(tt):
    st = load(tt).get('steps')
    if st: D['steps'] = st
today = datetime.date.today().isoformat(); plans = {}
for f in glob.glob(os.path.join(dump, 'dayplans', 'brayden-*.json')):
    day = os.path.basename(f)[len('brayden-'):-5]
    if day >= today:
        p = load(f); plans[day] = {k: p[k] for k in ('title','pic','replaceDay','routines','skip') if k in p}
D['plans'] = plans
new = json.dumps(D, sort_keys=True)
if new != old:
    D['updated'] = today
    json.dump(D, open(path, 'w'), ensure_ascii=False, indent=1); print('CHANGED')
else: print('UNCHANGED')
