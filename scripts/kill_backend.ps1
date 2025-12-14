$port = 8000
$tcp = Get-NetTCPConnection -LocalPort $port -ErrorAction SilentlyContinue
if ($tcp) {
    $processId = $tcp.OwningProcess
    Write-Host "Killing process on port $port (PID: $processId)"
    Stop-Process -Id $processId -Force
} else {
    Write-Host "No process found on port $port"
}
