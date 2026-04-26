import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def main():
    if not os.path.exists('results/lcdm_hz.csv'):
        print("Please run run_class.py for the .ini files first.")
        return
        
    df_lcdm = pd.read_csv('results/lcdm_hz.csv')
    df_opt = pd.read_csv('results/dtm_optimal_hz.csv')
    df_high = pd.read_csv('results/dtm_high_signal_hz.csv')
    
    data_path = 'data/hz_cosmic_chronometers.csv'
    if os.path.exists(data_path):
        hz_data = pd.read_csv(data_path)
    else:
        hz_data = None

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8), gridspec_kw={'height_ratios': [3, 1]}, sharex=True)
    
    # Absolute plot
    ax1.plot(df_lcdm['z'].values, df_lcdm['Hz'].values, 'k--', linewidth=2, label='ΛCDM')
    ax1.plot(df_opt['z'].values, df_opt['Hz'].values, 'b-', linewidth=2, label='DTM (Optimal)')
    ax1.plot(df_high['z'].values, df_high['Hz'].values, 'r-', linewidth=2, label='DTM (High-Signal)')
    
    if hz_data is not None:
        ax1.errorbar(hz_data['z'].values, hz_data['H'].values, yerr=hz_data['sigma'].values, fmt='ko', markersize=4, alpha=0.5, label='Cosmic Chronometers')
        
    ax1.set_ylabel(r'$H(z)$ [km/s/Mpc]')
    ax1.set_title('Expansion History Comparison')
    ax1.legend()
    ax1.grid(True, linestyle='--', alpha=0.5)
    
    # Residual plot (Fractional deviation from LCDM)
    frac_opt = (df_opt['Hz'] - df_lcdm['Hz']) / df_lcdm['Hz']
    frac_high = (df_high['Hz'] - df_lcdm['Hz']) / df_lcdm['Hz']
    
    ax2.plot(df_opt['z'].values, frac_opt.values, 'b-', linewidth=2)
    ax2.plot(df_high['z'].values, frac_high.values, 'r-', linewidth=2)
    ax2.axhline(0, color='k', linestyle='--', linewidth=2)
    
    ax2.set_xlabel(r'Redshift $z$')
    ax2.set_ylabel(r'$\Delta H / H_{\Lambda CDM}$')
    ax2.grid(True, linestyle='--', alpha=0.5)
    
    plt.tight_layout()
    plt.savefig('results/hz_comparison.png', dpi=150, bbox_inches='tight')
    print("Saved plot to results/hz_comparison.png")

if __name__ == '__main__':
    main()
