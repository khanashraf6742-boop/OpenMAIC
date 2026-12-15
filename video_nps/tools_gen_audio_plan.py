#!/usr/bin/env python3
"""Build audio_plan.json from audio/<key>_p<N>.mp3 clips (script order)."""
import glob, json, os
ROOT = os.path.dirname(os.path.abspath(__file__))
plan = []
for path in sorted(glob.glob(os.path.join(ROOT, 'script_*.json'))):
    for s in json.load(open(path)):
        key = s['key']
        clips = sorted(glob.glob(os.path.join(ROOT, 'audio', key + '_p*.mp3')))
        for c in clips:
            plan.append({'key': key, 'file': os.path.relpath(c, ROOT)})
json.dump(plan, open(os.path.join(ROOT, 'audio_plan.json'), 'w'), ensure_ascii=False, indent=1)
print('audio_plan.json entries:', len(plan), '| unique slides:', len({e['key'] for e in plan}))
