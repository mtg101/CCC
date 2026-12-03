import json,sys
p=json.load(open(sys.argv[1]))
only=sys.argv[2:] 
def inp(B,b,name):
    v=b['inputs'][name]
    x=v[1]
    if isinstance(x,list): return repr(x[1]) if x[0]!=12 else '('+x[1]+')'
    if x is None: return '_'
    if len(v)==3 and isinstance(v[2],list): pass
    return '{'+expr(B,x)+'}'
def expr(B,i):
    b=B[i]
    if isinstance(b,list): return str(b)
    s=b['opcode']
    if b['opcode']=='procedures_call' or b['opcode']=='procedures_prototype': s+=' "'+b['mutation']['proccode']+'"'
    args=[f"{k}={inp(B,b,k)}" for k in b['inputs'] if k not in('SUBSTACK','SUBSTACK2')]
    args+=[f"{k}={v[0]!r}" for k,v in b['fields'].items()]
    return s+(' ['+', '.join(args)+']' if args else '')
def stack(B,i,d):
    while i:
        b=B[i]
        print('  '*d+expr(B,i)+('   #'+i if 0 else ''))
        for k in('SUBSTACK','SUBSTACK2'):
            if k in b['inputs'] and b['inputs'][k][1]:
                print('  '*d+' '+k+':'); stack(B,b['inputs'][k][1],d+1)
        i=b['next']
for t in p['targets']:
    if only and t['name'] not in only: continue
    print('=====',t['name'])
    B=t['blocks']
    for i,b in B.items():
        if isinstance(b,dict) and b.get('topLevel'):
            print(f"-- top x={b.get('x')} y={b.get('y')}"); stack(B,i,1)
    for c in t.get('comments',{}).values(): print('  COMMENT',c)
