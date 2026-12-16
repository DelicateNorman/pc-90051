import sys
sys.path.insert(0,'chen/research')
import propose
from search import grid
propose.grid=lambda *args:grid(*args,parity=1)
propose.propose('high-contrast',6,78,2,0,'4.501','6.60','1/30000','contrast')
