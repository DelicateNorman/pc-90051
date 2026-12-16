import sys
sys.path.insert(0,'chen/research')
from search import screen
from multiprocessing import Pool
cases=[(case,core,s,layers,cut,parity)
    for case,core,layers,cut,lo,hi in [
    ('epoxy-wc',6,2,1,74,79),('epoxy-wc',6,1,1,78,83),
    ('high-contrast',6,2,0,78,83)]
    for s in range(lo,hi) for parity in (0,1)]
if __name__=='__main__':
    with Pool(5) as pool:
        pool.map(screen,cases,chunksize=1)
