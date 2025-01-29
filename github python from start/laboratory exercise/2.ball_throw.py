v=int(input("enter velocity:"))
ph=int(input("enter player height:"))
a=16
t=(v/2*a)
print(f"time: {t} seconds")
h=a*(t**2)+v*t
print(f"height: {h} meters")
th=ph+h
print(f"total hegiht is: {th} meters")