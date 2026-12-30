"""The word of one light. first = result of lean.fit(), second = result of second.read(), g = brightest G.
A kind is given only if both programs agree, the best model of the first leads all other kinds by 20 (in units of its own misfit), and the light is not fainter, dustier or dirtier than the known lights the limits come from."""
CORE=('II','IIn','Ibc')
def word(first,second,g,lead=20,misfit=2.5,faintest=19.05,stray=0.712):
    if 'Ia' not in first: return 'unclear'
    c={k:first[k]['chi2'] for k in('Ia','glow')+CORE}; b=min(c,key=c.get); s=c[b]/max(first['n']-6,1)
    if s>misfit: return 'unclear'
    d={k:(c[k]-c[b])/max(1,s) for k in c}; w='unclear'
    if b in CORE and min(d['Ia'],d['glow'])>=lead: w='core collapse'
    elif b not in CORE and min(v for k,v in d.items() if k!=b)>=lead: w={'Ia':'type Ia','glow':'glow'}[b]
    if w=='unclear' or w=='glow': return 'unclear'
    if first[b]['av']>=3.6 or second.get('z') is not None and second['z']<.003 or g>faintest: return 'unclear'
    u=first['used']; q=[first['snr'][i]**2 for i in u]; dirt=sum(a*first['stray'][i]/max(first['top'][i],1e-9) for a,i in zip(q,u))/max(sum(q),1e-9)
    if dirt>stray: return 'unclear'
    return w if second['word']==('Ia' if w=='type Ia' else 'other') else 'unclear'
