// Mede o rosto de um recorte (para o GENTE das artes do PB): imprime W, H, fx (centro x), ft (topo y) e fh (altura), em pixels, origem no canto de cima.
// Uso: swift mede-rosto.swift <img>...
import Foundation; import Vision; import AppKit
for p in CommandLine.arguments.dropFirst() {
  let img = NSImage(contentsOfFile: p)!; var r = CGRect(origin: .zero, size: img.size)
  let cg = img.cgImage(forProposedRect: &r, context: nil, hints: nil)!
  let req = VNDetectFaceRectanglesRequest(); try! VNImageRequestHandler(cgImage: cg).perform([req])
  let W = Double(cg.width), H = Double(cg.height)
  guard let f = req.results?.max(by: { $0.boundingBox.height < $1.boundingBox.height }) else { print(p, "sem rosto"); continue }
  let b = f.boundingBox
  print((p as NSString).lastPathComponent, "W:", Int(W), "H:", Int(H), "fx:", Int(b.midX * W), "ft:", Int((1 - b.maxY) * H), "fh:", Int(b.height * H))
}
