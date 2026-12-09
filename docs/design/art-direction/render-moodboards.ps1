# Artifact authoring only: static PNG exploration boards, not website source.
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Drawing
$root = $PSScriptRoot
$specs = Get-Content -LiteralPath (Join-Path $root 'exploration-data.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$fontRoot = Join-Path $root 'assets\fonts'
$script:collections = @()
function LoadFont($family, $weight, $size) {
    $file = if ($family -eq 'ibmplexsansarabic') { if ($weight -eq 600) {'IBMPlexSansArabic-SemiBold.ttf'} else {'IBMPlexSansArabic-Regular.ttf'} } else { "specimen-$weight.ttf" }
    $pc = New-Object System.Drawing.Text.PrivateFontCollection
    $pc.AddFontFile((Join-Path (Join-Path $fontRoot $family) $file))
    $script:collections += $pc
    return [System.Drawing.Font]::new($pc.Families[0], $size, [System.Drawing.FontStyle]::Regular, [System.Drawing.GraphicsUnit]::Pixel)
}
function Color($hex) { return [System.Drawing.ColorTranslator]::FromHtml($hex) }
function Box($x,$y,$w,$h,$hex) { $b=[System.Drawing.SolidBrush]::new((Color $hex));$script:g.FillRectangle($b,$x,$y,$w,$h);$b.Dispose() }
function Rule($x1,$y1,$x2,$y2,$hex,$width=1) { $p=[System.Drawing.Pen]::new((Color $hex),$width);$script:g.DrawLine($p,$x1,$y1,$x2,$y2);$p.Dispose() }
function Text($str,$font,$hex,$x,$y,$w,$h,$rtl=$false) {
    $b=[System.Drawing.SolidBrush]::new((Color $hex));$sf=[System.Drawing.StringFormat]::new()
    if($rtl){$sf.FormatFlags=[System.Drawing.StringFormatFlags]::DirectionRightToLeft}
    $script:g.DrawString($str,$font,$b,[System.Drawing.RectangleF]::new($x,$y,$w,$h),$sf)
    $sf.Dispose();$b.Dispose()
}
function Photo($image,$panel,$x,$y,$w,$h) {
    $pw=$image.Width/3.0;$ph=$image.Height;$sx=$panel*$pw;$sy=0.0;$sw=$pw;$sh=[double]$ph
    if(($sw/$sh) -gt ($w/$h)){ $nw=$sh*$w/$h;$sx+=($sw-$nw)/2;$sw=$nw } else { $nh=$sw*$h/$w;$sy=($sh-$nh)/2;$sh=$nh }
    $script:g.DrawImage($image,[System.Drawing.RectangleF]::new($x,$y,$w,$h),[System.Drawing.RectangleF]::new($sx,$sy,$sw,$sh),[System.Drawing.GraphicsUnit]::Pixel)
}
foreach($key in @('a','b','c')) {
    $s=$specs.$key;$palette=@{};foreach($c in $s.colors){$palette[$c[0]]=$c[1]}
    $bg=if($key -eq 'c'){$palette.Primary}else{$palette.Background}
    $ink=if($key -eq 'c'){$palette.Text}else{$palette.Text}
    $muted=if($key -eq 'c'){$palette.Muted}else{$palette.Muted}
    $bitmap=[System.Drawing.Bitmap]::new(1800,1400);$script:g=[System.Drawing.Graphics]::FromImage($bitmap)
    $script:g.Clear((Color $bg));$script:g.SmoothingMode=[System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $script:g.InterpolationMode=[System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
    $script:g.TextRenderingHint=[System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $ar=LoadFont $s.ar 600 70;$arBody=LoadFont $s.ar 400 30;$arSmall=LoadFont $s.ar 600 25
    $en=LoadFont $s.en 600 54;$enBody=LoadFont $s.en 400 25
    $label=[System.Drawing.Font]::new('Segoe UI',19,[System.Drawing.FontStyle]::Regular,[System.Drawing.GraphicsUnit]::Pixel)
    $small=[System.Drawing.Font]::new('Segoe UI',16,[System.Drawing.FontStyle]::Regular,[System.Drawing.GraphicsUnit]::Pixel)
    $img=[System.Drawing.Image]::FromFile((Join-Path $root "assets\direction-$key-photography.png"))
    Text ("AL SALEM / ART DIRECTION " + $key.ToUpper()) $label $muted 56 30 950 30
    Text 'PHASE 02    /    08 DEC 2026' $small $muted 1420 34 330 30
    Text $s.name $en $ink 52 75 1670 95
    Rule 56 177 1744 177 $palette.Border 1
    if($key -eq 'a') {
        Photo $img 0 56 214 598 660
        Text '01 / SPATIAL CALM' $label $muted 56 890 598 32
        Box 690 214 1054 423 $palette.Primary
        $bright=$palette.Background
        Text 'السالم للمحاماة والاستشارات القانونية' $arSmall $bright 730 244 970 58 $true
        Text 'نصون حقوقك، ونحمي مصالحك.' $ar $bright 730 315 970 130 $true
        Text 'Counsel with clarity.' $en $bright 730 462 940 78
        Text 'معرفة قانونية واضحة. عناية بكل قرار.' $arBody $bright 730 551 970 65 $true
        Text '02 / TACTILE INSTITUTIONAL MATERIALS' $label $muted 690 655 1000 30
        Photo $img 1 690 698 504 176
        Photo $img 2 1220 698 524 176
        Text 'IBM Plex Sans Arabic  /  IBM Plex Sans' $small $muted 690 890 1054 30
    } elseif($key -eq 'b') {
        Text 'السالم للمحاماة والاستشارات القانونية' $arSmall $ink 56 218 955 58 $true
        Text "نصون حقوقك،`nونحمي مصالحك." $ar $ink 56 290 955 205 $true
        Rule 56 512 1010 512 $palette.Primary 2
        Text 'Counsel with clarity.' $en $ink 56 536 950 82
        Text 'معرفة قانونية واضحة. عناية بكل قرار.' $arBody $ink 56 642 955 70 $true
        Text 'Noto Naskh Arabic  /  Source Serif 4' $label $muted 56 727 955 35
        Text 'LEGAL CLARITY / AN EDITORIAL VOICE' $small $palette.Accent 56 783 955 30
        Photo $img 0 1080 214 664 510
        Text 'SYNTHETIC PORTRAIT / NOT A REAL ATTORNEY' $small $muted 1080 739 664 30
        Photo $img 1 1080 790 310 141
        Photo $img 2 1414 790 330 141
        Text 'Paper, ink and professional presence.' $enBody $ink 56 851 955 70
    } else {
        Text 'السالم للمحاماة والاستشارات القانونية' $arSmall $palette.Muted 56 220 758 62 $true
        Text "نصون حقوقك،`nونحمي مصالحك." $ar $ink 56 314 758 245 $true
        Rule 56 580 810 580 $palette.Accent 2
        Text 'Counsel with clarity.' $en $ink 56 608 758 86
        Text 'معرفة قانونية واضحة. عناية بكل قرار.' $arBody $ink 56 720 758 100 $true
        Text 'Alexandria  /  Manrope' $label $muted 56 872 758 38
        Photo $img 0 866 214 534 680
        Photo $img 1 1426 214 318 326
        Photo $img 2 1426 566 318 328
        Text 'CONTROLLED LIGHT / RESTRAINED METAL' $small $muted 866 910 878 30
    }
    Text 'COLOR STUDY / EXPLORATORY RATIOS' $label $muted 56 960 1150 32
    for($i=0;$i -lt 8;$i++) {
        $x=56+214*$i;$c=$s.colors[$i]
        Box $x 1007 190 68 $c[1]
        $swatchPen=[System.Drawing.Pen]::new((Color $palette.Border),1)
        $script:g.DrawRectangle($swatchPen,$x,1007,190,68);$swatchPen.Dispose()
        Text ($c[1]+'  /  '+$c[2]+'%') $small $ink $x 1087 210 28
        Text $c[0] $small $muted $x 1118 210 28
    }
    Rule 56 1174 1744 1174 $palette.Border 1
    Text 'GRAPHIC STUDY / ORDER + SPACE' $small $muted 56 1204 750 28
    if($key -eq 'b') {
        for($j=0;$j -lt 3;$j++) { $y=1249+$j*24; Text ('0'+($j+1)) $small $palette.Accent 56 ($y-9) 38 25; Rule 108 $y 243 $y $palette.Primary 1 }
    } elseif($key -eq 'c') {
        Rule 56 1254 222 1254 $palette.Accent 2; Rule 56 1254 56 1312 $palette.Accent 2
        Rule 222 1254 222 1312 $palette.Accent 2; Rule 56 1312 222 1312 $palette.Accent 2
        Rule 78 1283 200 1283 $palette.Border 1
    } else {
        for($j=0;$j -lt 3;$j++){ $x=56+$j*70; Rule $x 1254 $x 1312 $palette.Accent 2; Rule $x 1254 ($x+44) 1254 $palette.Accent 2 }
    }
    Rule 300 1254 770 1254 $palette.Border 1
    Text '01  /  02  /  03    —    no ornament without purpose' $small $muted 300 1276 650 32
    $buttonColor=if($key -eq 'b'){$palette.Accent}elseif($key -eq 'c'){$palette.Background}else{$palette.Primary}
    $buttonText=if($key -eq 'c'){$palette.Primary}else{$palette.Background}
    Box 1010 1225 340 82 $buttonColor
    Text 'اطلب استشارة قانونية' $arSmall $buttonText 1022 1242 316 55 $true
    $p=[System.Drawing.Pen]::new((Color $palette.Primary),2)
    if($key -eq 'c'){$p.Dispose();$p=[System.Drawing.Pen]::new((Color $palette.Accent),2)}
    $script:g.DrawRectangle($p,1380,1225,364,82);$p.Dispose()
    Text 'تعرّف على خدماتنا' $arSmall $ink 1390 1242 344 55 $true
    Text 'BUTTON TREATMENT / NOT FINAL COMPONENTS' $small $muted 1010 1320 734 26
    Text 'EXPLORATION ONLY  /  FICTIONAL CONCEPT PROJECT  /  ORIGINAL SYNTHETIC PHOTOGRAPHY  /  NOT A PAGE DESIGN' $small $muted 56 1364 1690 27
    $bitmap.Save((Join-Path $root "moodboards\direction-$key.png"),[System.Drawing.Imaging.ImageFormat]::Png)
    $img.Dispose();$ar.Dispose();$arBody.Dispose();$arSmall.Dispose();$en.Dispose();$enBody.Dispose();$label.Dispose();$small.Dispose();$script:g.Dispose();$bitmap.Dispose()
    Write-Output "Rendered direction-$key.png"
}
foreach($pc in $script:collections){$pc.Dispose()}
