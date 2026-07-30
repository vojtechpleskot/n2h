
from glob import glob
import uproot
from typing import List

main_dir = "/scratch/ucjf-atlas/plesv6am/ftf/"

def get_sum_of_weights_before_skimming(file: str) -> float:
    output = 0.
    with uproot.open(file) as f:
        h_metadata = f['h_metadata']
        output = h_metadata.values()[7]
    return output


def get_files(main_dir: str, ds_list: List[str]) -> dict[str, List[str]]:
    files = {}
    for ds in ds_list:
        files[ds] = glob(f"{main_dir}/{ds}/*.root*")
    return files


lumi = {   'r13144': 44630.6,
    'r13145': 58791.6,
    'r13167': 36646.74,
    'r14622': 26328.8,
    'r14799': 25204.3,
    'r14859': 36646.74,
    'r14860': 44630.6,
    'r14861': 58791.6,
    'r15224': 25204.3,
    'r15530': 25204.3,
    'r15540': 26328.8,
    'r16083': 109400.0}

samples = {

    "Data"    : [   'user.nifomin.ffmjtau_p7018v3.data18_13TeV.periodAllYear.physics_Main.PHYS.grp18_v01_p7018.ffmjtau_p7018v3_FT'],

    "RealTau" : [   'user.ilongari.mc20_13TeV.364700.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ0WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364701.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ1WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364702.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ2WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364703.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ3WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364704.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ4WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364705.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ5WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364706.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ6WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364707.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ7WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364708.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ8WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364709.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ9WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364710.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ10WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364711.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ11WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.364712.Pythia8EvtGen_A14NNPDF23LO_jetjet_JZ12WithSW.deriv.DAOD_PHYS.e7142_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.410470.PhPy8EG_A14_ttbar_hdamp258p75_nonallhad.deriv.DAOD_PHYS.e6337_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.410471.PhPy8EG_A14_ttbar_hdamp258p75_allhad.deriv.DAOD_PHYS.e6337_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.410644.PowhegPythia8EvtGen_A14_singletop_schan_lept_top.deriv.DAOD_PHYS.e6527_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.410645.PowhegPythia8EvtGen_A14_singletop_schan_lept_antitop.deriv.DAOD_PHYS.e6527_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.410658.PhPy8EG_A14_tchan_BW50_lept_top.deriv.DAOD_PHYS.e6671_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.410659.PhPy8EG_A14_tchan_BW50_lept_antitop.deriv.DAOD_PHYS.e6671_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.504330.aMCPy8EG_NNPDF30NLO_A14N23LO_ttee.deriv.DAOD_PHYS.e8255_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.504334.aMCPy8EG_NNPDF30NLO_A14N23LO_ttmumu.deriv.DAOD_PHYS.e8255_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.504338.aMCPy8EG_NNPDF30NLO_A14N23LO_ttZqq.deriv.DAOD_PHYS.e8255_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.504342.aMCPy8EG_NNPDF30NLO_A14N23LO_tttautau.deriv.DAOD_PHYS.e8255_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.504346.aMCPy8EG_NNPDF30NLO_A14N23LO_ttZnunu.deriv.DAOD_PHYS.e8255_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600027.PhPy8EG_A14_tchan_BW50_had_top.deriv.DAOD_PHYS.e8041_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600028.PhPy8EG_A14_tchan_BW50_had_antitop.deriv.DAOD_PHYS.e8041_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.601352.PhPy8EG_tW_dyn_DR_incl_antitop.deriv.DAOD_PHYS.e8547_s4231_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.601355.PhPy8EG_tW_dyn_DR_incl_top.deriv.DAOD_PHYS.e8547_s4231_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700320.Sh_2211_Zee_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700321.Sh_2211_Zee_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700322.Sh_2211_Zee_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700323.Sh_2211_Zmumu_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700324.Sh_2211_Zmumu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700325.Sh_2211_Zmumu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700335.Sh_2211_Znunu_pTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700336.Sh_2211_Znunu_pTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700337.Sh_2211_Znunu_pTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700338.Sh_2211_Wenu_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700339.Sh_2211_Wenu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700340.Sh_2211_Wenu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700341.Sh_2211_Wmunu_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700342.Sh_2211_Wmunu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700343.Sh_2211_Wmunu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700344.Sh_2211_Wtaunu_L_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700345.Sh_2211_Wtaunu_L_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700346.Sh_2211_Wtaunu_L_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700347.Sh_2211_Wtaunu_H_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700348.Sh_2211_Wtaunu_H_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700349.Sh_2211_Wtaunu_H_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700358.Sh_2211_Zee2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700359.Sh_2211_Zmm2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700360.Sh_2211_Ztt2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700361.Sh_2211_Znunu2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700362.Sh_2211_Wenu2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700363.Sh_2211_Wmunu2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700364.Sh_2211_Wtaunu2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8357_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700770.Sh_2214_eegamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700771.Sh_2214_mumugamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700772.Sh_2214_tautaugamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700773.Sh_2214_enugamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700774.Sh_2214_munugamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700775.Sh_2214_taunugamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700776.Sh_2214_nunugamma.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700792.Sh_2214_Ztautau_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8527_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700793.Sh_2214_Ztautau_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8527_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.700794.Sh_2214_Ztautau_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8527_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701000.Sh_2214_lllljj.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701005.Sh_2214_lllvjj.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701010.Sh_2214_llvvjj_os.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701015.Sh_2214_llvvjj_ss.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701020.Sh_2214_lllljj_Int.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701025.Sh_2214_lllvjj_Int.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701030.Sh_2214_llvvjj_os_Int.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701035.Sh_2214_llvvjj_ss_Int.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701055.Sh_2214_llvv_ss.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701085.Sh_2214_ZqqZll.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701090.Sh_2214_ZbbZll.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701095.Sh_2214_ZqqZvv.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701100.Sh_2214_ZbbZvv.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701105.Sh_2214_WqqZll.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701110.Sh_2214_WqqZvv.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701115.Sh_2214_WlvZqq.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701120.Sh_2214_WlvZbb.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701125.Sh_2214_WlvWqq.deriv.DAOD_PHYS.e8547_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701235.Sh_22_WWW_3l3v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701236.Sh_22_WWZ_4l2v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701237.Sh_22_WWZ_2l4v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701238.Sh_22_WZZ_5l1v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701239.Sh_22_WZZ_3l3v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701240.Sh_22_ZZZ_6l0v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701241.Sh_22_ZZZ_4l2v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701242.Sh_22_ZZZ_2l4v_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701243.Sh_22_WpWpWm_lvlvjj_ss_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701244.Sh_22_WpWmWm_lvlvjj_ss_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701245.Sh_22_WpWpWm_lvlvjj_os_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701246.Sh_22_WpWmWm_lvlvjj_os_EW6.deriv.DAOD_PHYS.e8582_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701260.Sh_ttW_0LxAODFilt.deriv.DAOD_PHYS.e8577_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701261.Sh_ttW_1LxAODFilt.deriv.DAOD_PHYS.e8577_s3797_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.701262.Sh_ttW_2LxAODFilt.deriv.DAOD_PHYS.e8577_s3797_r13145_p7018_gta238.v00_FT'],

    "FakeTau" : [   'user.ilongari.mc20_13TeV.600624.PhPy8EG_jj_JZ1.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600625.PhPy8EG_jj_JZ2.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600626.PhPy8EG_jj_JZ3.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600627.PhPy8EG_jj_JZ4.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600628.PhPy8EG_jj_JZ5.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600629.PhPy8EG_jj_JZ6.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600630.PhPy8EG_jj_JZ7.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT',
    'user.ilongari.mc20_13TeV.600631.PhPy8EG_jj_JZ8incl.deriv.DAOD_PHYS.e8351_s3681_r13145_p7018_gta238.v00_FT'],

}
