import sys
import numpy as np
import pandas as pd
from classy import Class

def main():
    if len(sys.argv) < 2:
        print("Usage: python run_class.py <path_to_ini>")
        sys.exit(1)
        
    config_file = sys.argv[1]
    
    print(f"Running CLASS with config: {config_file}")
    
    cosmo = Class()
    cosmo.set({'output': 'tCl, mPk', 'l_max_scalars': 2500, 'P_k_max_1/Mpc': 10.0})
    
    # Simple parser for .ini files
    with open(config_file, 'r') as f:
        for line in f:
            if '=' in line and not line.strip().startswith('#'):
                k, v = line.split('=', 1)
                cosmo.set({k.strip(): v.strip()})
                
    try:
        cosmo.compute()
    except Exception as e:
        print(f"CLASS computation failed: {e}")
        sys.exit(1)
        
    z_array = np.linspace(0, 2.5, 100)
    c_kms = 299792.458
    hz_array = np.array([cosmo.Hubble(z) * c_kms for z in z_array])
    
    out_name = config_file.split('/')[-1].replace('.ini', '_hz.csv')
    out_path = f"results/{out_name}"
    
    df = pd.DataFrame({'z': z_array, 'Hz': hz_array})
    df.to_csv(out_path, index=False)
    
    print(f"Saved expansion history to: {out_path}")

if __name__ == '__main__':
    main()
