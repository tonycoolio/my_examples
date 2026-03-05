# -*- coding: utf-8 -*-
"""
Created on Thu Mar 23 07:39:09 2023

@author: antho
"""

def fib (n):
    if type(n) != int:
        raise TypeError("Vlue should be an integer")
    else:
        if n <1:
            raise ValueError("Integer value need to be greater than or equal to 1")
        elif n == 1:
            return 0
        elif n == 2:
            return 1
        else:
            return (fib (n-1) + fib(n-2))
        
def fib_series(n):
    for i in range(1,n+1):
        f = fib(i)
        print (str(f) + ',')
        
        
fib_series(500)