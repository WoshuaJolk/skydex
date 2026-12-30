import json,sys
def load(s):
    d={}
    for p in json.load(open(f'd_{s}.json'))['parameters']:
        for k in p:
            if k.endswith('Values') and k!='minMaxValues': d[p['variableName'] if k!='errorValues' and k!='minValues' else p['variableName']+'_err']=p[k]
    return d
if __name__=='__main__':
    d=load(sys.argv[1]); print({k:(len(v),v[0]) for k,v in d.items()})
