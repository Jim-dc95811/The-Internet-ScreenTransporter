# Changelog

This records the public Internet Edition releases. The LAN Edition has a separate history.

## V6 — December 31, 2026 (current)

- Adds iPhone Safari viewing through a supported WebKit ManagedMediaSource fallback while retaining standard MediaSource first.
- Startup receiving-device choice is PC (V3) or Android / iPhone (V4). Android Chrome and iPhone Safari use the same public CA certificate; the dedicated receiver and desktop Edge/Chrome use PC mode.
- Preserves the one HTTPS listener, selectable TCP ports, 720p/30 FPS VP8/Opus WebM, 5/10/20-second buffer, existing dedicated receiver and LAN Edition.
- Jim confirmed iPhone Safari video playback and continued excellent operation during burn-in and approved V6. No separate physical-device V6 PC/Android regression check or measured iPhone endurance duration was reported.
- [Official broadcaster download](https://drive.google.com/file/d/1_z8nhFcJjsDbXNSYUHfzckIvL-Qz8lVw/view?usp=drivesdk) — exact tested archive, 161,164,431 bytes; SHA-256 `675d7dcc21a55dd9836dc5e38a30f99a59f3e47d80085276f0073ebb3b3b2d09`. Trial wording within the archive is retained to preserve tested bytes.
- [iPhone test and certificate guide](https://drive.google.com/file/d/1pEj_KszxV-dpj17bh-nY3iQq4IsgxXH-/view?usp=drivesdk) and [V6 source provenance](docs/BASELINE.md).

## V5 — December 31, 2026 (superseded)

- Adds the startup **PC (V3)** / **Android (V4)** receiving-device selection, retaining the original certificate implementations.
- Uses one HTTPS listener and the same selectable TCP port in either mode. Restart the broadcaster to switch modes.
- PC exports the public host leaf `<IP>.cer`; Android exports the public CA `<IP>-Android-CA.cer`. Only the public certificate is shared.
- Official V5 field tests: desktop Edge and Chrome on Moto G Android succeeded; continued Android burn-in was reported perfect and V5 was approved December 31.
- Dedicated receiver, media pipeline, selectable 5/10/20-second buffers, single-viewer operation and LAN Edition are unchanged.
- Historical tested ST-PortV5.zip — exact tested archive, 161,164,488 bytes. SHA-256: `de41a9ee0f8fd694d711c3b61a7fc455090b19c26e6f8a1daa9f9f9da630a6dc`.
- [Current literature](https://drive.google.com/drive/folders/1dqwjzzRjgIbLPIz5PY9-HoBmVSh1RVVK) documents both certificate modes and the Android capture evidence. See [source provenance](docs/BASELINE.md).

## V3 — December 28, 2026 (superseded)

- Retains selectable listening and advertised TCP ports (49152–65535).
- Enables standard-browser viewing using the broadcaster's public TLS certificate and automatic one-viewer session handling.
- Adds **Export Public Certificate** to save a shareable DER `.cer` file.
- Preserves the dedicated receiver, media pipeline, independent 5/10/20-second playback buffer in both viewing paths, and A/V synchronization.
- Bundles FFmpeg and FFprobe; no separate Python installation or normal first-launch encoder download is needed.
- Field-tested successfully with Microsoft Edge; Chrome certificate import demonstrated, Chrome/Firefox playback not yet confirmed.
- Official broadcaster ZIP is the exact tested ST-PortV3 archive. See [release checksums](docs/BASELINE.md).

## Selectable-port release — December 27, 2026 (superseded)

- Replaces the fixed listener with selectable private-use ports.
- Supports separate advertised external and listening ports.
- Approved after successful live testing. Dedicated receiver remains compatible with complete HTTPS addresses.

## Original HTTPS Internet Direct Edition — December 27, 2026 (historical)

- Direct PC-to-PC HTTPS streaming to one dedicated receiver, with no third-party media relay.
- 720p/30 FPS VP8 + Opus in a WebM stream, independent 5/10/20-second buffer and endpoint certificate trust.
- Successfully field-tested across fiber and Starlink. Original broadcaster used TCP 8834 and a pinned first-launch FFmpeg setup.

See [baseline and provenance](docs/BASELINE.md) for original artifact IDs, checksums and field-test evidence.
