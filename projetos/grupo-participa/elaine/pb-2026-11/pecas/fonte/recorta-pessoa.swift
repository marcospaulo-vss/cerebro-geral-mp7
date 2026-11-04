// Recorta a pessoa da foto (fundo transparente) com o Vision do macOS, sem serviço externo.
// Uso: swift recorta-pessoa.swift <entrada> <saida.png> [justo]   (justo: corta no contorno da pessoa)
import Foundation
import Vision
import CoreImage
import AppKit

let a = CommandLine.arguments
let ci = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: ci)
try h.perform([req])
guard let r = req.results?.first else { print("nenhuma pessoa encontrada"); exit(1) }
let buf = try r.generateMaskedImage(ofInstances: r.allInstances, from: h, croppedToInstancesExtent: CommandLine.arguments.count > 3)
let out = CIImage(cvPixelBuffer: buf)
let ctx = CIContext()
try ctx.writePNGRepresentation(of: out, to: URL(fileURLWithPath: a[2]), format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!)
print(a[2])
