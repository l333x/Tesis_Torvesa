param($f)
$sep=(Get-Culture).TextInfo.ListSeparator
$w=New-Object -ComObject Word.Application; $w.Visible=$false; $w.DisplayAlerts=0
try{
 $d=$w.Documents.Open($f)
 foreach($x in @(@('@@TABLAS@@','RotuloTabla'),@('@@FIGURAS@@','RotuloFigura'))){
  $r=$d.Content; $null=$r.Find.Execute($x[0]); $r.Text=''
  $null=$d.Fields.Add($r,-1,"TOC \h \z \t `"$($x[1])${sep}1`"",$false)
 }
 foreach($id in -20,-21,-22){$st=$d.Styles.Item($id); $pf=$st.ParagraphFormat; $pf.SpaceAfter=0; $pf.SpaceBefore=0; $pf.LineSpacingRule=4; $pf.LineSpacing=13.5}
 foreach($t in $d.TablesOfContents){$t.Update()}
 $d.Repaginate(); foreach($t in $d.TablesOfContents){$t.UpdatePageNumbers()}
 foreach($t in $d.TablesOfContents){$q=$t.Range.Font; $q.Name='Times New Roman'; $q.Size=12; $q.Bold=0; $q.Italic=0; $q.Color=0; $q.Underline=0}
 $d.Repaginate(); foreach($t in $d.TablesOfContents){$t.UpdatePageNumbers()}
 $d.Save(); $d.ExportAsFixedFormat($f.Replace('.docx','.pdf'),17)
 "paginas: "+$d.ComputeStatistics(2)
 $d.Close($false)
} finally {$w.Quit()}
