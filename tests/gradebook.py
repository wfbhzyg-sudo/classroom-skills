from pathlib import Path
import json,subprocess,tempfile,sys
tool=Path(__file__).resolve().parents[1]/'skills/classroom-gradebook/scripts/audit_cells.py'
k=['T-A','H1','X']
b=[dict(key=k,score=None,note=''),dict(key=['T-A','H1','Y'],score='8.125',note='a')]
p=[dict(key=k,old=None,new='0')]
a=[dict(b[0],score='0.00'),b[1]]
tests=[
 ('ok',b,p,a,0,None),
 ('reordered',b,p,a[::-1],0,None),
 ('unchanged',b,[],b,0,None),
 ('blank-not-zero',b,p,b,1,'target_mismatch_after'),
 ('note',b,p,[a[0],dict(a[1],note='b')],1,'note_changed_after'),
 ('precision',b,p,[a[0],dict(a[1],score='8.12')],1,'unplanned_after'),
 ('stale',b,[dict(p[0],old='1')],a,1,'stale_plan'),
 ('missing',b,p,a[:1],1,'missing_before_row_in_after'),
 ('unexpected',b[:1],p,a,1,'unexpected_after'),
 ('duplicate',b,p+p,a,2,None),
 ('no-op',b,[dict(p[0],new=None)],b,1,'redundant_plan'),
 ('nonnumeric',b,p,[dict(a[0],score='NaN'),b[1]],2,None),
 ('empty',[],[],[],2,None),
 ('two classes',b+[dict(b[0],key=['T-B','H1','X'])],p,a+[dict(b[0],key=['T-B','H1','X'])],0,None)]
with tempfile.TemporaryDirectory() as work:
 for name,before,plan,after,code,why in tests:
  args=[]
  for idx,rows in enumerate([before,plan,after]):
   f=Path(work)/str(idx)
   f.write_text(json.dumps(rows))
   args.append(str(f))
  proc=subprocess.run([sys.executable,str(tool),*args],capture_output=True,text=True)
  assert proc.returncode==code,(name,proc)
  if why:assert why in json.loads(proc.stdout)['issues'],name
  print('PASS',name)
