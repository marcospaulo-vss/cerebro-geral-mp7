// Mesmo papel do corta-previa.py, sem depender do PIL: corta o fundo de corte (#010203) das prévias do gera-previa.js e salva JPG.
// Uso: swift corta-previa.swift <pasta>
import Foundation; import AppKit
let pasta = CommandLine.arguments[1]
for f in try! FileManager.default.contentsOfDirectory(atPath: pasta) where f.hasSuffix("@2x.png") {
  let p = pasta + "/" + f
  let rep = NSBitmapImageRep(data: try! Data(contentsOf: URL(fileURLWithPath: p)))!
  let w = rep.pixelsWide, h = rep.pixelsHigh
  func fundo(_ x: Int, _ y: Int) -> Bool { let c = rep.colorAt(x: x, y: y)!.usingColorSpace(.deviceRGB)!; return abs(c.redComponent*255-1) < 6 && abs(c.greenComponent*255-2) < 6 && abs(c.blueComponent*255-3) < 6 }
  var y = h - 1; while y > 0 && stride(from: 0, to: w, by: 7).allSatisfy({ fundo($0, y) }) { y -= 1 }
  var x = w - 1; while x > 0 && stride(from: 0, to: y, by: 7).allSatisfy({ fundo(x, $0) }) { x -= 1 }
  let cg = rep.cgImage!.cropping(to: CGRect(x: 0, y: 0, width: x + 1, height: y + 1))!
  let out = NSBitmapImageRep(cgImage: cg).representation(using: .jpeg, properties: [.compressionFactor: 0.85])!
  try! out.write(to: URL(fileURLWithPath: p.replacingOccurrences(of: "@2x.png", with: ".jpg"))); try! FileManager.default.removeItem(atPath: p)
}
print("ok")
