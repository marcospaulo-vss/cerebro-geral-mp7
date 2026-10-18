Clear-Host
$host.UI.RawUI.WindowTitle = "PAINEL TURBO - TRANSCRIÇÃO EM TEMPO REAL"
$progPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\Cursos\Venda_Todo_Santo_Dia_2026\progresso.json"
$varrPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\varredura_ladeira.json"
$tempPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\Cursos\Venda_Todo_Santo_Dia_2026\temp"
$transPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\Cursos\Venda_Todo_Santo_Dia_2026\transcricoes"

while ($true) {
    if ((Test-Path $progPath) -and (Test-Path $varrPath)) {
        $prog = Get-Content $progPath -Raw | ConvertFrom-Json
        $varr = Get-Content $varrPath -Raw | ConvertFrom-Json
        $done = $prog.concluidos.Count
        $tot = $varr.total_aulas
        $pctGeral = [math]::Round(($done / $tot) * 100, 1)
        
        $barLen = 30
        $filledGeral = [math]::Round(($pctGeral / 100) * $barLen)
        $emptyGeral = $barLen - $filledGeral
        $barGeral = ("#" * $filledGeral) + ("-" * $emptyGeral)
        
        $tempFiles = Get-ChildItem $tempPath -ErrorAction SilentlyContinue
        
        Clear-Host
        Write-Host "=================================================================" -ForegroundColor Cyan
        Write-Host "       PAINEL DE TRANSCRICAO AUTONOMA - LEANDRO LADEIRA          " -ForegroundColor Yellow
        Write-Host "=================================================================" -ForegroundColor Cyan
        Write-Host ""
        Write-Host " [PROGRESSO GERAL DO CURSO]" -ForegroundColor Green
        Write-Host " Barra      : [$barGeral] $pctGeral %" -ForegroundColor Green
        Write-Host " Concluidas : $done de $tot aulas" -ForegroundColor White
        Write-Host ""
        Write-Host " [DOWNLOAD & PROCESSAMENTO EM ANDAMENTO AGORA]" -ForegroundColor Magenta
        
        if ($tempFiles) {
            foreach ($tf in $tempFiles) {
                $mbAtual = [math]::Round($tf.Length / 1048576, 1)
                $n = $tf.Name
                
                # Identificar qual aula pertence pelo ID no nome (temp_11.mp4 -> ID 11)
                $msgId = 0
                if ($n -match "temp_(\d+)") {
                    $msgId = [int]$matches[1]
                }
                
                $infoAula = $null
                if ($msgId -gt 0) {
                    $infoAula = $varr.aulas | Where-Object { $_.msg_id -eq $msgId } | Select-Object -First 1
                }
                
                if ($tf.Extension -eq ".mp4") {
                    if ($infoAula) {
                        $mbTotal = [math]::Round($infoAula.size_mb, 1)
                        $pctDownload = 0
                        if ($mbTotal -gt 0) {
                            $pctDownload = [math]::Min(100.0, [math]::Round(($mbAtual / $mbTotal) * 100, 1))
                        }
                        
                        $dlBarLen = 20
                        $dlFilled = [math]::Round(($pctDownload / 100) * $dlBarLen)
                        $dlEmpty = $dlBarLen - $dlFilled
                        $dlBar = ("#" * $dlFilled) + ("-" * $dlEmpty)
                        
                        Write-Host "  > BAIXANDO VIDEO : Aula ID $msgId - $($infoAula.titulo.Substring(0, [math]::Min(35, $infoAula.titulo.Length)))" -ForegroundColor Yellow
                        Write-Host "    Transferido    : $mbAtual MB de $mbTotal MB ($pctDownload %)" -ForegroundColor White
                        Write-Host "    Progresso      : [$dlBar]" -ForegroundColor Cyan
                    } else {
                        Write-Host "  > BAIXANDO VIDEO : $n [$mbAtual MB transferidos]" -ForegroundColor Yellow
                    }
                    Write-Host ""
                } elseif ($tf.Extension -eq ".mp3") {
                    $durMin = ""
                    if ($infoAula) {
                        $min = [math]::Round($infoAula.duration_sec / 60, 1)
                        $durMin = " [Duracao: $min minutos]"
                    }
                    Write-Host "  > TRANSCREVENDO  : Audio extraido ($mbAtual MB) com Whisper Turbo$durMin" -ForegroundColor Green
                    Write-Host "    Status         : Processando falas e gerando marcas de tempo..." -ForegroundColor Gray
                    Write-Host ""
                }
            }
        } else {
            Write-Host "  > Transicao de fila (iniciando download da proxima aula)..." -ForegroundColor Gray
            Write-Host ""
        }
        
        Write-Host " [ULTIMAS AULAS CONCLUIDAS E SALVAS]" -ForegroundColor Cyan
        $ultimas = Get-ChildItem $transPath -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 3
        if ($ultimas) {
            foreach ($u in $ultimas) {
                $kb = [math]::Round($u.Length / 1024, 1)
                $un = $u.Name
                Write-Host "  * $un ($kb KB)" -ForegroundColor Gray
            }
        }
        
        $hora = (Get-Date).ToString('HH:mm:ss')
        Write-Host ""
        Write-Host " Ultima Leitura: $hora | Atualiza a cada 2s" -ForegroundColor DarkGray
        Write-Host "=================================================================" -ForegroundColor Cyan
    }
    Start-Sleep -Seconds 2
}
