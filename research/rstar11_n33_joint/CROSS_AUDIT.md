# Independent cross-audit

The independent subagent `r5-joint-a` re-enumerated the 101 negative
$S_6$-orbits (30,750 pairs) and the 5,721 $Y/Z$ incidence shapes without
calling `verify_certificates.py`. It reconstructed the allowed masks,
checked that weights vanish off the allowed residual, and recomputed the
exact robust gaps. All 5,721 were strictly positive, with
$\min G/(D\cdot 10^4)=7.76800366566727$ at orbit 11,
$r=(0,0,0,0,1,4)$, $s=(0,0,0,5,0,0)$. The other 32,754 degree pairs have
positive separate uniform gap and therefore positive joint gap. Its
original 30-certificate report was an unfinished search, not a
contradiction; the full certificate file closes the remaining classes.
