from pathlib import Path
p=Path('docs/STATUS.md'); lines=p.read_text(encoding='utf-8').splitlines(); out=[]
for line in lines:
 if line.strip()=='-': continue
 out.append(line)
 if line.startswith('- Parrot USPTO CPU'):
  out.append('- Yield-BERT USPTO milligram CPU inference returned standardized outputs 0.0080288853 and 0.0067261667; applicability unknown and no percent yield adopted. DRFP produced 2048-bit fingerprints with 42/68 nonzero bits; the existing Buchwald-Hartwig regressor is out-of-domain.')
p.write_text('\n'.join(out)+'\n',encoding='utf-8')
