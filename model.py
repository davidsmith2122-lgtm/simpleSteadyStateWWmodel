"""Python translation of MLE Model worksheet, column C. Units match source workbook."""
import math
DEFAULTS = {3: 'Input', 4: 'Output', 5: 'Value', 7: 0.14, 8: 12, 9: 4, 10: 1, 11: 2, 16: 320, 17: 400, 19: 75, 20: 300, 22: 80, 25: 80, 27: 0.49, 28: 0.1, 29: 33.1, 30: 29.1, 34: 'Methanol', 36: 0, 40: 0.67, 41: 0.45, 43: 0.2, 44: 1.48, 57: 1.25, 58: 0.4, 61: 20, 74: 2500, 76: 4.5, 81: 157, 82: 4, 87: 'MLSS', 124: 'RAS', 142: 0.05}
LABELS = {1: 'MLE Model - Steady-State Check', 3: 'Legend', 4: 'Legend', 5: 'Parameter', 6: 'Design & Operating Parameters', 7: 'Influent', 8: 'Temp', 9: 'MLR (a recycle)', 10: 'Sludge return (s recycle)', 11: 'Oxygen in Aeration/Clarifier', 13: 'Influent COD and ISS', 14: 'COD', 15: 'COD Biodegradable', 16: 'COD - RBCOD', 17: 'COD - SBCOD', 18: 'COD Non-Biodegradable', 19: 'COD - Nonbiod - Soluble', 20: 'COD - Nonbiod - Part', 21: 'RBCOD COD fx', 22: 'ISS', 24: 'Influent TN Characteristics', 25: 'Influent TKN', 26: 'Unbiodeg sol orgN fx', 27: 'Unbiodeg sol orgN (conc.)', 28: 'Unbiodegradable VSS N content', 29: 'Soluble TKN', 30: 'Ammonia', 31: 'Org Soluble Bio', 33: 'Carbon Dosing', 34: 'Chemical ', 35: 'COD Strength', 36: 'Dose Rate', 37: 'RBCOD contribution', 39: 'OHO Growth Constants', 40: 'Biomass Yield', 41: 'Biomass Growth/COD', 42: 'Endogenous', 43: 'Proportion Residue in in bh', 44: 'COD:VSS ratio', 46: 'ANO Growth Constants', 47: 'HalfSat ', 48: 'Endog Rate', 49: 'Max.spec grwth', 51: 'Denitrification K Rates', 52: 'RBCOD', 53: 'Primary Anoxic', 54: 'Sec Anoxic', 56: 'Sludge Age (SRT)', 57: 'Safety Factor', 58: 'Unaerated fraction', 59: 'SRT Required', 60: 'SRT Required (with safety)', 61: 'SRT Selected', 63: 'OHO Carbonaceous Mass', 64: 'Active organism mass', 65: 'Endogenous residue', 66: 'Unbiodegrad Volatile', 67: 'Total VSS', 68: 'ISS_fromInf', 69: 'ISS_fromOHOs', 70: 'Total Mass', 72: 'Volume', 73: 'Define MLSS (calculate Volume)', 74: 'MLSS Target', 75: 'Reactor Volume', 76: 'Reactor Height', 77: 'Reactor Area', 78: 'Reactor Length (or width)', 80: 'Define  Volume (Calculate MLSS)', 81: 'Target Reactor Volume', 82: 'Target Reactor Height', 83: 'Reactor Area', 84: 'MLSS', 85: 'MLSS', 87: 'Define MLSS or Volume', 88: 'Selected Volume', 89: 'Selected MLSS', 91: 'Nitrification', 92: 'Ammonia Concentration', 93: 'Ammonia Concentration (alt)', 94: 'OrgN soluble nonbiodeg', 95: 'TKN in effluent', 96: 'N uptake by OHO mass', 97: 'Nitrification Capacity', 99: 'Denite Potentials', 100: 'Primary Anoxic (RBCOD)', 101: 'Primary Anoxic (SBCOD)', 102: 'Primary Anoxic Dp', 104: 'Denitrification & Effluent', 105: 'Nitrate Rturn to prim anx', 106: 'NO3 Load exceed Dp?', 107: 'if Load exceeds denite potential', 108: 'if Load does not exceed potential', 109: 'Effluent - NO3 ', 110: 'Effluent - TKN ', 111: 'Effluent - TN', 113: 'Oxygen Requirement', 114: 'OHO O2 Demand (from influent COD)', 115: 'OHO O2 Demand (from endogenous)', 116: 'Nitrifier Demand', 117: 'Denitrification credit', 118: 'Oxygen Required (OTR_required_actual)', 120: 'Sludge Production', 121: 'Selected Bioreactor Volume', 122: 'Sludge Mass Flow', 123: 'Multiplier - Concentration RAS / MLSS', 124: 'WAS Method', 126: 'If WAS = Mixed Liquor', 127: 'Sludge Volume', 128: 'Sludge Concentration (MLSS)', 129: 'Sludge Concentration (%)', 131: 'If WAS = from RAS', 132: 'Sludge Volume', 133: 'Sludge Concentration (RAS)', 134: 'Sludge Concentration (%)', 136: 'Selected WAS Method', 137: 'Sludge Volume', 138: 'Sludge Concentration (RAS)', 139: 'Sludge Concentration (%)', 141: 'Thickener', 142: 'Assumed Thickened Sludge Concentration', 143: 'Thickened Sludge Volume'}
INPUT_ROWS = [7, 8, 9, 10, 11, 16, 17, 19, 20, 22, 25, 27, 28, 29, 30, 34, 36, 40, 41, 43, 44, 57, 58, 61, 74, 76, 81, 82, 124, 142]
SECTIONS = {7:'Design & operation',16:'Influent COD & solids',25:'Influent nitrogen',34:'Carbon dosing',40:'OHO kinetics',57:'SRT',74:'Reactor sizing',124:'Sludge handling'}
def calculate(overrides=None):
    c = dict(DEFAULTS)
    if overrides: c.update({int(k):v for k,v in overrides.items()})
    def v(r): return c[r]
    def put(r,x):
        if isinstance(x,(int,float)) and not math.isfinite(x): raise ValueError(f'Invalid result at C{r}')
        c[r]=x
    try:
        put(14,v(16)+v(17)+v(19)+v(20));put(15,v(16)+v(17));put(21,v(16)/v(14))
        put(31,v(29)-v(30)-v(27));put(35,{'Methanol':1.2,'Liquid Sucrose':0.98}.get(v(34),0))
        put(37,v(36)*v(35)/v(7));put(42,0.24*1.029**(v(8)-20))
        put(47,1.123**(v(8)-20));put(48,0.04*1.029**(v(8)-20));put(49,0.45*1.123**(v(8)-20))
        put(52,0.72*1.2**(v(8)-20));put(53,0.101*1.08**(v(8)-20));put(54,0.072*1.08**(v(8)-20))
        put(59,1/((1-v(58))*v(49)-v(48)));put(60,1/((1-v(58))*v(49)/v(57)-v(48)))
        put(64,(v(15)+v(37))*v(7)*v(41)*v(61)/(1+v(42)*v(61)))
        put(65,v(43)*v(42)*v(64)*v(61));put(66,v(20)*v(7)/v(44)*v(61))
        put(67,sum(v(r) for r in (64,65,66)));put(68,v(22)*v(7)*v(61));put(69,0.15*v(64))
        put(70,sum(v(r) for r in (67,68,69)))
        put(75,v(70)*1000/v(74));put(77,v(75)/v(76));put(78,math.sqrt(v(77)))
        put(83,v(81)/v(82));put(84,v(70)/v(81));put(85,v(84)*1000)
        put(88,v(75) if v(87)=='MLSS' else v(81));put(89,v(74) if v(87)=='MLSS' else v(85))
        put(92,v(47)*(v(48)+1/v(61))/(v(49)*(1-v(58))-(v(48)+1/v(61))))
        put(93,v(47)/(v(57)-1));put(94,v(27));put(95,v(92)+v(94))
        put(96,v(28)*v(67)/v(61)/v(7));put(97,v(25)-v(96)-v(95))
        put(100,v(14)*v(21)*(1-v(40))/2.86);put(101,v(53)*v(58)*v(64)/v(7));put(102,v(100)+v(101))
        put(105,(v(97)/(v(9)+v(10)+1)+v(11)/2.86)*(v(9)+v(10)))
        put(106,'YES' if v(105)>v(102) else 'NO')
        put(107,v(97)+(v(9)+v(10))*v(11)/2.86-v(102));put(108,v(97)/(v(9)+v(10)+1))
        put(109,v(107) if v(106)=='YES' else v(108));put(110,v(95));put(111,v(109)+v(110))
        put(114,v(15)*(1-v(40))*v(7));put(115,v(64)*v(42)*(1-v(43))*v(44))
        put(116,4.57*v(97)*v(7));put(117,-(v(97)-v(109))*2.86*v(7));put(118,sum(v(r) for r in (114,115,116,117)))
        put(121,v(88));put(122,v(70)/v(61));put(123,(1+v(10))/v(10))
        put(127,v(121)/v(61));put(128,v(122)*1000/v(127));put(129,v(128)/1e6)
        put(133,v(128)*v(123));put(132,v(122)*1000/v(133));put(134,v(133)/1e6)
        for dest,ras,ml in ((137,132,127),(138,133,128),(139,134,129)):
            put(dest,v(ras) if v(124)=='RAS' else v(ml))
        put(143,v(122)/v(142)/1000)
    except (ZeroDivisionError,OverflowError,ValueError) as exc:
        raise ValueError(f'Calculation failed: {exc}. Check inputs and denominators.') from exc
    return c
