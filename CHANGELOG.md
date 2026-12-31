# Changelog

This records the public Internet Edition releases. The LAN Edition has a separate history.

## Documentation refresh — December 31, 2026

The official V3 release is unchanged. The [current technical reference, theory of operation and four role-specific manuals](https://drive.google.com/drive/folders/1dqwjzzRjgIbLPIz5PY9-HoBmVSh1RVVK) now describe the tested V3 distribution, certificate export, both viewing paths and matching port setup. Historical field evidence is retained, including the December 28 dashboard checkpoint (2:43:52 on air, 2,163 MB published, one viewer, TCP 49888).

## V3 — December 28, 2026 (current)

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
