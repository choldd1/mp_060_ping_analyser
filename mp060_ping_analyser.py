project_name: str = "mp_060_ping_analyser"


with open("data/ping_log.txt", "r") as file:
    lines = file.readlines()

print(f"Loaded {len(lines)} lines from ping_log.txt")
latencies = []
lost_packets = 0

for line in lines:
    if "time=" in line:
        parts = line.split("time=")
        ms_part = parts[1].split("ms")
        latencies.append(int(ms_part[0]))
    elif "Request timed out" in line:
        lost_packets = lost_packets + 1

print(f"Successful pings: {len(latencies)}")
print(f"Lost packets: {lost_packets}")
total=0
for value in latencies:
    total=total+value

avg_latency=total/len(latencies) 
min_latency=min(latencies)
max_latency=max(latencies)

print(f"Average latency: {avg_latency:.2f} ms")
print(f"Minimum latency: {min_latency} ms")
print(f"Maximum latency: {max_latency} ms")
files = ["data/ping_log.txt", "data/ping_log_day.txt"]

for filename in files:
    print(f"\n--- Results for {filename} ---")
    with open(filename, "r") as file:
        lines = file.readlines()

    latencies = []
    lost_packets = 0

    for line in lines:
        if "time=" in line:
            parts = line.split("time=")
            ms_part = parts[1].split("ms")
            latencies.append(int(ms_part[0]))
        elif "Request timed out" in line:
            lost_packets = lost_packets + 1

    total = 0
    for value in latencies:
        total = total + value

    avg_latency = total / len(latencies)
    print(f"Successful pings: {len(latencies)}")
    print(f"Lost packets: {lost_packets}")
    print(f"Average latency: {avg_latency:.2f} ms")
    print(f"Minimum latency: {min(latencies)} ms")
    print(f"Maximum latency: {max(latencies)} ms")

    jitter_total = 0
    for i in range(1, len(latencies)):
        diff = abs(latencies[i] - latencies[i - 1])
        jitter_total = jitter_total + diff

    jitter = jitter_total / (len(latencies) - 1)
    print(f"Jitter: {jitter:.2f} ms")

    total_packets = len(latencies) + lost_packets
    loss_percent = (lost_packets / total_packets) * 100
    print(f"Packet loss: {loss_percent:.2f}%")