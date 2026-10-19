Clear-Host
$host.UI.RawUI.WindowTitle = "PAINEL TURBO - INFLULAB (GABRIEL MORAIS) EM TEMPO REAL"
$progPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\cursos\Laboratorio_de_Influencers_IA_InfluLab\progresso.json"
$varrPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\scratch\varredura_influlab.json"
$tempPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\cursos\Laboratorio_de_Influencers_IA_InfluLab\temp"
$transPath = "C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro\cursos\Laboratorio_de_Influencers_IA_InfluLab\transcricoes"

while ($true) {
    if ((Test-Path $progPath) -and (Test-Path $varrPath)) {
        try {
            $prog = Get-Content $progPath -Raw | ConvertFrom-Json
            $varr = Get-Content $varrPath -Raw | ConvertFrom-Json
        } catch {
            Start-Sleep -Seconds 1
            continue
        }

        $done = if ($prog.concluidos) { $prog.concluidos.Count } else { 0 }
        $tot = $varr.total_aulas
        $pctGeral = [math]::Round(($done / $tot) * 100, 1)

        $barLen = 32
        $filledGeral = [math]::Round(($pctGeral / 100) * $barLen)
        $emptyGeral = [math]::Max(0, $barLen - $filledGeral)
        $barGeral = ("#" * $filledGeral) + ("-" * $emptyGeral)

        $tempFiles = Get-ChildItem $tempPath -ErrorAction SilentlyContinue

        Clear-Host
        Write-Host "=================================================================" -ForegroundColor Cyan
        Write-Host "    PAINEL DE TRANSCRICAO AUTONOMA - INFLULAB (INFLUENCERS IA)   " -ForegroundColor Yellow
        Write-Host "=================================================================" -ForegroundColor Cyan
        Write-Host ""
        Write-Host " [PROGRESSO GERAL DO ACERVO]" -ForegroundColor Green
        Write-Host " Barra      : [$barGeral] $pctGeral %" -ForegroundColor Green
        Write-Host " Concluidas : $done de $tot aulas (Total: $($varr.duracao_total_horas)h)" -ForegroundColor White
        Write-Host ""
        Write-Host " [DOWNLOAD & PROCESSAMENTO EM ANDAMENTO AGORA]" -ForegroundColor Magenta

        if ($tempFiles) {
            foreach ($tf in $tempFiles) {
                $mbAtual = [math]::Round($tf.Length / 1048576, 1)
                $n = $tf.Name

                $msgId = 0
                if ($n -match "temp_(\d+)") {
                    $msgId = [int]$matches[1]
                }

                $infoAula = $null
                if ($msgId -gt 0) {
                    $infoAula = $varr.aulas | Where-Object { $_.msg_id -eq $msgId } | Select-Object -First 1
                } else {
                    $infoAula = $varr.aulas | Where-Object { $_.file_name -eq $n } | Select-Object -First 1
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
                        $dlEmpty = [math]::Max(0, $dlBarLen - $dlFilled)
                        $dlBar = ("#" * $dlFilled) + ("-" * $dlEmpty)

                        $titCurto = $infoAula.titulo
                        if ($titCurto.Length -gt 38) { $titCurto = $titCurto.Substring(0, 38) + "..." }

                        Write-Host "  > BAIXANDO VIDEO : Aula ID $msgId - $titCurto" -ForegroundColor Yellow
                        Write-Host "    Transferido    : $mbAtual MB de $mbTotal MB ($pctDownload %)" -ForegroundColor White
                        Write-Host "    Progresso      : [$dlBar]" -ForegroundColor Cyan
                    } else {
                        Write-Host "  > BAIXANDO VIDEO : $n [$mbAtual MB transferidos]" -ForegroundColor Yellow
                    }
                    Write-Host ""
                } elseif ($tf.Extension -eq ".mp3") {
                    $durMin = ""
                    $titCurto = ""
                    if ($infoAula) {
                        $min = [math]::Round($infoAula.duration_sec / 60, 1)
                        $durMin = " [Duracao: $min min]"
                        $titCurto = " - " + $infoAula.titulo
                        if ($titCurto.Length -gt 35) { $titCurto = $titCurto.Substring(0, 35) + "..." }
                    }
                    Write-Host "  > TRANSCREVENDO  : Aula ID $msgId$titCurto" -ForegroundColor Green
                    Write-Host "    Audio Mono     : $mbAtual MB extraido com FFmpeg$durMin" -ForegroundColor Gray
                    Write-Host "    Motor Whisper  : Faster-Whisper Base int8 (0 tokens de IA)" -ForegroundColor Green
                    Write-Host ""
                }
            }
        } else {
            Write-Host "  > Transicao de fila (descartando midia anterior e enfileirando proxima)..." -ForegroundColor Gray
            Write-Host ""
        }

        Write-Host " [ULTIMAS TRANSCRIÇÕES CONCLUIDAS NO OBSIDIAN / DISCO]" -ForegroundColor Cyan
        $ultimas = Get-ChildItem $transPath -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 5
        if ($ultimas) {
            foreach ($u in $ultimas) {
                $kb = [math]::Round($u.Length / 1024, 1)
                $un = $u.Name
                $horaM = $u.LastWriteTime.ToString('HH:mm:ss')
                Write-Host "  * [$horaM] $un ($kb KB)" -ForegroundColor Gray
            }
        } else {
            Write-Host "  * Aguardando conclusao da primeira aula..." -ForegroundColor DarkGray
        }

        $hora = (Get-Date).ToString('HH:mm:ss')
        Write-Host ""
        Write-Host " Ultima Leitura: $hora | Atualiza a cada 2s | Pressione Ctrl+C para sair" -ForegroundColor DarkGray
        Write-Host "=================================================================" -ForegroundColor Cyan
    }
    Start-Sleep -Seconds 2
}
