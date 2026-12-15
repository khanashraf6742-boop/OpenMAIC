import json, os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
import glob
slides = []
for _p in sorted(glob.glob(os.path.join(ROOT, 'script_*.json'))):
    slides += json.load(open(_p))
plan = []
for slide in slides:
    text = slide['narration']
    # One clip per slide, keyed by slide key, in script glob order.
    plan.append({'key': slide['key'], 'file': f"audio/{slide['key']}_p1.mp3", 'text': text})
json.dump(plan, open(os.path.join(ROOT, 'audio_plan.json'), 'w'), indent=1, ensure_ascii=False)
print('plan clips:', len(plan))
for e in plan: print(e['file'], len(e['text']))
