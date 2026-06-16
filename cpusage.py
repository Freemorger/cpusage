import time

def get_cpu_dat() -> [int]:
    f = open("/proc/stat", "r")
    l = f.readline()
    ws = [item.strip() for item in l.split(' ') if item.strip().isdigit()] 
    
    total = 0
    idle  = 0
    for idx, w in enumerate(ws):
        i = int(w)
        if idx == 3: #idle 
            idle = i
        total += i 
    return [total, idle]
    
(total1, idle1) = get_cpu_dat()
time.sleep(0.5)
(total2, idle2) = get_cpu_dat()

total_d = total2 - total1 
idle_d  = idle2  - idle1 

cpu_util = 100 * (total_d - idle_d) / total_d 
print(cpu_util)
