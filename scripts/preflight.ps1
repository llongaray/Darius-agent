[CmdletBinding()]
param([string]$ToolsRoot='E:\ARAY-Tools')
$ErrorActionPreference='Stop'
Write-Host 'Darius preflight - somente leitura'
foreach($name in @('git','python','node','codex')) {
  $cmd=Get-Command $name -ErrorAction SilentlyContinue
  [pscustomobject]@{Tool=$name;Available=[bool]$cmd;Source=if($cmd){$cmd.Source}else{''}}
}
foreach($rel in @('SalesAgent','WhatsApp-Codex','VideoStudio','Darius-data')) {
  $p=Join-Path $ToolsRoot $rel
  [pscustomobject]@{Path=$p;Exists=(Test-Path -LiteralPath $p)}
}
Write-Host 'Nenhuma credencial lida, nenhum processo iniciado.'
