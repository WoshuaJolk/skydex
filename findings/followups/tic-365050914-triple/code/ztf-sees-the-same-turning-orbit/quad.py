def quad(sid):
    hp=int(sid)>>35;b,rem=hp>>24,hp&((1<<24)-1);return {10:'A',11:'B'}.get(b,str(b))+''.join(str((rem>>(2*i))&3) for i in range(11,-1,-1))
