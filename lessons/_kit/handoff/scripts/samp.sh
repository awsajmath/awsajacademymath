#!/bin/bash
# usage: samp.sh OUTDIR [ids...]
S=$1; shift; IDS=${@:-PK_1_more K_Count_from_50_to_100 G1_Count_on_to_120 G2_The_3_times_table G3_Understand_improper_fractions G4_Multiples G5_Solve_multi_step_problems}
mkdir -p $S; rm -f $S/*.png
S=$(realpath $S); cd "$(git -C "$(dirname "$0")" rev-parse --show-toplevel)/lessons/_kit" && timeout 600 python3 render_sheet_weasy.py $S -j 7 $IDS 2>&1 | grep -v Warning | tail -8
cd $S && for f in *.pdf; do pdftoppm -r 50 -png "$f" "${f%.pdf}"; done
python3 - <<'PY'
from PIL import Image
import glob
for base in sorted({p.rsplit('-',1)[0] for p in glob.glob('*-*.png') if not p.endswith('_all.png')}):
    ims=[Image.open(p) for p in sorted(glob.glob(base+'-*.png'), key=lambda x:int(x.rsplit('-',1)[1][:-4]))]
    rows=(len(ims)+4)//5
    out=Image.new('RGB',(min(5,len(ims))*ims[0].width, rows*ims[0].height),'white')
    for k,i in enumerate(ims): out.paste(i,((k%5)*i.width,(k//5)*i.height))
    out.save(base+'_all.png')
PY
