"""
Project: NEPTUNE-STRIKE | Contributors: Istiak Abir & Nusrat Jahan Orin (ICE, BAUET)
"""
from modules.coastal_surveillance import CoastalSurveillanceCore
from modules.acoustic_usv import AcousticUsvController

if __name__ == "__main__":
    surv = CoastalSurveillanceCore()
    usv = AcousticUsvController()
    print("RADAR/SAR:", surv.analyze_sar_and_oth_radar(2.4, 145.0))
    print("EEZ GUARD:", surv.check_eez_boundary(112.5, False))
    print("SONIC-WAVE:", usv.equalize_ocean_channel(0.042, 36.5))
    print("VORTEX-USV:", usv.dispatch_usv_swarm("20.85N, 91.40E"))
