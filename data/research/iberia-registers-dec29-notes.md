# Registers of Castile and León and Portugal, 2026-12-29

31 trees staged, 16 Spanish and 15 Portuguese. Nothing is published: `scripts/build_iberia_registers_2026_12_29.py` says how, after Hidde's yes.

- Life signs that worked: iNaturalist within 60 m (date and GPS), the Ribera del Duero tree catalogue of 2025 (lists fallen trees), EFFIS burnt area (layer `effis.nrt.ba.poly`; tested against a known burn for 2025, not proven for 2026).
- Aerial: PNOA (ign.es) for Spain. Portugal's 2021 orthophoto (DGT) needs EPSG:3857 and image/png and drops requests; Esri tiles z18/19 filled the gaps.
- Weakest life signs, only a crown from the air (eleven): cov_001, sjq_001, lga_001, cnd_001, cnd_002, gsd_002, sra_002, azb_001, sgo_001, arq_001, clb_001. sds_002 has no dated sign at all, though the cypress is the abbey's emblem.
- Access rests on inference for clb_001: private ground, seen from the N206.
- Checked: a trial run of the build passed preflight with 0 problems, then was undone. qa.py needs a site build, which this Mac cannot make.
- Register ages for Lagarelhos (4,590), Serpa (2,000 and 1,000) and São Geraldo (513) are not repeated.
