
clo="--config-name ${1} histo.binning_pt=${2}"
clo2="general.do_pileup_syst=true"


# ---------------------------------------------
# no trigger matching, run3
# ---------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_run3_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_run3_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_run3_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_run3_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_run3_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_notrig.datasets_wmunu3j_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_run3_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_run3_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_run3_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_run3_qg_${2}

#### pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_run3_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_run3_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_run3_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run3 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_run3_qg_${2}


# ---------------------------------------------
# no trigger matching, run2
# ---------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_run2_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_run2_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_run2_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_notrig.datasets_mj_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_run2_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_run2_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_notrig.datasets_wmunu3j_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_run2_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_run2_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_run2_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_run2_qg_${2}

#### pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_notrig.datasets_zmm_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_run2_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_notrig.datasets_ttbar_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_run2_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_notrig.datasets_wmunu_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_run2_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_notrig.datasets_gamma_run2 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_run2_qg_${2}

# ----------------------------------------------
# 2022 with trigger matching
# ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2022.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2022_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2022.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2022_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2022.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2022_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2022.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2022_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2022.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2022_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2022.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2022_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2022.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2022_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2022.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2022_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2022.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2022_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2022.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2022_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2022.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2022_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2022.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2022_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2022.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2022_qg_${2}


# ----------------------------------------------
# 2023 with trigger matching
# ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2023.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2023_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2023.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2023_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2023.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2023_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2023.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2023_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2023.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2023_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2023.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2023_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2023.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2023_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2023.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2023_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2023.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2023_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2023.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2023_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2023.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2023_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2023.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2023_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2023.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2023_qg_${2}


# ----------------------------------------------
# 2024 with trigger matching
# ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2024.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2024_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2024.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2024_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2024.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2024_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2024.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2024_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2024.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2024_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2024.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2024_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2024.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2024_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2024.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2024_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2024.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2024_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2024.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2024_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2024.datasets_ttbar_run3 histo.trigger=tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2024_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2024.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2024_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2024.datasets_gamma_run3 histo.trigger=tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2024_qg_${2}



# run2_triggers = {
#     # 2015 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
#     2015 : "HLT_tau25_medium1_tracktwo_resurrected",
#     # 2016 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
#     2016 : "HLT_tau25_medium1_tracktwo_resurrected",
#     # 2017 : "HLT_tau25_medium1_tracktwo_L1TAU12_resurrected",
#     2017 : "HLT_tau25_medium1_tracktwo_resurrected",
#     2018 : "HLT_tau25_medium1_tracktwoEF_resurrected",
# }

# muon_triggers = {
#     2022 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
#     2023 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH",
#     2024 : "tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1MU14FCH",
# }

# electron_triggers = {
#     2022 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
#     2023 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1TAU12IM_03dRAB_L1eEM26M",
#     2024 : "tau_trigmatch_HLT_e26_lhtight_ivarloose_tau25_mediumRNN_tracktwoMVA_probe_L1cTAU20M_03dRAB_L1eEM26M",
# }

# gamma_triggers = {
#     2022 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1EM22VHI",
#     2023 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_03dRAB_L1eEM26M",
#     2024 : "tau_trigmatch_HLT_g140_loose_tau20_mediumRNN_tracktwoMVA_probe_L1eTAU12_03dRAB_L1eEM26M",
# }

# jet_triggers = {
#     2022 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
#     2023 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100",
#     2024 : "tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1jJ160",
# }



# ----------------------------------------------
# 2015-2017 with trigger matching
# ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.20151617.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_20151617_trig_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.20151617.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_20151617_trig_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.20151617.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_20151617_trig_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.20151617.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_20151617_trig_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.20151617.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_20151617_trig_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.20151617.datasets_wmunu3j_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_20151617_trig_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.20151617.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_20151617_trig_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.20151617.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_20151617_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.20151617.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_20151617_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.20151617.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_20151617_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.20151617.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_20151617_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.20151617.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_20151617_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.20151617.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwo_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_20151617_qg_${2}

# ----------------------------------------------
# 2018 with trigger matching
# ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.2018.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_2018_trig_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2018.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_2018_trig_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.2018.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_2018_trig_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.2018.datasets_mj_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_2018_trig_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2018.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_2018_trig_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.2018.datasets_wmunu3j_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_2018_trig_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.2018.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_2018_trig_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.2018.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_2018_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.2018.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_2018_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.2018.datasets_zmm_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_2018_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.2018.datasets_ttbar_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_2018_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.2018.datasets_wmunu_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_2018_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.2018.datasets_gamma_run2 histo.trigger=HLT_tau25_medium1_tracktwoEF_resurrected general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_2018_qg_${2}


# ----------------------------------------------
# 2022-2023 with trigger matching
# ----------------------------------------------

# zmm
python n2h.py $clo general.region=zmm analysis.selection_function=zmm analysis.weight_function=zmm datasets.module=custom.datasets_trig.202223.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmm_202223_trig_qg_${2}
# ttbar
python n2h.py $clo general.region=ttbar analysis.selection_function=ttbar analysis.weight_function=ttbar datasets.module=custom.datasets_trig.202223.datasets_ttbar_run3 histo.trigger=etau202223 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbar_202223_trig_qg_${2}
# mjh
python n2h.py $clo general.region=mjh analysis.selection_function=mjh analysis.weight_function=mj datasets.module=custom.datasets_trig.202223.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjh_202223_trig_qg_${2}
# mjl
python n2h.py $clo $clo2 general.region=mjl analysis.selection_function=mjl analysis.weight_function=mj datasets.module=custom.datasets_trig.202223.datasets_mj_run3 histo.trigger=tau_trigmatch_HLT_tau20_mediumRNN_tracktwoMVA_probe_j420_pf_ftf_preselj225_03dRAB_L1J100 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/mjl_202223_trig_qg_${2}
# wmunu
python n2h.py $clo general.region=wmunu analysis.selection_function=wmunu analysis.weight_function=wmunu datasets.module=custom.datasets_trig.202223.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu_202223_trig_qg_${2}
# wmunu3j
python n2h.py $clo general.region=wmunu3j analysis.selection_function=wmunu3j analysis.weight_function=wmunu3j datasets.module=custom.datasets_trig.202223.datasets_wmunu3j_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunu3j_202223_trig_qg_${2}

# samples for testing
# zmmall
python n2h.py $clo general.region=zmmall analysis.selection_function=zmmall analysis.weight_function=zmm datasets.module=custom.datasets_trig.202223.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmmall_202223_trig_qg_${2}
# gammaall
python n2h.py $clo general.region=gammaall analysis.selection_function=gammaall analysis.weight_function=gamma datasets.module=custom.datasets_trig.202223.datasets_gamma_run3 histo.trigger=gammatau202223 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammaall_202223_qg_${2}
# gammah
python n2h.py $clo general.region=gammah analysis.selection_function=gammah analysis.weight_function=gamma datasets.module=custom.datasets_trig.202223.datasets_gamma_run3 histo.trigger=gammatau202223 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammah_202223_qg_${2}

# pileup uncertainty samples
# zmml
python n2h.py $clo $clo2 general.region=zmml analysis.selection_function=zmml analysis.weight_function=zmm datasets.module=custom.datasets_trig.202223.datasets_zmm_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/zmml_202223_qg_${2}
# ttbarl
python n2h.py $clo $clo2 general.region=ttbarl analysis.selection_function=ttbarl analysis.weight_function=ttbar datasets.module=custom.datasets_trig.202223.datasets_ttbar_run3 histo.trigger=etau202223 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/ttbarl_202223_qg_${2}
# wmunul
python n2h.py $clo $clo2 general.region=wmunul analysis.selection_function=wmunul analysis.weight_function=wmunu datasets.module=custom.datasets_trig.202223.datasets_wmunu_run3 histo.trigger=tau_trigmatch_HLT_mu24_ivarmedium_tau25_mediumRNN_tracktwoMVA_probe_03dRAB_L1MU14FCH general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/wmunul_202223_qg_${2}
# gammal
python n2h.py $clo $clo2 general.region=gammal analysis.selection_function=gammal analysis.weight_function=gamma datasets.module=custom.datasets_trig.202223.datasets_gamma_run3 histo.trigger=gammatau202223 general.run_dir=/scratch/ucjf-atlas/plesv6am/n2huff/gammal_202223_qg_${2}

