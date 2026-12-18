param($f)
# Actualiza índices y exporta a PDF un borrador que ya tiene sus índices de tablas y figuras (desde la v0.3).
# No usa las marcas @@TABLAS@@ y @@FIGURAS@@ de exportar_borrador5.ps1.
$w=New-Object -ComObject Word.Application; $w.Visible=$false; $w.DisplayAlerts=0
try{
 $d=$w.Documents.Open($f)
 foreach($t in $d.TablesOfContents){$t.Update()}
 $d.Repaginate(); foreach($t in $d.TablesOfContents){$t.UpdatePageNumbers()}
 foreach($t in $d.TablesOfContents){$q=$t.Range.Font; $q.Name='Times New Roman'; $q.Size=12; $q.Bold=0; $q.Italic=0; $q.Color=0; $q.Underline=0}
 $d.Repaginate(); foreach($t in $d.TablesOfContents){$t.UpdatePageNumbers()}
 $d.Save(); $d.ExportAsFixedFormat($f.Replace('.docx','.pdf'),17)
 "indices: "+$d.TablesOfContents.Count+" · paginas: "+$d.ComputeStatistics(2)
 $d.Close($false)
} finally {$w.Quit()}
