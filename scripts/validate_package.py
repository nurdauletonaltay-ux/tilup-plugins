from pathlib import Path
import json,re
root=Path(__file__).resolve().parents[1]
market=json.loads((root/'.claude-plugin/marketplace.json').read_text())
for entry in market['plugins']:
    plugin=(root/entry['source']).resolve()
    assert plugin.is_relative_to(root.resolve())
    meta=json.loads((plugin/'.claude-plugin/plugin.json').read_text())
    assert meta['name']==entry['name'] and re.fullmatch(r'\d+\.\d+\.\d+',meta['version'])
    for skill in (plugin/'skills').iterdir():
        text=(skill/'SKILL.md').read_text()
        assert text.startswith('---\nname: '+skill.name+'\n')
        for target in re.findall(r'\]\((references/[^)]+)\)',text):assert (skill/target).is_file(),target
        refs=skill/'references'
        cs=json.loads((refs/'components.json').read_text())['components']
        icons=json.loads((refs/'icons.json').read_text())['icons']
        tokens=json.loads((refs/'tokens.json').read_text())
        ids={v['id'] for v in tokens['variables']}
        collections={c['id']:{m['modeId'] for m in c['modes']} for c in tokens['collections']}
        for v in tokens['variables']:
            assert set(v['valuesByMode'])<=collections[v['collectionId']]
            for val in v['valuesByMode'].values():
                if isinstance(val,dict) and val.get('type')=='VARIABLE_ALIAS':assert val['id'] in ids
        for c in cs+icons:
            assert c['id'] and len(c['key'])==40 and c['publishStatus']=='UNPUBLISHED'
            if c['type']=='COMPONENT_SET':
                expected=1
                for p in c['properties'].values():
                    if p['type']=='VARIANT':expected*=len(p['variantOptions'])
                assert expected==len(c['variants']),(c['name'],expected)
                assert len({v['name'] for v in c['variants']})==expected
        audit=json.loads((refs/'screen-audit.json').read_text())
        assert len(audit['screens'])==10
        assert all(s['width']==1440 and not s['outside'] and not s['zeroText'] and s['images']==0 for s in audit['screens'])
        assert audit['instanceCount']==sum(s['instances'] for s in audit['screens'])
        assert [p['name'] for p in audit['pages']]==['Design','UX Research','Design System']
print('PASS: plugin paths, versions, references, aliases, complete variants and 10-screen audit')
