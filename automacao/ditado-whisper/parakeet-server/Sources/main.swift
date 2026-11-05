// Deixa o Parakeet na memória e transcreve um arquivo por linha da entrada padrão.
// Responde uma linha JSON por pedido: {"pronto":true}, {"texto":"..."} ou {"erro":"..."}.
// Uso: parakeet-server [v3|ultra]
import FluidAudio
import Foundation

func responder(_ objeto: [String: Any]) {
    guard var dados = try? JSONSerialization.data(withJSONObject: objeto) else { return }
    dados.append(0x0A)
    FileHandle.standardOutput.write(dados)
}

let versao: AsrModelVersion = CommandLine.arguments.dropFirst().first == "ultra" ? .ultra : .v3
do {
    let modelos = try await AsrModels.downloadAndLoad(version: versao)
    let asr = AsrManager(config: .default)
    try await asr.loadModels(modelos)
    responder(["pronto": true])
    while let caminho = readLine(strippingNewline: true) {
        do {
            var estado = TdtDecoderState.make(decoderLayers: await asr.decoderLayerCount)
            let resultado = try await asr.transcribe(URL(fileURLWithPath: caminho), decoderState: &estado)
            responder(["texto": resultado.text])
        } catch {
            responder(["erro": String(describing: error)])
        }
    }
} catch {
    responder(["erro": String(describing: error)])
    exit(1)
}
