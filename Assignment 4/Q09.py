# Assignment 4 - Question 9
import math
d=float(input("Angle in degrees: ")); r=math.radians(d)
print("Sine:",math.sin(r)); print("Cosine:",math.cos(r))
print("Tangent:",math.tan(r) if not math.isclose(math.cos(r),0,abs_tol=1e-10) else "Undefined")
