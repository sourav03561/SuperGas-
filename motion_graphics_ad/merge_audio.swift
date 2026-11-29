import AVFoundation
import Foundation

let videoUrl = URL(fileURLWithPath: "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_Final.mp4")
let audioUrl = URL(fileURLWithPath: "/Users/soravsarkar/Downloads/a.mp3")
let outputUrl = URL(fileURLWithPath: "/Users/soravsarkar/Desktop/SuperGas-/motion_graphics_ad/GasFlow_SaaS_Ad_With_Music.mp4")

try? FileManager.default.removeItem(at: outputUrl)

let videoAsset = AVURLAsset(url: videoUrl)
let audioAsset = AVURLAsset(url: audioUrl)

let comp = AVMutableComposition()

guard let compVideoTrack = comp.addMutableTrack(withMediaType: .video, preferredTrackID: kCMPersistentTrackID_Invalid),
      let sourceVideoTrack = videoAsset.tracks(withMediaType: .video).first else {
    fputs("Failed to get video track\n", stderr)
    exit(1)
}

let videoDuration = videoAsset.duration
let videoTimeRange = CMTimeRange(start: .zero, duration: videoDuration)

do {
    try compVideoTrack.insertTimeRange(videoTimeRange, of: sourceVideoTrack, at: .zero)
} catch {
    fputs("Error inserting video: \(error)\n", stderr)
    exit(1)
}

guard let compAudioTrack = comp.addMutableTrack(withMediaType: .audio, preferredTrackID: kCMPersistentTrackID_Invalid),
      let sourceAudioTrack = audioAsset.tracks(withMediaType: .audio).first else {
    fputs("Failed to get audio track\n", stderr)
    exit(1)
}

let audioTimeRange = CMTimeRange(start: .zero, duration: videoDuration)

do {
    try compAudioTrack.insertTimeRange(audioTimeRange, of: sourceAudioTrack, at: .zero)
} catch {
    fputs("Error inserting audio: \(error)\n", stderr)
    exit(1)
}

// Add smooth fade-out to audio in the last 1.5 seconds
let audioMix = AVMutableAudioMix()
let audioParams = AVMutableAudioMixInputParameters(track: compAudioTrack)
let fadeStartTime = CMTime(seconds: videoDuration.seconds - 1.5, preferredTimescale: 600)
let fadeDuration = CMTime(seconds: 1.5, preferredTimescale: 600)
let fadeTimeRange = CMTimeRange(start: fadeStartTime, duration: fadeDuration)
audioParams.setVolumeRamp(fromStartVolume: 1.0, toEndVolume: 0.0, timeRange: fadeTimeRange)
audioMix.inputParameters = [audioParams]

guard let exportSession = AVAssetExportSession(asset: comp, presetName: AVAssetExportPresetHighestQuality) else {
    fputs("Failed to create export session\n", stderr)
    exit(1)
}

exportSession.outputURL = outputUrl
exportSession.outputFileType = .mp4
exportSession.audioMix = audioMix

let sema = DispatchSemaphore(value: 0)
exportSession.exportAsynchronously {
    sema.signal()
}
sema.wait()

if exportSession.status == .completed {
    print("Export completed successfully: \(outputUrl.path)")
} else {
    print("Export failed: \(String(describing: exportSession.error))")
    exit(1)
}
