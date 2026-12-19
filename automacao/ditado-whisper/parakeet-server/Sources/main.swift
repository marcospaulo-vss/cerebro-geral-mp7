// Deixa o Parakeet na memória e transcreve um arquivo por linha da entrada padrão.
// Responde uma linha JSON por pedido: {"pronto":true}, {"texto":"...","passadas":3} ou {"erro":"..."}.
// Uso: parakeet-server [v3|ultra] [passadas]   (padrão 3; 1 = sem votação)
import FluidAudio
import Foundation

func responder(_ objeto: [String: Any]) {
    guard var dados = try? JSONSerialization.data(withJSONObject: objeto) else { return }
    dados.append(0x0A)
    FileHandle.standardOutput.write(dados)
}

let argumentos = Array(CommandLine.arguments.dropFirst())
let versao: AsrModelVersion = argumentos.first == "ultra" ? .ultra : .v3
let FASES = [0, 427, 853] // silêncio antes do áudio, em amostras: 0, 27 e 53 ms, um terço do quadro de 80 ms do encoder
let passadas = argumentos.count > 1 ? min(FASES.count, max(1, Int(argumentos[1]) ?? FASES.count)) : FASES.count
let LONGO = 40 * 16000    // acima disso (áudio refeito pelo menu), uma passada só
let LENTO = 1.5           // segundos: Mac ocupado, então os próximos DESCANSO pedidos vão sem votação
let DESCANSO = 5

do {
    let modelos = try await AsrModels.downloadAndLoad(version: versao)
    let asr = AsrManager(config: .default)
    try await asr.loadModels(modelos)
    // Os modelos são os mesmos na memória; cada motor só guarda o próprio estado. Sem a segunda conferência das
    // pausas, que custa metade do tempo em trecho longo: a votação cobre o mesmo erro.
    var motores: [AsrManager] = []
    for _ in 0..<passadas {
        let m = AsrManager(config: ASRConfig(seamGapRepair: false))
        try await m.loadModels(modelos)
        motores.append(m)
    }

    @Sendable func transcrever(_ motor: AsrManager, _ audio: [Float]) async throws -> ASRResult {
        var estado = TdtDecoderState.make(decoderLayers: await motor.decoderLayerCount)
        return try await motor.transcribe(audio, decoderState: &estado)
    }

    var descanso = 0
    responder(["pronto": true])
    while let caminho = readLine(strippingNewline: true) {
        do {
            let audio = try AudioConverter().resampleAudioFile(URL(fileURLWithPath: caminho))
            if passadas == 1 || audio.count > LONGO || descanso > 0 {
                descanso = max(0, descanso - 1)
                responder(["texto": try await transcrever(asr, audio).text, "passadas": 1])
                continue
            }
            let inicio = Date()
            let ouvidas = await withTaskGroup(of: (Int, ASRResult?).self) { grupo in
                for (i, motor) in motores.enumerated() {
                    let atrasado = [Float](repeating: 0, count: FASES[i]) + audio
                    grupo.addTask { (i, try? await transcrever(motor, atrasado)) }
                }
                var r: [(Int, ASRResult)] = []
                for await (i, resultado) in grupo { if let resultado { r.append((i, resultado)) } }
                return r.sorted { $0.0 < $1.0 }.map(\.1)
            }
            if ouvidas.isEmpty { // falhou nas três: a passada comum devolve o texto ou o erro
                responder(["texto": try await transcrever(asr, audio).text, "passadas": 1])
                continue
            }
            if Date().timeIntervalSince(inicio) > LENTO { descanso = DESCANSO }
            responder(["texto": ouvidas.count > 1 ? votar(ouvidas.map(palavras)) : ouvidas[0].text, "passadas": ouvidas.count])
        } catch {
            responder(["erro": String(describing: error)])
        }
    }
} catch {
    responder(["erro": String(describing: error)])
    exit(1)
}
