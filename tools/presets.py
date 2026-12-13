#!/usr/bin/env python3
"""Generates the Swamp background presets from the base "Peat Night" theme.

Base theme: themes/swamp-color-theme.json. The script swaps its background,
frame and accent colors for each preset palette and writes themes/swamp-<id>.json.
Syntax colors are shared by all presets: edit them only in the base theme,
then re-run:  python3 tools/presets.py
"""
import json, re, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = ['FR','SI','SE','TB','ED','SL','SEAM','AC','WID','WIDB','HOV','ISL','TH','LN','IG']
PRESETS = {
 # id: (label, description, palette)
 'peat':   ('Swamp', 'Peat Night', dict(FR='141210',SI='1E1B16',SE='27231C',TB='191713',ED='1A1814',SL='3A3122',SEAM='0C0B09',AC='E0A24A',WID='24201A',WIDB='3A3226',HOV='2A251D',ISL='2E281F',TH='211E18',LN='4E463A',IG='2E2920')),
 'oak':    ('Swamp · Bog Oak', 'Bog Oak', dict(FR='1C1513',SI='2E2320',SE='382B27',TB='241C19',ED='251E1B',SL='4A3730',SEAM='120D0C',AC='D9935A',WID='30251F',WIDB='4A3830',HOV='332824',ISL='3A2D28',TH='2A211D',LN='5A4840',IG='362A26')),
 'wine':   ('Swamp · Old Wine', 'Old Wine', dict(FR='1A1214',SI='2A1D20',SE='342428',TB='21171A',ED='22181B',SL='45302F',SEAM='100A0B',AC='D9A05A',WID='2C1F22',WIDB='463034',HOV='302225',ISL='38282A',TH='271B1E',LN='584548',IG='32242A')),
 'khaki':  ('Swamp · Khaki', 'Khaki', dict(FR='2B281C',SI='403B28',SE='49432F',TB='353020',ED='2B261D',SL='575036',SEAM='211C14',AC='D8A657',WID='3A3524',WIDB='4E4433',HOV='4A4530',ISL='4D4733',TH='3B3624',LN='665C54',IG='3A3428')),
 'forest': ('Swamp · Forest Dusk', 'Forest Dusk', dict(FR='15180F',SI='20251A',SE='293021',TB='1A1E15',ED='1C2017',SL='363F2A',SEAM='0D0F09',AC='C9B458',WID='252B1E',WIDB='3A4230',HOV='262C1F',ISL='2C3324',TH='1F241A',LN='4A5240',IG='2A3022')),
 'slate':  ('Swamp · Storm Slate', 'Storm Slate', dict(FR='1A1D22',SI='262A31',SE='2E333B',TB='20242A',ED='22262C',SL='3C4048',SEAM='121418',AC='D8A657',WID='2A2E35',WIDB='3E434C',HOV='2C3139',ISL='333842',TH='252930',LN='4E5460',IG='2E333B')),
 'obsidian':('Swamp · Obsidian', 'Obsidian & Gold', dict(FR='121214',SI='1C1C1F',SE='252528',TB='17171A',ED='19191B',SL='33302A',SEAM='0A0A0B',AC='D4AF5A',WID='222225',WIDB='38383C',HOV='242428',ISL='2A2A2E',TH='1E1E21',LN='4A4A50',IG='2A2A2E')),
}
def main():
    base_path = os.path.join(ROOT,'themes','swamp-color-theme.json')
    src = open(base_path, encoding='utf-8').read()
    base = PRESETS['peat'][2]
    contributes = []
    for pid,(label,desc,pal) in PRESETS.items():
        if pid == 'peat':
            contributes.append({'label':label,'uiTheme':'vs-dark','path':'./themes/swamp-color-theme.json'}); continue
        out = src
        for k in KEYS:  # exact hex replacement (with or without alpha), case-insensitive
            out = re.sub('#'+base[k]+r'(?=[0-9A-Fa-f]{2}"|")', '#'+pal[k], out, flags=re.I)
        d = json.loads(out); d['name'] = label
        fn = f'swamp-{pid}.json'
        with open(os.path.join(ROOT,'themes',fn),'w',encoding='utf-8') as f:
            json.dump(d,f,indent=2,ensure_ascii=False); f.write('\n')
        contributes.append({'label':label,'uiTheme':'vs-dark','path':'./themes/'+fn})
    pk_path = os.path.join(ROOT,'package.json')
    pk = json.load(open(pk_path,encoding='utf-8'))
    pk['contributes']['themes'] = contributes
    with open(pk_path,'w',encoding='utf-8') as f: json.dump(pk,f,indent='\t',ensure_ascii=False); f.write('\n')
    print('presets:', ', '.join(c['label'] for c in contributes))
if __name__ == '__main__': main()
