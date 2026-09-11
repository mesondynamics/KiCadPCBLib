# Photodiode-module review models

The unmodified `vendor/FDS100-0637-E0W.step` was retrieved on 2026-09-10 from the [official Thorlabs FDS100-P5 catalog asset](https://thin01mstroc282prod.dxcloud.episerver.net/globalassets/items/f/fd/fds/fds100/0637-e0w.step?v=0116113144), alongside mechanical drawing **0637-E0W Rev C, 2013-04-04**. Its original optical axis is +Y, with untrimmed 38.1 mm leads. Preserve the vendor file.

[pd_module_models.py](../model_sources/pd_module_models.py) owns the review-only transformation: optical axis +Z, proposed 0.5 mm body standoff, 1.6 mm PCB and 0.5 mm lead tails. `FDS100_TO5_Trimmed.step` is a derivative illustrating that assembly proposal, not a measurement or instruction to cut an installed device.

`Pickering_113_FormA_BodyProxy.step` is explicitly a **body-only envelope proxy**, 12.5 x 3.7 x 6.6 mm from the [manufacturer Series 113 dimensional table](https://www.pickeringrelay.com/pdfs/113.pdf). The native footprint separately owns the four leads and pads. This proxy does not qualify detailed body/lead offsets or physical fit.

Models do not establish optical alignment, active-area location tolerance, solder seating, cable clearance or measured instrument performance. Review those against the actual components before assembly.

`Coilcraft_XFL4020_BodyEnvelope.step` is a **4.3 x 4.3 x 2.1 mm maximum-body envelope**, from Coilcraft Document 745-3 revised 03/10/26 (4.0 +/-0.3 mm square, 2.10 mm maximum height). It substitutes for the missing installed `L_Coilcraft_XxL4020.step` asset in this board's model assignments only; it is not a detailed winding/terminal model or a modification to the standard footprint library.

`SMA_Output_AllocatedEnvelope_8x8x12.step` is an **engineering-proposed clearance allocation**, not Amphenol geometry. The installed standard 132134 STEP is missing, and the manufacturer's [current 3D download](https://www.amphenolrf.com/en-us/part/132134/662/) requires an account. The 8 x 8 x 12 mm block keeps the proposed SMA space visible in the FAST assembly; it excludes lead protrusion, mating cable and wrench access. Replace/verify it against the actual selected connector before claiming assembly fit. No account was created or accessed.

OPA855 uses the installed generic WSON-8-1EP 2 x 2 mm model with the correct 0.9 x 1.6 mm exposed-pad geometry; the footprint's more specific `Texas_DSG0008A_` model alias was absent. This board-specific model-path correction does not change the footprint or exposed-pad net.
