from pathlib import Path
import json
root = Path(__file__).resolve().parent / 'data'
objects = {name: json.loads((root / (name + '.geojson')).read_text(encoding='utf-8')) for name in ('geography', 'places')}
(root / 'bundle.js').write_text('window.ATLAS_DATA=' + json.dumps(objects, ensure_ascii=False, separators=(',', ':')) + ';', encoding='utf-8')
