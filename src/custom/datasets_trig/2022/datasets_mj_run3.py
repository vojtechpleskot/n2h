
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

    "Data"    : [   'user.nifomin.ffmjtau_p7019v2.data22_13p6TeV.periodAllYear.physics_Main.PHYS.grp22_v01_p7019.ffmjtau_p7019v2_FT'],

    "RealTau" : [   'user.ilongari.mc23_13p6TeV.522024.aMCPy8EG_NNPDF30NLO_A14N23LO_ttee_run3.deriv.DAOD_PHYS.e8558_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.522028.aMCPy8EG_NNPDF30NLO_A14N23LO_ttmumu_run3.deriv.DAOD_PHYS.e8558_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.522032.aMCPy8EG_NNPDF30NLO_A14N23LO_tttautau_run3.deriv.DAOD_PHYS.e8558_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.522036.aMCPy8EG_NNPDF30NLO_A14N23LO_ttZqq_run3.deriv.DAOD_PHYS.e8558_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.522040.aMCPy8EG_NNPDF30NLO_A14N23LO_ttZnunu_run3.deriv.DAOD_PHYS.e8558_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601229.PhPy8EG_A14_ttbar_hdamp258p75_SingleLep.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601230.PhPy8EG_A14_ttbar_hdamp258p75_dil.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601237.PhPy8EG_A14_ttbar_hdamp258p75_allhad.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601348.PhPy8EG_tb_lep_antitop.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601349.PhPy8EG_tb_lep_top.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601349.PhPy8EG_tb_lep_top.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v01_FT',
    'user.ilongari.mc23_13p6TeV.601350.PhPy8EG_tqb_lep_antitop.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601351.PhPy8EG_tqb_lep_top.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601352.PhPy8EG_tW_dyn_DR_incl_antitop.deriv.DAOD_PHYS.e8551_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601355.PhPy8EG_tW_dyn_DR_incl_top.deriv.DAOD_PHYS.e8551_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700770.Sh_2214_eegamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700771.Sh_2214_mumugamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700772.Sh_2214_tautaugamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700773.Sh_2214_enugamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700774.Sh_2214_munugamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700775.Sh_2214_taunugamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700776.Sh_2214_nunugamma.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700777.Sh_2214_Wenu_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700778.Sh_2214_Wenu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700779.Sh_2214_Wenu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700780.Sh_2214_Wmunu_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700781.Sh_2214_Wmunu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700782.Sh_2214_Wmunu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700783.Sh_2214_Wtaunu_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700784.Sh_2214_Wtaunu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700785.Sh_2214_Wtaunu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700786.Sh_2214_Zee_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700787.Sh_2214_Zee_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700788.Sh_2214_Zee_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700790.Sh_2214_Zmumu_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700791.Sh_2214_Zmumu_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700792.Sh_2214_Ztautau_maxHTpTV2_BFilter.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700793.Sh_2214_Ztautau_maxHTpTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700794.Sh_2214_Ztautau_maxHTpTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700795.Sh_2214_Znunu_pTV2_BFilter.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700796.Sh_2214_Znunu_pTV2_CFilterBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700797.Sh_2214_Znunu_pTV2_CVetoBVeto.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700972.Sh_2214_Zmm2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8549_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700972.Sh_2214_Zmm2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8549_s4162_r14622_p7017_gta238.v01_FT',
    'user.ilongari.mc23_13p6TeV.700981.Sh_22_Zee2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8549_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700982.Sh_22_Ztt2jets_Min_N_TChannel.deriv.DAOD_PHYS.e8549_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700995.Sh_2214_ttW_0Lfilter.deriv.DAOD_PHYS.e8532_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700996.Sh_2214_ttW_1Lfilter.deriv.DAOD_PHYS.e8532_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.700997.Sh_2214_ttW_2Lfilter.deriv.DAOD_PHYS.e8532_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701000.Sh_2214_lllljj.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701005.Sh_2214_lllvjj.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701010.Sh_2214_llvvjj_os.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701015.Sh_2214_llvvjj_ss.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701020.Sh_2214_lllljj_Int.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701025.Sh_2214_lllvjj_Int.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701030.Sh_2214_llvvjj_os_Int.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701035.Sh_2214_llvvjj_ss_Int.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701040.Sh_llll.deriv.DAOD_PHYS.e8582_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701045.Sh_lllv.deriv.DAOD_PHYS.e8582_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701050.Sh_llvv_os.deriv.DAOD_PHYS.e8582_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701055.Sh_2214_llvv_ss.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701060.Sh_lvvv.deriv.DAOD_PHYS.e8582_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701065.Sh_vvvv.deriv.DAOD_PHYS.e8582_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701085.Sh_2214_ZqqZll.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701090.Sh_2214_ZbbZll.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701095.Sh_2214_ZqqZvv.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701100.Sh_2214_ZbbZvv.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701105.Sh_2214_WqqZll.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701110.Sh_2214_WqqZvv.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701115.Sh_2214_WlvZqq.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701120.Sh_2214_WlvZbb.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701125.Sh_2214_WlvWqq.deriv.DAOD_PHYS.e8543_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701235.Sh_22_WWW_3l3v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701236.Sh_22_WWZ_4l2v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701237.Sh_22_WWZ_2l4v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701238.Sh_22_WZZ_5l1v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701239.Sh_22_WZZ_3l3v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701240.Sh_22_ZZZ_6l0v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701241.Sh_22_ZZZ_4l2v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701242.Sh_22_ZZZ_2l4v_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701243.Sh_22_WpWpWm_lvlvjj_ss_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701244.Sh_22_WpWmWm_lvlvjj_ss_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701245.Sh_22_WpWpWm_lvlvjj_os_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.701246.Sh_22_WpWmWm_lvlvjj_os_EW6.deriv.DAOD_PHYS.e8585_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801165.Py8EG_A14NNPDF23LO_jj_JZ0.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801166.Py8EG_A14NNPDF23LO_jj_JZ1.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801167.Py8EG_A14NNPDF23LO_jj_JZ2.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801168.Py8EG_A14NNPDF23LO_jj_JZ3.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801169.Py8EG_A14NNPDF23LO_jj_JZ4.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801170.Py8EG_A14NNPDF23LO_jj_JZ5.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801171.Py8EG_A14NNPDF23LO_jj_JZ6.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801172.Py8EG_A14NNPDF23LO_jj_JZ7.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801173.Py8EG_A14NNPDF23LO_jj_JZ8.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.801174.Py8EG_A14NNPDF23LO_jj_JZ9incl.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT'],

    "FakeTau" : [   'user.ilongari.mc23_13p6TeV.601700.PhPy8EG_dijet_JZ1.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601701.PhPy8EG_dijet_JZ2.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601702.PhPy8EG_dijet_JZ3.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601703.PhPy8EG_dijet_JZ4.deriv.DAOD_PHYS.e8514_s4162_r15540_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601704.PhPy8EG_dijet_JZ5.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601705.PhPy8EG_dijet_JZ6.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601706.PhPy8EG_dijet_JZ7.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT',
    'user.ilongari.mc23_13p6TeV.601707.PhPy8EG_dijet_JZ8incl.deriv.DAOD_PHYS.e8514_s4162_r14622_p7017_gta238.v00_FT'],

}
