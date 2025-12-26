from decimal import Decimal , getcontext
import math

def chudnovsky_algorithm ( n ) :
    """
    6 Calcule pi avec n décimales en utilisant
    7 l' algorithme de Chudnovsky
    8 
    """
    getcontext().prec = n + 2
    C = 426880 * Decimal (10005) . sqrt ()
    K = Decimal (6)
    M = Decimal (1)
    X = Decimal (1)
    L = Decimal (13591409)
    S = L

    for i in range (1 , n ) :
        M = M * ( K **3 - 16* K ) / (( i +1) **3)
        L += 545140134
        X *= -262537412640768000
        S += Decimal ( M * L ) / X

    pi = C / S
    return pi
 # Calcul de pi avec 1000 décimales
pi_1000 = chudnovsky_algorithm (1000)
print(f" Pi avec 1000 décimales :\n { pi_1000 } " )
