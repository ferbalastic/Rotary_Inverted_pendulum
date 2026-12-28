import matplotlib.pyplot as plt

g=9.8
k=0.1
T = 10.0

def simulate(dt):
    n_steps = round(T/dt)
    y,v =0.0,0.0
    times, speeds=[0.0],[0.0]
    for step in range(n_steps):
        a = g - k*v**2
        y = y + v*dt
        v = v + a*dt
        times.append((step+1)*dt)
        speeds.append(v)
    return times,speeds

for dt in [0.5,0.1,0.001]:
    t,v = simulate(dt)
    plt.plot(t,v,label=f"dt = {dt}")
    
plt.xlabel("time (s)")
plt.ylabel("speed (m/s)")
plt.legend()
plt.show()
