g=9.8
dt=0.001
T = 6.0

n_steps=round(T/dt)

y=0.0
v=0.0

for step in range(n_steps):
    y = y+v*dt
    v = v + g*dt
print(f"Simulated distance after {T} s: {y}")
print(f"Exact distance from s = 0.5*g*t^2: {0.5*g*T**2}")