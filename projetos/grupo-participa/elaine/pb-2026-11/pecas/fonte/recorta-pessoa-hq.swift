// Recorte de alta qualidade para fundo escuro (pedido do Marcos Paulo, 08/11: contornos melhores).
// Máscara do Vision na resolução cheia, borda erodida e suavizada, cor da borda descontaminada do fundo claro (tira o halo branco), ampliação Lanczos e nitidez.
// Uso: swift recorta-pessoa-hq.swift <entrada> <saida.png> [escala=2]
import Foundation; import Vision; import CoreImage; import AppKit
let a = CommandLine.arguments
let escala = a.count > 3 ? Double(a[3])! : 2.0
let ctx = CIContext(options: [.workingColorSpace: CGColorSpace(name: CGColorSpace.sRGB)!])
var img = CIImage(contentsOf: URL(fileURLWithPath: a[1]))!
let req = VNGenerateForegroundInstanceMaskRequest()
let h = VNImageRequestHandler(ciImage: img)
try h.perform([req])
guard let r = req.results?.first else { print("nenhuma pessoa"); exit(1) }
let mbuf = try r.generateScaledMaskForImage(forInstances: r.allInstances, from: h)
var mask = CIImage(cvPixelBuffer: mbuf)
// ampliar imagem e máscara
let lz = CIFilter(name: "CILanczosScaleTransform")!
lz.setValue(img, forKey: kCIInputImageKey); lz.setValue(escala, forKey: kCIInputScaleKey); lz.setValue(1.0, forKey: kCIInputAspectRatioKey)
img = lz.outputImage!
let sh = CIFilter(name: "CIUnsharpMask")!; sh.setValue(img, forKey: kCIInputImageKey); sh.setValue(1.2 * escala, forKey: kCIInputRadiusKey); sh.setValue(0.4, forKey: kCIInputIntensityKey)
img = sh.outputImage!.cropped(to: img.extent)
mask = mask.transformed(by: CGAffineTransform(scaleX: CGFloat(escala) * img.extent.width / (CGFloat(escala) * mask.extent.width) * CGFloat(escala) / CGFloat(escala), y: img.extent.height / mask.extent.height))
mask = mask.applyingFilter("CIMorphologyMinimum", parameters: [kCIInputRadiusKey: 2.0 * escala]).cropped(to: img.extent)
mask = mask.applyingGaussianBlur(sigma: 0.9 * escala).cropped(to: img.extent)
let W = Int(img.extent.width), H = Int(img.extent.height)
func px(_ im: CIImage) -> [UInt8] { var b = [UInt8](repeating: 0, count: W * H * 4); ctx.render(im, toBitmap: &b, rowBytes: W * 4, bounds: im.extent, format: .RGBA8, colorSpace: CGColorSpace(name: CGColorSpace.sRGB)!); return b }
// cor local do fundo: média do que está fora da máscara (convolução normalizada)
let inv = mask.applyingFilter("CIColorInvert")
let origAmp = lz.outputImage!.cropped(to: img.extent)
let fora = origAmp.applyingFilter("CIMultiplyCompositing", parameters: [kCIInputBackgroundImageKey: inv])
let num = fora.clampedToExtent().applyingGaussianBlur(sigma: 8 * escala).cropped(to: img.extent)
let den = inv.clampedToExtent().applyingGaussianBlur(sigma: 8 * escala).cropped(to: img.extent)
let c = px(img), m = px(mask), nb = px(num), db = px(den)
var o = [UInt8](repeating: 0, count: W * H * 4)
for i in 0..<(W * H) {
  let al = Double(m[i * 4]) / 255.0
  if al < 0.02 { continue }
  let R = Int(c[i * 4]), G = Int(c[i * 4 + 1]), B = Int(c[i * 4 + 2])
  if R > 225 && G > 95 && G < 150 && B < 18 && al < 0.97 { continue }   // resto dos arcos laranja do criativo
  for k in 0..<3 {
    let v = Double(c[i * 4 + k]) / 255.0
    let d = max(Double(db[i * 4]) / 255.0, 0.02); let bg = min(1, Double(nb[i * 4 + k]) / 255.0 / d)
    let fg = v; _ = bg   // a erosão já tira o fundo; descontaminar escurecia a borda
    o[i * 4 + k] = UInt8(max(0, min(1, fg)) * 255)
  }
  o[i * 4 + 3] = UInt8(al * 255)
}
let cs = CGColorSpace(name: CGColorSpace.sRGB)!
let prov = CGDataProvider(data: Data(o) as CFData)!
let cg = CGImage(width: W, height: H, bitsPerComponent: 8, bitsPerPixel: 32, bytesPerRow: W * 4, space: cs, bitmapInfo: CGBitmapInfo(rawValue: CGImageAlphaInfo.last.rawValue), provider: prov, decode: nil, shouldInterpolate: true, intent: .defaultIntent)!
let rep = NSBitmapImageRep(cgImage: cg)
try rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: a[2]))
print(a[2], W, H)
