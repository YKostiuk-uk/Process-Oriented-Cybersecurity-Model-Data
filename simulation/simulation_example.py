import random
import simpy
import json
import pandas as pd

RANDOM_SEED = 42

def generate_events(env, lambda_rate, bp_list, out_events, duration=60):
    random.seed(RANDOM_SEED)
    while env.now < duration:
        # Exponential inter-arrival time
        dt = random.expovariate(lambda_rate)
        yield env.timeout(dt)
        bp = random.choice(bp_list)
        event_type = random.choice(["LOGIN_SUCCESS", "LOGIN_FAIL", "FILE_ACCESS", "NET_CONN", "PRIV_ESC"])
        severity = random.choice(["low", "medium", "high"])
        out_events.append({
            "time": env.now,
            "business_process": bp,
            "event_type": event_type,
            "severity": severity,
        })

def run_simulation(lambda_rate=0.5, duration=60):
    env = simpy.Environment()
    events = []
    env.process(generate_events(env, lambda_rate, ["BP1", "BP2", "BP3"], events, duration=duration))
    env.run()
    return pd.DataFrame(events)

def main():
    df = run_simulation(lambda_rate=0.5, duration=60)
    print("Generated events:")
    print(df.head())
    print("\nTotal events:", len(df))

if __name__ == "__main__":
    main()
