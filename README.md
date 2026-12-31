# ScreenTransporter — HTTPS Internet Edition

**Live screen and system audio, directly from one Windows PC to another over HTTPS. No middleman streaming service.**

ScreenTransporter turns your computer into a live Internet broadcasting station for one remote viewer. Select a screen region, send the viewer your HTTPS address, and share the experience as you move between sources. The host PC is the media server; the viewer watches without controlling the desktop.

[Public website](https://jim-dc95811.github.io/The-Internet-ScreenTransporter/) · [Watch the demonstration: Screen Sharing Directly Across the Raw Internet](https://www.youtube.com/watch?v=Bx08G0elVgY) · [Installation and user manuals](#documentation) · [Developer notes](docs/DEVELOPMENT.md) · [Official V3 release](https://github.com/Jim-dc95811/The-Internet-ScreenTransporter/releases/tag/ST-PortV3)

## Download V3 — Windows x64

| Package | Role | Download |
| --- | --- | --- |
| Broadcaster | Captures, encodes and serves the live stream | [ScreenTransporter IE-Broadcaster.zip](https://drive.google.com/file/d/1_z8nhFcJjsDbXNSYUHfzckIvL-Qz8lVw/view?usp=drivesdk) (161.2 MB) |
| Receiver | Dedicated viewer; optional if using Edge/Chrome | [ScreenTransporter IE-Receiver.zip](https://drive.google.com/file/d/1xLPqwHbcrmji1l5jI3PY6uPCGDD--Ohv/view?usp=drivesdk) (270.3 MB) |

**Both packages are self-contained. No separate Python or FFmpeg installation is required.** Extract the complete ZIP into a new folder and launch its Start batch file. The broadcaster includes FFmpeg/FFprobe; the receiver includes its own player. The [Google Drive distribution folder](https://drive.google.com/drive/folders/1e1DSJFpw9QCjGe1qjbKJF2C6eap8ToZT) contains the verified packages and manuals.

V3 was released on December 28, 2026. The broadcaster ZIP is byte-identical to the field-tested `ST-PortV3.zip`; the dedicated receiver is unchanged. See [release history and checksums](docs/BASELINE.md) or [CHANGELOG.md](CHANGELOG.md).

## How it works

```text
Conventional: Broadcaster → Internet → Streaming platform → Internet → Viewer

ScreenTransporter:
                direct HTTPS / TLS
Broadcaster ───────────────────────────────────► Viewer
capture + encode + encrypt       decrypt + buffer + play
```

The viewer initiates the connection. The host's router forwards the selected external TCP port to the broadcaster's private IP and listening port. Choose an unused port during installation; using the same number for both ports is simplest, but translation is supported. The host requires a reachable public IPv4 address (dynamic is fine); the receiver does not need port forwarding. Carrier-grade NAT or upstream filtering can prevent inbound connections to the host.

- **Media:** 720p / 30 FPS, VP8 video + Opus audio, timestamped WebM.
- **Transport:** HTTPS/TLS over TCP; endpoint encryption and decryption, no external media relay or signaling service.
- **Ports:** Selectable listening and advertised TCP ports, 49152–65535; default broadcaster listener 64444. Send the complete HTTPS address to the viewer.
- **Playback:** One logical viewer, independently adjustable 5 / 10 / 20-second buffer in both viewing options. Start with 20 seconds for Internet viewing. No LAN group playback clock.
- **Data:** No routine recording of media by ScreenTransporter; standard browsers retain their normal cache and history. No remote desktop control.
- **Certificate trust:** The dedicated receiver learns and remembers the broadcaster certificate after the first successful service check. Edge/Chrome use the exported public `.cer`; the private key stays on the broadcaster. A port change alone does not require a new certificate for the same IP and certificate. TLS protects the connection; the viewer lease restricts concurrency, not individual viewer identity.

### Two ways to watch

1. **Dedicated receiver:** Enter the complete HTTPS address supplied by the broadcaster; connect and select the playback buffer under Controls & information.
2. **Standard browser:** Save the public certificate sent with the invitation, open the browser's Certificate Manager, import it under Trusted Certificates, then open the HTTPS address in that same browser. The same adjustable buffer is available. Follow the [illustrated Edge and Chrome certificate guide](https://drive.google.com/file/d/1ARLgYSLLgRGfO2TvDKhN7_OpnhoRImm2/view?usp=drivesdk).

Microsoft Edge playback and V3 certificate export were field-tested successfully. Chrome certificate import was demonstrated; Chrome and Firefox playback have not been confirmed. Use the full HTTPS address and the matching certificate provided by your broadcaster.

## Tested across independent ISPs

On December 27, 2026, Jim reported perfect operation, excellent video quality and good A/V synchronization over a fiber-to-Starlink connection. Satellite service was simply convenient for testing two providers at one location; ordinary land-based ISPs work with suitable connectivity.

| Recorded checkpoint | On-air time | Published | Viewers |
| --- | ---: | ---: | ---: |
| Original Direct Edition | 57:03 | 837.6 MB | 1 |
| Selectable-port follow-up | 53:38 | 783.0 MB | 1 |
| V3 with browser/certificate support, December 28 | 2:43:52 | 2163.0 MB | 1 |

These are broadcaster dashboard checkpoints and operator observations, not independent measurements of uninterrupted receiver uptime or a guarantee on every Internet connection. During burn-in, viewing felt like direct playback rather than a screen capture, while in-stream A/V synchronization was preserved. The [Theory of Operation](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk) records the field test and network design.

## Source and build

| Directory | Contents |
| --- | --- |
| [`source/v3-broadcaster/`](source/v3-broadcaster/) | Exact first-party application files, launcher, artwork and notices extracted from the verified V3 distribution, with a per-file hash manifest. |
| [`broadcaster/`](broadcaster/) | Historical Direct Edition capture, encoding, serving, native audio helper and regression tests. |
| [`receiver/`](receiver/) | Original receiver source, including the HTTPS adapter and native CEF viewer. The official receiver ZIP is unchanged. |
| [`docs/`](docs/) | Public site, baseline and dependencies documentation, FFmpeg notices. |
| [`tools/verify_v3_source.py`](tools/verify_v3_source.py) | Lightweight source-integrity and syntax checks; optional local smoke checks. |

The original [Windows build workflow](.github/workflows/windows.yml) is preserved for historical reproducibility of the Direct Edition, not a V3 packaging workflow. It does **not** recreate the V3 archive as-is. For the precise release lineage, verification commands and build context, see [Developer notes](docs/DEVELOPMENT.md) and [tested source baseline](docs/BASELINE.md). The official downloads remain the tested archives, not a new rebuild.

## Documentation

The manuals and reference PDFs reflect the official V3 release and were reviewed December 31, 2026. The installation and user manuals are separate for each role. The documents are maintained in Google Drive; the links below point to the current PDFs.

| | Installation | Operation |
| --- | --- | --- |
| Broadcaster | [Installation Manual (PDF)](https://drive.google.com/file/d/1_WHfLyO--NWKA-PrGUA4UojT8VjGh4EQ/view?usp=drivesdk) | [User Manual (PDF)](https://drive.google.com/file/d/1KHzNITYeAokq82JU2VgcUk-rQDMUb58D/view?usp=drivesdk) |
| Receiver | [Installation Manual (PDF)](https://drive.google.com/file/d/1YtnAFewzb55LXnEOWW8wKxPp3r3704hp/view?usp=drivesdk) | [User Manual (PDF)](https://drive.google.com/file/d/1Z1V54SIZ366r0nr2agcbbUHJS2cHNz8I/view?usp=drivesdk) |

- [Illustrated Edge and Chrome Certificate Guide (PDF)](https://drive.google.com/file/d/1ARLgYSLLgRGfO2TvDKhN7_OpnhoRImm2/view?usp=drivesdk)
- [Theory of Operation — V3, rev. 1.1 (PDF)](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk)
- [Technical Reference — V3, rev. 1.4 (PDF)](https://drive.google.com/file/d/1EqYbA7xCrGtzso8cSfe28_HvOeeNFoTD/view?usp=drivesdk)
- [Direct HTTPS Connection Diagram (PDF)](https://drive.google.com/file/d/1HCoc0HZdimxAJl3RQCEqvji9JHcxGu3q/view?usp=drivesdk)
- [12-Step Connection Process (PDF)](https://drive.google.com/file/d/1-m8zCfl7vxNPThaZv-YD6rXn9o8n1dWQ/view?usp=drivesdk) · [Widescreen (PDF)](https://drive.google.com/file/d/1OvfhSzn3j38vJDuWoNUWTreyZtPAxDJu/view?usp=drivesdk)
- [Privacy and Data Handling (PDF)](https://drive.google.com/file/d/1UN6WmlAuqPAd0YBZqwgewFqz8R6PUdGB/view?usp=drivesdk)
- [Applications and Use Cases (PDF)](https://drive.google.com/file/d/1QRtlZcXo46QWV_bBGyYsNDrMvmWagHdF/view?usp=drivesdk)
- [Comparison and Differentiation (PDF)](https://drive.google.com/file/d/1usGdrmvXpYRwEYgkj_dHe73mUeL9_p5R/view?usp=drivesdk)
- [All manuals and documentation (Google Drive)](https://drive.google.com/drive/folders/1dqwjzzRjgIbLPIz5PY9-HoBmVSh1RVVK)

## License and third-party components

The project source is [MIT licensed](LICENSE). Bundled third-party components retain their own licenses; the Gyan FFmpeg 9.1 Essentials tools are GPLv3. See [dependency and distribution notes](docs/DEPENDENCIES.md), [FFmpeg license](docs/third-party/ffmpeg/LICENSE.txt), [vendor build information](docs/third-party/ffmpeg/BUILD-README.txt) and [pinned upstream source](https://github.com/FFmpeg/FFmpeg/commit/74e4393595).

For reports or proposed improvements, see [Contributing](CONTRIBUTING.md).

## Related project

[ScreenTransporter LAN Edition](https://jim-dc95811.github.io/The_ScreenTransporter/) is a separate project for multiple viewers on a local network. The Internet Edition does not replace the LAN release.
