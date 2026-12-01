import csv, sys
sys.path.insert(0, '/home/azureuser/bihar_hindi_dataset')
import importlib.util
spec = importlib.util.spec_from_file_location('g', '/home/azureuser/bihar_hindi_dataset/gen_dialogues_expansion.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
romanize = g.romanize
OVR = g.OVR

import re
# find words in bihari column that are not yet overridden and inspect romanization
vocab = set()
for sc, lines in g.DIALOGUES:
    for en,(spk,std,bih,feat) in enumerate(lines):
        for w in re.split(r'[\s।]+', bih):
            w = w.strip('?,।.').strip()
            if w:
                vocab.add(w)
miss = sorted(v for v in vocab if v not in OVR)
print(len(vocab), 'unique words,', len(miss), 'not overridden')
for w in miss:
    print(w, '->', romanize(w))
