# Xtreme eXtension Pack for MediaPortal 1.39

Add-on for the **Xtreme** skin (MediaPortal 1.39, x86 and x64). The original
eXtension Pack 1.3.0.0 by **Gianni aka Marduk65** adds themes, backdrops,
icons, analog clocks and Basic Home overlays to Xtreme.

This repository contains a MediaPortal 1.39 repack of the original package.
Requires the Xtreme 1.9.2 port (or later) installed.

## Package

| Item | Value |
|---|---|
| Package | `XtremeExtensionPack-1.3.0.999-MP139.mpe1` |
| Size | 24,549,085 bytes |
| Files | 574 add-on files (themes, media, XML overlays) |
| Destination | `%Skin%\Xtreme` |
| Extension GUID | `0656bca5-afe1-4da8-a616-81391d4b73ff` |

## What changed

- Existing add-on files are kept; source package
  (`Xtreme eXtension Pack 1.3.0.0`, attachment link_id 313) was unpacked by
  destination mapping and repacked with MediaPortal 1.39 package metadata.
- Adds the `Horus Vision` and `Hero Vision` themes, `BasicHomeBigAnalog.eXtPack.xml`,
  `common.time.eXtPack.xml`, `myHome.common.time.eXtPack.xml`,
  `settings_GUI_Skin.eXtPack.xml`, `xxp.nstd.xml`, Home overlays, icons,
  animation sets and the RWI WorldWeather condition icons.

## Verification

- MediaPortal 1.39 test client x86 and x64: installed 574 files from the MPE1 on
  top of Xtreme 1.9.2; skin Xtreme started with theme **Horus Vision**:
  `Main: Skin is Xtreme using theme Horus Vision`.
- Basic Home renders the Horus Vision layout with analog clock, date, current
  weather, five-day forecast and the bottom icon menu; screenshots
  `evidence/x64-Xtreme-Horus_Vision.png` and `evidence/x86-Xtreme-Horus_Vision.png`.
- No add-on-specific log errors; baseline messages only (missing MPlayer config
  in the portable test client, unconfigured password decryption, uninstalled
  plugin window IDs).
- Package structure validated: 574 group entries = 574 UniqueFileList entries,
  6 sections, version 1.3.0.999.

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`XtremeExtensionPack-1.3.0.999-MP139.mpe1`, then select Xtreme and one of the
new themes (for example Horus Vision).

Origin and licence: see `NOTICE.md`.
