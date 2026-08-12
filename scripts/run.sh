
# PURPOSE:
# --------------------------------

# Main script to run the n2huff analysis for all regions, data-taking periods, and with/without trigger matching.
# The script takes two arguments: the config file name and the binning_pt value.

# HOW TO RUN:
# ------------------------------

# source scripts/run.sh config fine      # produces qg score    spectra with fine   pt binning
# source scripts/run.sh config coarse    # produces qg score    spectra with coarse pt binning
# source scripts/run.sh config_tw fine   # produces track width spectra with fine   pt binning
# source scripts/run.sh config_tw coarse # produces track width spectra with coarse pt binning
#
# Note: before running this, make sure the output directories contain "qg" or "tw" in their names, depending on the variable you want to produce.

# HISTOGRAM MERGING:
# ------------------------------

# After all the jobs have finished, the resulting histograms can be merged by rerunning the same command, e.g.
# source scripts/run.sh config fine

# However, this would take a long time, as the merging would be done sequentially.
# Instead, you can use the following script to merge the histograms in parallel:
# python scripts/merge_histograms_in_slurm.py --run-script=scripts/run.sh --config=config    --binning=fine
# python scripts/merge_histograms_in_slurm.py --run-script=scripts/run.sh --config=config    --binning=coarse
# python scripts/merge_histograms_in_slurm.py --run-script=scripts/run.sh --config=config_tw --binning=fine
# python scripts/merge_histograms_in_slurm.py --run-script=scripts/run.sh --config=config_tw --binning=coarse

# INPUTS FILES COPYING:
# ------------------------------

# When the merging is done, the input files for the UFF need to be copied to a directory structure (similar to the one) required by the ufftools package. This can be done by running the following script:

# python scripts/copy_uff_inputs.py /scratch/ucjf-atlas/plesv6am/n2huff/ --variable=qg --binning=fine
# python scripts/copy_uff_inputs.py /scratch/ucjf-atlas/plesv6am/n2huff/ --variable=qg --binning=coarse
# python scripts/copy_uff_inputs.py /scratch/ucjf-atlas/plesv6am/n2huff/ --variable=tw --binning=fine
# python scripts/copy_uff_inputs.py /scratch/ucjf-atlas/plesv6am/n2huff/ --variable=tw --binning=coarse

clo="--config-name ${1} histo.binning_pt=${2}"
clo2="general.do_pileup_syst=true"


# # ---------------------------------------------
# # no trigger matching, run3
# # ---------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_run3_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_run3_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_run3_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_run3_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_run3_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_notrig.datasets_wmunu3j_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_run3_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_run3_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_run3_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_run3_qg_${2}

# #### pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_run3_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_run3_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_run3_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_run3_qg_${2}


# # ---------------------------------------------
# # no trigger matching, run2
# # ---------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_run2_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_run2_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_run2_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_run2_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_run2_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_notrig.datasets_wmunu3j_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_run2_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_run2_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_run2_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_run2_qg_${2}

# #### pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_run2_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_run2_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_run2_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_run2_qg_${2}

# # ----------------------------------------------
# # 2022 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2022.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2022_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2022.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2022_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2022.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2022_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2022.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2022_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2022.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2022_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2022.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2022_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2022.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2022_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2022.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2022_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2022.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2022_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2022.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2022_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2022.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2022_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2022.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2022_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2022.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2022_trig_qg_${2}


# # ----------------------------------------------
# # 2023 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2023.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2023_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2023.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2023_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2023.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2023_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2023.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2023_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2023.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2023_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2023.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2023_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2023.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2023_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2023.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2023_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2023.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2023_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2023.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2023_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2023.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2023_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2023.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2023_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2023.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2023_trig_qg_${2}


# # ----------------------------------------------
# # 2024 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2024.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2024_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2024.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2024_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2024.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2024_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2024.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2024_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2024.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2024_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2024.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2024_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2024.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2024_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2024.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2024_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2024.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2024_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2024.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2024_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2024.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2024_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2024.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2024_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2024.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2024_trig_qg_${2}



# # run2_triggers = {
# #     # 2015 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
# #     2015 : "HLT_tau25_medium1_tracktwo_resurrected",
# #     # 2016 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
# #     2016 : "HLT_tau25_medium1_tracktwo_resurrected",
# #     # 2017 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
# #     2017 : "HLT_tau25_medium1_tracktwo_resurrected",
# #     2018 : "HLT_tau25_medium1_tracktwoEF_resurrected",
# # }

# # muon_triggers = {
# #     2022 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
# #     2023 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
# #     2024 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH",
# # }

# # electron_triggers = {
# #     2022 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
# #     2023 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M",
# #     2024 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M",
# # }

# # gamma_triggers = {
# #     2022 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
# #     2023 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M",
# #     2024 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M",
# # }

# # jet_triggers = {
# #     2022 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
# #     2023 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
# #     2024 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160",
# # }



# # ----------------------------------------------
# # 2015-2017 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.20151617.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_20151617_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.20151617.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_20151617_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.20151617.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_20151617_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.20151617.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_20151617_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.20151617.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_20151617_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.20151617.datasets_wmunu3j_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_20151617_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.20151617.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_20151617_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.20151617.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_20151617_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.20151617.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_20151617_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.20151617.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_20151617_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.20151617.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_20151617_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.20151617.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_20151617_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.20151617.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_20151617_trig_qg_${2}

# # ----------------------------------------------
# # 2018 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2018.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2018_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2018.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2018_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2018.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2018_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2018.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2018_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2018.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2018_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2018.datasets_wmunu3j_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2018_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2018.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2018_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2018.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2018_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2018.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2018_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2018.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2018_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2018.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2018_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2018.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2018_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2018.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2018_trig_qg_${2}


# # ----------------------------------------------
# # 2015-2018 with trigger matching
# # ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2015161718.datasets_zmm_run2 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2015161718_trig_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2015161718.datasets_ttbar_run2 histo.trigger=etau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2015161718_trig_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2015161718.datasets_mj_run2 histo.trigger=jettau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2015161718_trig_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2015161718.datasets_mj_run2 histo.trigger=jettau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2015161718_trig_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2015161718.datasets_wmunu_run2 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2015161718_trig_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2015161718.datasets_wmunu3j_run2 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2015161718_trig_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2015161718.datasets_zmm_run2 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2015161718_trig_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2015161718.datasets_gamma_run2 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2015161718_trig_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2015161718.datasets_gamma_run2 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2015161718_trig_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2015161718.datasets_zmm_run2 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2015161718_trig_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2015161718.datasets_ttbar_run2 histo.trigger=etau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2015161718_trig_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2015161718.datasets_wmunu_run2 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2015161718_trig_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2015161718.datasets_gamma_run2 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2015161718_trig_qg_${2}


# # ----------------------------------------------
# # 2022-2023 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.202223.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_202223_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.202223.datasets_ttbar_run3 histo.trigger=etau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_202223_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.202223.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_202223_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.202223.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_202223_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.202223.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_202223_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.202223.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_202223_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.202223.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_202223_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.202223.datasets_gamma_run3 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_202223_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.202223.datasets_gamma_run3 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_202223_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.202223.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_202223_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.202223.datasets_ttbar_run3 histo.trigger=etau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_202223_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.202223.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_202223_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.202223.datasets_gamma_run3 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_202223_trig_qg_${2}


# # ----------------------------------------------
# # 2022-2024 with trigger matching
# # ----------------------------------------------

# # zmm
# python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.20222324.datasets_zmm_run3 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_20222324_trig_qg_${2}
# # ttbar
# python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.20222324.datasets_ttbar_run3 histo.trigger=etau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_20222324_trig_qg_${2}
# # mjh
# python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.20222324.datasets_mj_run3 histo.trigger=jettau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_20222324_trig_qg_${2}
# # mjl
# python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.20222324.datasets_mj_run3 histo.trigger=jettau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_20222324_trig_qg_${2}
# # wmunu
# python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.20222324.datasets_wmunu_run3 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_20222324_trig_qg_${2}
# # wmunu3j
# python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.20222324.datasets_wmunu3j_run3 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_20222324_trig_qg_${2}

# # samples for testing
# # zmmall
# python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.20222324.datasets_zmm_run3 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_20222324_trig_qg_${2}
# # gammaall
# python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.20222324.datasets_gamma_run3 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_20222324_trig_qg_${2}
# # gammah
# python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.20222324.datasets_gamma_run3 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_20222324_trig_qg_${2}

# # pileup uncertainty samples
# # zmml
# python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.20222324.datasets_zmm_run3 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_20222324_trig_qg_${2}
# # ttbarl
# python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.20222324.datasets_ttbar_run3 histo.trigger=etau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_20222324_trig_qg_${2}
# # wmunul
# python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.20222324.datasets_wmunu_run3 histo.trigger=mutau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_20222324_trig_qg_${2}
# # gammal
# python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.20222324.datasets_gamma_run3 histo.trigger=gammatau general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_20222324_trig_qg_${2}
