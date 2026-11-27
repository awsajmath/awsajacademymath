"""Dump lessons/_kit/tools_catalog.py to JSON for tools_inventory.js.
   python3 catalog_dump.py /tmp/catalog.json"""
import os, sys, json
K = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../..'))
sys.path.insert(0, K)
import tools_catalog as C
out = {'existing': [dict(key=v['key'], name=v['name'], file=v['file'], grades=v['grades'], shows=v['shows'], example=v['example'], variant_of=v['variant_of']) for v in C.EXISTING.values()],
       'planned': [dict(key=v['key'], name=v['name'], priority=v['priority'], est=v['est_problems'], grades=v['grades'], purpose=v['purpose'], near=v['near']) for v in C.PLANNED.values()]}
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else 'catalog.json', 'w'), indent=1)
print(len(out['existing']), 'built,', len(out['planned']), 'planned')
