import numpy as np
from pathlib import Path
from rbyrct_common import target_centered_candidates, ray_metrics, TARGET_CENTER_MM, save_json
def main():
    rng=np.random.default_rng(7); rows=target_centered_candidates(); chosen=[r for r in rows if r["hit"]][:32]
    sigmas=[0,0.25,0.5,1.0,2.0]; out=[]
    for sgm in sigmas:
        rates=[]
        for _ in range(200):
            c=TARGET_CENTER_MM+rng.normal(0,sgm,3)
            rates.append(np.mean([ray_metrics(r["source"],r["detector"],center=c)["hit"] for r in chosen]))
        out.append({"sigma_mm":sgm,"mean_hit_fraction":float(np.mean(rates))})
    save_json(Path("outputs")/"uncertainty_sweep.json",out); print(out)
if __name__=="__main__": main()
