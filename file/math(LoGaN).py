#math sum
"""
import math
print(math.pi)
print (math.sqrt(6))
print(math.acos(-1))
print(math.atan(90))
print(math.ceil(6.4))
print(math.degrees(7))
print(math.factorial(6))
print(math.exp(4))
print(math.exp2(5))
print(math.expm1(8))
print(math.fabs(8))
print(math.floor(78))
print(math.gamma(5))
print(math.gcd(8,12))
print(math.hypot(3,4))
print(math.inf)
print(math.isqrt(7))
print(math.lcm(90,120))
print(math.log(5))
print(math.log10(5))
print(math.modf(89.56))
print(math.nan)
"""
#2scipy
"""
import scipy.constants as c
print(c.gram)
print(c.hour)
print(c.degree)
"""
#3 timnne
"""
import time as t
print("hii mf")

t.sleep(10)
print("prisha")
print(t.ctime(9))
print(t.strftime("%y"))
print(t.strftime("%y:%m"))
print(t.strftime("%y:%m:%d"))
"""
#4 calender
"""
import calendar as c
print(c.calendar(2027))
print(c.month(2025,9))
print(c.isleap(2025))
print(c.leapdays (2020,2030))
print(c.weekday(2025,9,11))
print(c.monthcalendar(2025,9))
print(c.monthrange(2025,9))
"""
#5 filter
"""
num=[1,2,3,4,5,6]
even=list(filter(lambda x:x%2==0, num))
print(even)
"""
#6 mapping
"""
num=[1,2,3,4,5,6]
sqt=list(map(lambda x :x**2,num))
print(sqt)
"""




