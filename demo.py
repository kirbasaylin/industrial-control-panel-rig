from pathlib import Path
import json
from model import analyze,validate_wires
if __name__=='__main__':
    out=Path('results'); out.mkdir(exist_ok=True)
    r=analyze('data/loads.csv'); r['wire_rows_checked']=validate_wires('data/wires.csv')
    (out/'calculations.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2))
