import AVFoundation
import CoreGraphics
import ImageIO
import Foundation

let width = 1920
let height = 1080
let fps: Int32 = 30
let totalSeconds: Double = CommandLine.arguments.count > 1 ? (Double(CommandLine.arguments[1]) ?? 50.0) : 50.0
let totalFrames = Int(totalSeconds * Double(fps))

let outputUrl = URL(fileURLWithPath: "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_Final.mp4")
try? FileManager.default.removeItem(at: outputUrl)

guard let writer = try? AVAssetWriter(outputURL: outputUrl, fileType: .mp4) else {
    fputs("Error creating AVAssetWriter\n", stderr)
    exit(1)
}

let videoSettings: [String: Any] = [
    AVVideoCodecKey: AVVideoCodecType.h264,
    AVVideoWidthKey: width,
    AVVideoHeightKey: height,
    AVVideoCompressionPropertiesKey: [
        AVVideoAverageBitRateKey: 16_000_000,
        AVVideoProfileLevelKey: AVVideoProfileLevelH264HighAutoLevel
    ]
]

let input = AVAssetWriterInput(mediaType: .video, outputSettings: videoSettings)
let adaptor = AVAssetWriterInputPixelBufferAdaptor(assetWriterInput: input, sourcePixelBufferAttributes: [
    kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32ARGB,
    kCVPixelBufferWidthKey as String: width,
    kCVPixelBufferHeightKey as String: height
])

writer.add(input)
writer.startWriting()
writer.startSession(atSourceTime: .zero)

var pixelBufferPool = adaptor.pixelBufferPool!
let handle = FileHandle.standardInput

var frameIdx: Int64 = 0
let rgbColorSpace = CGColorSpaceCreateDeviceRGB()

while frameIdx < totalFrames {
    // Read 4-byte header length
    let lenData = handle.readData(ofLength: 4)
    if lenData.count < 4 { break }
    let frameLen = lenData.withUnsafeBytes { $0.load(as: UInt32.self) }
    
    // Read exact frame bytes
    var imgData = Data()
    while imgData.count < Int(frameLen) {
        let chunk = handle.readData(ofLength: Int(frameLen) - imgData.count)
        if chunk.count == 0 { break }
        imgData.append(chunk)
    }
    if imgData.count < Int(frameLen) { break }
    
    // Decode image
    guard let provider = CGDataProvider(data: imgData as CFData),
          let cgImage = CGImage(jpegDataProviderSource: provider, decode: nil, shouldInterpolate: false, intent: .defaultIntent) ??
                        CGImage(pngDataProviderSource: provider, decode: nil, shouldInterpolate: false, intent: .defaultIntent) else {
        fputs("Failed to decode image for frame \(frameIdx)\n", stderr)
        continue
    }
    
    while !input.isReadyForMoreMediaData {
        usleep(500)
    }
    
    var pixelBuffer: CVPixelBuffer?
    CVPixelBufferPoolCreatePixelBuffer(nil, pixelBufferPool, &pixelBuffer)
    guard let pb = pixelBuffer else { continue }
    
    CVPixelBufferLockBaseAddress(pb, [])
    if let context = CGContext(data: CVPixelBufferGetBaseAddress(pb),
                               width: width,
                               height: height,
                               bitsPerComponent: 8,
                               bytesPerRow: CVPixelBufferGetBytesPerRow(pb),
                               space: rgbColorSpace,
                               bitmapInfo: CGImageAlphaInfo.noneSkipFirst.rawValue) {
        context.draw(cgImage, in: CGRect(x: 0, y: 0, width: width, height: height))
    }
    CVPixelBufferUnlockBaseAddress(pb, [])
    
    let presTime = CMTime(value: frameIdx, timescale: fps)
    adaptor.append(pb, withPresentationTime: presTime)
    
    frameIdx += 1
    if frameIdx % 60 == 0 || frameIdx == totalFrames {
        let pct = Int(Double(frameIdx) / Double(totalFrames) * 100)
        fputs("Progress: \(frameIdx)/\(totalFrames) frames (\(pct)%)\n", stderr)
    }
}

input.markAsFinished()
let sema = DispatchSemaphore(value: 0)
writer.finishWriting {
    sema.signal()
}
sema.wait()

if writer.status == .completed {
    print("Successfully encoded \(frameIdx) frames to GasFlow_SaaS_Ad_Final.mp4")
} else {
    print("Encoding failed: \(String(describing: writer.error))")
    exit(1)
}
