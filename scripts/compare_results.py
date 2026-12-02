from pathlib import Path
import pandas as pd

def compare(root, runs_root):
    rows=[]
    for part in 'ABCD':
        runs=sorted(runs_root.glob('*/part_'+part))
        base=root/'results'/('part_'+part)
        for old in sorted(base.rglob('*.csv')):
            rel=old.relative_to(base)
            row=dict(part=part,file=str(rel),status='MISSING')
            new=runs[-1]/'colab_out'/rel if runs else None
            if new and new.is_file():
                try:
                    a,b=pd.read_csv(old),pd.read_csv(new)
                    row.update(old_rows=len(a),new_rows=len(b),status='EXACT' if a.equals(b) else 'DIFFERENT')
                    if not a.equals(b):
                        if a.shape==b.shape and a.columns.equals(b.columns):
                            diff=~(a.eq(b)|(a.isna()&b.isna()))
                            row['changed_columns']=';'.join(map(str,diff.columns[diff.any()]))
                            row['changed_cells']=int(diff.sum().sum())
                        else: row['changed_columns']='SHAPE_OR_SCHEMA'
                except Exception as exc: row.update(status='READ_ERROR',detail=type(exc).__name__)
            rows.append(row)
    return pd.DataFrame(rows)
