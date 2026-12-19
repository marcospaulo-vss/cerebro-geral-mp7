// swift-tools-version: 5.10
import PackageDescription

let package = Package(
    name: "parakeet-server",
    platforms: [.macOS(.v14)],
    dependencies: [
        .package(url: "https://github.com/FluidInference/FluidAudio.git", revision: "a4a2679591e9c9c2fa73c417f60c5cdc1930bdfb")
    ],
    targets: [
        .executableTarget(
            name: "parakeet-server",
            dependencies: [.product(name: "FluidAudio", package: "FluidAudio")],
            path: "Sources"
        )
    ]
)
