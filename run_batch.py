import os
import numpy as np

def calc_Correlated_SNR(snr_tot, snr_uncorr):
    snr_corr = ((1/snr_tot**2) - (1/snr_uncorr**2))**(-1/2)
    return snr_corr

def calc_GP_Amplitude(snr_corr):
    amp = 0.2784165314648828 * 10 / snr_corr  ### .278 and 10 are a pre-calculated amplitude/SNR pair for SNR calc at 1 um
    return amp

### parameters ### 
snr = np.sqrt(800) # white noise SNR
length = '5nm'
length_float = (5e-3)**2



snrs = [np.sqrt(50), np.sqrt(200), 20]
for snr_tot in snrs:
    snr_corr = calc_Correlated_SNR(snr_tot, snr)
    gp_amp = calc_GP_Amplitude(snr_corr)
    for iteration in range (1,5):
        fr = open('rfast_inputs.scr', 'r+')
        lines = fr.readlines()
        
        for i, line in enumerate(lines):
            if line.startswith('snr0'):
                lines[i] = "snr0  = "+str(snr)+"  \n"
            
            elif line.startswith('dirout'):
                lines[i] = "dirout  = outputs_correlated_053025/snr_uncorr_{:.2f}".format(snr)+"_snr_tot_{:.2f}".format(snr_tot)+"_length_"+length+"/"+str(iteration)+"   \n"
            
            elif line.startswith('sigmarho'):
                lines[i] = "sigmarho    = " + str(length_float)+ "    \n"   

            elif line.startswith('arho'):
                lines[i] = "arho    = " + str(gp_amp)+ "    \n"   

        fr.close()

        with open('rfast_inputs.scr', 'w') as file:
            file.writelines(lines)
        
        os.system("sh run.sh")

    