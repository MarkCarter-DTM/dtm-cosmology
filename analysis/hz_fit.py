import os
import numpy as np
import pandas as pd
from classy import Class

def compute_chi2(hz_data, cosmo_params):
    cosmo = Class()
    cosmo.set(cosmo_params)
    cosmo.compute()
    
    c_kms = 299792.458
    chi2 = 0.0
    
    for _, row in hz_data.iterrows():
        z = row['z']
        H_obs = row['H']
        sigma = row['sigma']
        
        H_model = cosmo.Hubble(z) * c_kms
        chi2 += ((H_obs - H_model) / sigma) ** 2
        
    cosmo.struct_cleanup()
    cosmo.empty()
    return chi2

def load_ini(filepath):
    params = {}
    with open(filepath, 'r') as f:
        for line in f:
            if '=' in line and not line.strip().startswith('#'):
                k, v = line.split('=', 1)
                params[k.strip()] = v.strip()
    return params

def main():
    data_path = 'data/hz_cosmic_chronometers.csv'
    if not os.path.exists(data_path):
        print(f"Data file not found at {data_path}")
        return
        
    hz_data = pd.read_csv(data_path)
    print(f"Loaded {len(hz_data)} Cosmic Chronometer data points.")
    
    configs = [
        ('ΛCDM', 'configs/lcdm.ini'),
        ('DTM Optimal', 'configs/dtm_optimal.ini'),
        ('DTM High-Signal', 'configs/dtm_high_signal.ini')
    ]
    
    print("\n--- Computing χ² Values ---")
    for name, config_path in configs:
        if os.path.exists(config_path):
            params = load_ini(config_path)
            chi2 = compute_chi2(hz_data, params)
            dof = len(hz_data)
            print(f"{name:16s} : χ² = {chi2:.2f} (χ²/dof = {chi2/dof:.2f})")
        else:
            print(f"Missing config: {config_path}")

if __name__ == '__main__':
    main()
