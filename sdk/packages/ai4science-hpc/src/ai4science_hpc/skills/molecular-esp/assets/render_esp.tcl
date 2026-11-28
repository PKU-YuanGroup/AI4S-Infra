# Headless VMD scene generation for ESP isosurface rendering.
# Paths come from environment variables:
#   ESP_DENSITY_CUBE  density.cub  (isosurface carrier)
#   ESP_ESP_CUBE      totesp.cub   (ESP coloring data)
#   ESP_OUT_DAT       text tachyon scene output (e.g. esp_iso.dat)
#
# Run: vmd -dispdev text -e render_esp.tcl
# Render: tachyon_LINUXAMD64 <out.dat> -aasamples 12 -format TARGA -o esp_iso.tga
#
# Verified pitfalls: `display` commands silently abort headless scripts;
# `mol addfile` does not create a rep; rep commands use `repid molid` order.

set density $env(ESP_DENSITY_CUBE)
set espcube $env(ESP_ESP_CUBE)
set outdat  $env(ESP_OUT_DAT)

color scale method BWR
color Display Background white
axes location Off
material change opacity EdgyGlass 0.45
material change specular EdgyGlass 0.15
material change shininess EdgyGlass 0.95

mol new $density
mol addfile $espcube
mol modstyle 0 0 CPK 1.000000 0.300000 22.000000 22.000000
mol modcolor 0 0 Element
mol addrep 0
mol modstyle 1 0 Isosurface 0.001000 0 0 0 1 1
mol modmaterial 1 0 EdgyGlass
mol modcolor 1 0 Volume 1
mol scaleminmax 0 1 -0.03 0.03

render Tachyon $outdat
quit
