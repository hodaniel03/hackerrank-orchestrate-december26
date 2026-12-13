// On-device image probe using Apple's Vision framework (no network, no API key).
// Usage: vision_probe <image> [<image> ...]   -> one JSON object per line on stdout.
// Fields: ocr [{text, conf, x, y, w, h}] (normalized, origin top-left), labels [{id, conf}] (conf >= 0.1),
//         faces [{yaw, roll, w}] (radians), humans (count), hands (count).
import Foundation
import Vision
import AppKit

func box(_ r: CGRect) -> [String: Double] {
    return ["x": Double(r.minX), "y": Double(1 - r.maxY), "w": Double(r.width), "h": Double(r.height)]
}

func probe(_ path: String) -> [String: Any] {
    var out: [String: Any] = ["path": path]
    guard let img = NSImage(contentsOfFile: path),
          let cg = img.cgImage(forProposedRect: nil, context: nil, hints: nil) else {
        out["error"] = "unreadable"
        return out
    }
    let handler = VNImageRequestHandler(cgImage: cg, options: [:])
    // Every request pins its model revision and options so results do not depend on SDK defaults.
    let text = VNRecognizeTextRequest()
    text.revision = VNRecognizeTextRequestRevision3
    text.recognitionLevel = .accurate
    text.usesLanguageCorrection = false
    text.recognitionLanguages = ["en-US"]
    let classify = VNClassifyImageRequest()
    classify.revision = VNClassifyImageRequestRevision2
    let faces = VNDetectFaceRectanglesRequest()
    faces.revision = VNDetectFaceRectanglesRequestRevision3
    let humans = VNDetectHumanRectanglesRequest()
    humans.revision = VNDetectHumanRectanglesRequestRevision2
    humans.upperBodyOnly = false
    let hands = VNDetectHumanHandPoseRequest()
    hands.revision = VNDetectHumanHandPoseRequestRevision1
    hands.maximumHandCount = 4
    for r in [text, classify, faces, humans, hands] as [VNRequest] {
        r.usesCPUOnly = true
    }
    do {
        try handler.perform([text, classify, faces, humans, hands])
    } catch {
        out["error"] = "\(error)"
        return out
    }
    var ocr: [[String: Any]] = []
    for obs in text.results ?? [] {
        if let top = obs.topCandidates(1).first {
            var d: [String: Any] = ["text": top.string, "conf": Double(top.confidence)]
            for (k, v) in box(obs.boundingBox) { d[k] = v }
            ocr.append(d)
        }
    }
    out["ocr"] = ocr
    out["labels"] = (classify.results ?? []).filter { $0.confidence >= 0.1 }
        .map { ["id": $0.identifier, "conf": Double($0.confidence)] }
    out["faces"] = (faces.results ?? []).map { f -> [String: Any] in
        ["yaw": f.yaw?.doubleValue ?? 0, "roll": f.roll?.doubleValue ?? 0, "w": Double(f.boundingBox.width)]
    }
    out["humans"] = humans.results?.count ?? 0
    out["hands"] = hands.results?.count ?? 0
    return out
}

for path in CommandLine.arguments.dropFirst() {
    let r = probe(path)
    if let data = try? JSONSerialization.data(withJSONObject: r, options: []),
       let s = String(data: data, encoding: .utf8) {
        print(s)
    }
}
