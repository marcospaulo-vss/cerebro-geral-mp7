// Junta várias transcrições do mesmo áudio por votação, palavra a palavra.
// O encoder corta o áudio em quadros de 80 ms: deslocar o começo em poucos milissegundos muda quais palavras ele erra,
// e o erro de uma passada raramente se repete nas outras.
import FluidAudio
import Foundation

struct Palavra { var texto: String; var confianca: Float }

func palavras(_ r: ASRResult) -> [Palavra] {
    var saida: [Palavra] = []
    for t in r.tokenTimings ?? [] {
        if saida.isEmpty || t.token.hasPrefix(" ") || t.token.hasPrefix("\u{2581}") {
            saida.append(Palavra(texto: t.token.trimmingCharacters(in: CharacterSet(charactersIn: " \u{2581}")), confianca: t.confidence))
        } else {
            saida[saida.count - 1].texto += t.token
            saida[saida.count - 1].confianca = min(saida[saida.count - 1].confianca, t.confidence)
        }
    }
    return saida.filter { !$0.texto.isEmpty }
}

/// Sem caixa nem pontuação: "Brasil," e "brasil" são o mesmo voto.
private func chave(_ s: String) -> String {
    String(s.lowercased().unicodeScalars.filter { CharacterSet.alphanumerics.contains($0) })
}

func votar(_ passadas: [[Palavra]]) -> String {
    guard let primeira = passadas.first else { return "" }
    var colunas: [[Palavra?]] = primeira.map { [$0] }
    for (k, nova) in passadas.enumerated().dropFirst() {
        let n = colunas.count, m = nova.count
        let votos = colunas.map { Set($0.compactMap { $0.map { chave($0.texto) } }) }, chaves = nova.map { chave($0.texto) }
        var d = [[Int]](repeating: Array(0...m), count: n + 1)
        for i in 0..<n {
            d[i + 1][0] = i + 1
            for j in 0..<m {
                d[i + 1][j + 1] = min(d[i][j] + (votos[i].contains(chaves[j]) ? 0 : 1), d[i][j + 1] + 1, d[i + 1][j] + 1)
            }
        }
        var i = n, j = m
        var juntas: [[Palavra?]] = []
        while i > 0 || j > 0 {
            if i > 0, j > 0, d[i][j] == d[i - 1][j - 1] + (votos[i - 1].contains(chaves[j - 1]) ? 0 : 1) {
                juntas.append(colunas[i - 1] + [nova[j - 1]]); i -= 1; j -= 1
            } else if i > 0, d[i][j] == d[i - 1][j] + 1 {
                juntas.append(colunas[i - 1] + [nil]); i -= 1
            } else {
                juntas.append([Palavra?](repeating: nil, count: k) + [nova[j - 1]]); j -= 1
            }
        }
        colunas = juntas.reversed()
    }
    return colunas.compactMap { coluna -> String? in
        var votos: [(chave: String, n: Int, soma: Float)] = []
        for p in coluna {
            let c = p.map { chave($0.texto) } ?? "", nota = p?.confianca ?? 0.5 // 0,5: peso de "não ouvi nada aqui"
            if let i = votos.firstIndex(where: { $0.chave == c }) { votos[i].n += 1; votos[i].soma += nota } else { votos.append((c, 1, nota)) }
        }
        guard let v = votos.max(by: { ($0.n, $0.soma) < ($1.n, $1.soma) }) else { return nil }
        // Entre as grafias da palavra eleita (caixa e pontuação), a mais comum; empate, a mais segura
        let grafias = Dictionary(grouping: coluna.compactMap { $0 }.filter { chave($0.texto) == v.chave }, by: \.texto)
        return grafias.max { a, b in
            (a.value.count, a.value.map(\.confianca).max()!, a.key) < (b.value.count, b.value.map(\.confianca).max()!, b.key)
        }?.key
    }.joined(separator: " ")
}
