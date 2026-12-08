# Ensambla las imágenes ya renderizadas, sin tocar la escena.
[CmdletBinding()]
param([switch]$SinEfectos, [switch]$Prueba)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$ff = (Get-Command ffmpeg.exe -ErrorAction Stop).Source
$frames = Join-Path $root 'trabajo\fotogramas'
$limit = if ($Prueba) {72} else {480}
foreach ($num in 1..$limit) {
    $item = Join-Path $frames ('{0:D4}.png' -f $num)
    if (!(Test-Path -LiteralPath $item -PathType Leaf) -or (Get-Item -LiteralPath $item).Length -lt 1) {throw "Falta el fotograma $num"}
}
$nombre = if ($SinEfectos) {'CCGT_sin_audio.mp4'} else {'Koenigsegg_CCGT.mp4'}
$out = if ($Prueba) {Join-Path $root 'trabajo\prueba.mp4'} else {Join-Path $root "entrega\$nombre"}
$options = @('-y','-v','warning','-nostdin','-framerate','24','-start_number','1','-i',(Join-Path $frames '%04d.png'))
if (!$SinEfectos) { $options += @('-i',(Join-Path $root 'escena\CCGT_Foley.wav'),'-map','0:v:0','-map','1:a:0','-c:a','aac','-b:a','256k','-ar','48000','-metadata:s:a:0','title=Efectos de montaje') }
$vf = "scale=in_range=full:out_range=tv:out_color_matrix=bt709:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p,drawbox=x=0:y=0:w=iw:h=ih:color=white:t=fill:enable='lt(n,11)'"
$options += @('-vf',$vf,'-t',([string]($limit/24)),'-c:v','libx264','-profile:v','high','-level:v','4.1','-preset','slow','-crf','14','-pix_fmt','yuv420p','-r','24','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-movflags','+faststart+use_metadata_tags','-metadata','title=Koenigsegg CCGT | GT1 2007','-metadata','artist=Base 3D de Ddiaz Design','-metadata','copyright=CC BY-NC-SA 4.0 | https://creativecommons.org/licenses/by-nc-sa/4.0/','-metadata','comment=Adaptation of 2007 Koenigsegg CCGT (GT1) by Ddiaz Design, based on Forza Horizon 4. Original model https://sketchfab.com/3d-models/2007-koenigsegg-ccgt-gt1-a930b9ad6d9b474595c93f1b8c4a3ed6 | New mechanical geometry, shaders, animation, lighting, sound and rendering.',$out)
& $ff @options
if ($LASTEXITCODE -ne 0) {throw "FFmpeg terminó con código $LASTEXITCODE"}
Get-Item -LiteralPath $out | Select-Object FullName,Length
