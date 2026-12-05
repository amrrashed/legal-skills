#!/usr/bin/env python3
import json, sys
REQUIRED=['source','document_quality','case','first_instance','appeal','parties','facts','claims','defenses','procedural_history','issues','authorities','reasoning','holding','quotes','research_notes','warnings']
p=sys.argv[1] if len(sys.argv)>1 else 'case.json'
d=json.load(open(p,encoding='utf-8'))
missing=[k for k in REQUIRED if k not in d]
if missing: print('Missing keys: '+', '.join(missing),file=sys.stderr); sys.exit(1)
if d.get('document_quality',{}).get('overall_confidence') not in {'high','medium','low'}: print('Invalid overall_confidence',file=sys.stderr); sys.exit(1)
print('OK')
