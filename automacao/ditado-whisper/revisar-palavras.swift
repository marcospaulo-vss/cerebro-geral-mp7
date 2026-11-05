// Lista as palavras do histórico dos últimos 7 dias que o corretor pt-BR não conhece, das mais repetidas para as menos.
// A lista fica em ~/Documents/ditado-historico/revisao.md, fora do repositório, porque pode ter nomes de lead.
import AppKit

let fm = FileManager.default
let pasta = fm.homeDirectoryForCurrentUser.appendingPathComponent("Documents/ditado-historico")
let fmt = DateFormatter(); fmt.dateFormat = "yyyy-MM-dd"
var contagem: [String: Int] = [:]
let termos = Set((try? String(contentsOfFile: CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : "", encoding: .utf8))?
    .lowercased().components(separatedBy: CharacterSet.alphanumerics.inverted) ?? [])
let corretor = NSSpellChecker.shared
corretor.automaticallyIdentifiesLanguages = false
guard corretor.setLanguage("pt_BR") || corretor.setLanguage("pt") else { print("sem corretor pt-BR"); exit(1) }

for d in 0..<7 {
    let dia = fmt.string(from: Date().addingTimeInterval(Double(-d) * 86400))
    guard let texto = try? String(contentsOf: pasta.appendingPathComponent(dia + ".md"), encoding: .utf8) else { continue }
    for linha in texto.split(separator: "\n") where linha.hasPrefix("- **") {
        let partes = linha.components(separatedBy: " · ")
        guard partes.count >= 3 else { continue }
        for p in partes[2...].joined(separator: " ").components(separatedBy: CharacterSet.letters.inverted) where p.count >= 3 {
            let w = p.lowercased()
            if termos.contains(w) { continue }
            let r = corretor.checkSpelling(of: p, startingAt: 0)
            if r.location != NSNotFound { contagem[w, default: 0] += 1 }
        }
    }
}
var saida = "# Palavras para revisar (últimos 7 dias)\n\nSe alguma está errada de forma repetida, use menu 🎙 > Adicionar correção.\n\n"
for (w, n) in contagem.sorted(by: { ($0.value, $1.key) > ($1.value, $0.key) }) where n >= 2 { saida += "- \(w) (\(n)x)\n" }
try saida.write(to: pasta.appendingPathComponent("revisao.md"), atomically: true, encoding: .utf8)
print(contagem.filter { $0.value >= 2 }.count)
