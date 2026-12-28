# Independent check of continuous acceleration

The lead registered [an alternative formulation](control-plan.md) before examining outcomes. Using Python 3.12, NumPy 2.3.5 and SciPy 1.17.0 run

~~~sh
python3 -B control.py 2016 > control2016.csv
python3 -B control.py 2020 > control2020.csv
python3 -B compare.py development
python3 -B compare.py reserved
~~~

For one unit step with velocities v,w and positions p,q, d=w−v is the integral of acceleration and r=q−p−(v+w)/2 its integral weighted by 1/2−t. At fixed d the largest r under bound A>0 uses +A until (1+d/A)/2 and −A thereafter. Subtracting the weight at the switch when comparing controls leaves the integral difference unchanged and makes the integrand favor this choice on both sides. Reversing time negates r and mixing fills the interval. Hence 4|r|≤A−d²/A and |d|≤A suffice. Neighboring steps share positions and velocities.

Apply 4|r|+2td≤A(1+t²) at t=j/32, −32≤j≤32. Endpoints enforce |d|≤A. The omitted violation is at most A/4096 since the nearest tested t to d/A is within 1/64 and the shortfall is A(t−d/A)². Increasing A by A/4096 covers it. At A=0 endpoints force d=r=0.

Selections agreed on storms, lengths and starts, 86 in development and 65 in replication. All main triple scores agreed within 10⁻⁷. Every main discrete and continuous bracket overlapped the independent numerical estimate or bracket within that tolerance. This floating-point check cannot replace the investigator's exact arithmetic.
