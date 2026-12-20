"""
Project: NEPTUNE-STRIKE (Autonomous Coastal Radar, Satellite EEZ & USV Patrol System)
Modules 1, 7, 13 & 12: Unified C4I, Satellite SAR Detection, OTH Coastal Radar & EEZ Guard
Lead Developer: Istiak Abir
Research Support, Ideation & Information Gathering: Nusrat Jahan Orin
Department: Information and Communication Engineering (ICE), BAUET
"""

import numpy as np

class CoastalSurveillanceCore:
    def analyze_sar_and_oth_radar(self, radar_cross_section_dbsm, distance_nm):
        """মডিউল ৭ ও ১৩: স্যাটেলাইট SAR ও OTH রাডার দিয়ে স্টিলথ জাহাজ শনাক্ত করে"""
        if radar_cross_section_dbsm < 5.0 and distance_nm <= 180.0:
            return {"status": "STEALTH VESSEL DETECTED", "range_nm": distance_nm, "threat_level": "HIGH"}
        return {"status": "STANDARD SURFACE VESSEL", "range_nm": distance_nm, "threat_level": "LOW"}

    def check_eez_boundary(self, vessel_nm_from_coast, authorized=False):
        """মডিউল ১২: ২০০ নটিক্যাল মাইল EEZ সীমানার ভেতরে অনুপ্রবেশ যাচাই করে"""
        if vessel_nm_from_coast <= 200.0 and not authorized:
            return f"EEZ INTRUSION ALERT: Unauthorized vessel at {vessel_nm_from_coast} NM inside Bay of Bengal EEZ!"
        return "EEZ PERIMETER SECURE"

if __name__ == "__main__":
    core = CoastalSurveillanceCore()
    print(core.analyze_sar_and_oth_radar(2.4, 145.0))
    print(core.check_eez_boundary(112.5, authorized=False))
