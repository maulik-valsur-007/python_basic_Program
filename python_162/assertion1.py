x=int(input('Enter a number greter than 0:'))
try:
    assert (x>0)
    print("U enetered:",x)
except AssertionError:
    print("Wrong input entered ")
    
