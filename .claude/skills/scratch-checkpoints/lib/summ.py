import json,sys
p=json.load(open(sys.argv[1]))
for t in p['targets']:
    print('==',t['name'],'stage' if t['isStage'] else '', 'layer',t.get('layerOrder'),'xy',t.get('x'),t.get('y'),'size',t.get('size'),'dir',t.get('direction'),'vis',t.get('visible'),'rot',t.get('rotationStyle'),'cur',t['currentCostume'])
    print('  vars',t['variables'],'bc',t.get('broadcasts'),'lists',t['lists'])
    print('  costumes',[(c['name'],c['md5ext']) for c in t['costumes']])
    print('  sounds',[(c['name'],c['md5ext']) for c in t['sounds']])
    print('  nblocks',len(t['blocks']),'tops',sum(1 for b in t['blocks'].values() if isinstance(b,dict) and b.get('topLevel')))
    print('  comments',len(t.get('comments',{})))
