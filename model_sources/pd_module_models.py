"""Derived placement-review models for the shared bare-photodiode module.

Run with a build123d-capable CAD_PYTHON. The native KiCad footprints own land
patterns; this file owns only the proposed model trimming / proxy geometry.
No actual component is cut, operated or measured by running this script.
"""
from pathlib import Path
import hashlib,json
from build123d import import_step,export_step,Box,Pos,Rot,Align

LIB=Path(__file__).resolve().parents[1]
OUT=LIB/'pd_module.3dshapes'
vendor=OUT/'vendor/FDS100-0637-E0W.step'
source=import_step(vendor)
assert len(source.solids())==1
# Original manufacturer model: optical axis +Y, body starts at Y=0.
# RX=90 maps it to +Z and maps its case lead (X=0,Z=+2.54) to
# footprint pad 2 (PCB x=0,y=+2.54; model x=0,y=-2.54).
standoff=.5
lead_tail=.5
pcb_thickness=1.6
posed=Pos(0,0,standoff)*Rot(90,0,0)*source
keep=Pos(0,0,-pcb_thickness-lead_tail)*Box(30,30,20,align=(Align.CENTER,Align.CENTER,Align.MIN))
trimmed=posed & keep
assert len(trimmed.solids())==1 and trimmed.is_valid
export_step(trimmed,OUT/'FDS100_TO5_Trimmed.step')

# Box proxy, not a detailed vendor solid. Dimensions from the Series 113
# standard Form A dimensional table; the body is centered about the pin row.
relay=Pos(3.81,0,0)*Box(12.5,3.7,6.6,align=(Align.CENTER,Align.CENTER,Align.MIN))
export_step(relay,OUT/'Pickering_113_FormA_BodyProxy.step')

# The installed standard footprint has no matching XxL4020 STEP asset. Use an
# explicitly identified maximum-body envelope, not a different inductor model.
# Coilcraft Document 745-3, revised 03/10/26: 4.0 +/-0.3 mm square, 2.10 mm max.
inductor=Box(4.3,4.3,2.1,align=(Align.CENTER,Align.CENTER,Align.MIN))
export_step(inductor,OUT/'Coilcraft_XFL4020_BodyEnvelope.step')

# Design allocation only. The installed 132134 model is missing and the current
# manufacturer STEP requires an account. Do not invent a detailed connector.
sma_reserve=Box(8,8,12,align=(Align.CENTER,Align.CENTER,Align.MIN))
export_step(sma_reserve,OUT/'SMA_Output_AllocatedEnvelope_8x8x12.step')
report={
 'vendor_sha256':hashlib.sha256(vendor.read_bytes()).hexdigest(),
 'fds100_source':'Thorlabs 0637-E0W Rev C (2013-04-04), official FDS100-P5 catalog asset retrieved 2026-09-10',
 'fds100_proposed_standoff_mm':standoff,'pcb_thickness_mm':pcb_thickness,'lead_tail_mm':lead_tail,
 'fds100_derived_bbox_mm':str(trimmed.bounding_box()),
 'relay_model':'12.5 x 3.7 x 6.6 mm nominal body-only proxy; no individual leads or sample-fit verification',
 'inductor_model':'4.3 x 4.3 x 2.1 mm maximum-body envelope; Coilcraft Doc 745-3 revised 03/10/26',
 'sma_model':'8 x 8 x 12 mm proposed clearance allocation only; not manufacturer geometry; leads, cable and wrench excluded',
 'models_are_measurements':False,
}
print(json.dumps(report,indent=2))
