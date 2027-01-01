# ScreenTransporter — HTTPS Internet Edition

**Live screen and system audio, directly from a Windows PC to another PC, Android smartphone or iPhone over HTTPS. No middleman streaming service.**

ScreenTransporter turns your computer into a live Internet broadcasting station for one remote viewer. Select a screen region, send the viewer your HTTPS address, and share the experience as you move between sources. The host PC is the media server; the viewer watches without controlling the desktop.

[Public website](https://jim-dc95811.github.io/The-Internet-ScreenTransporter/) · **[Meet V6 in 45 seconds — YouTube Short](https://www.youtube.com/shorts/2NiMAklO0_U)** · [Watch the full demonstration: Screen Sharing Directly Across the Raw Internet](https://www.youtube.com/watch?v=Bx08G0elVgY) · [Installation and user manuals](#documentation) · [Developer notes](docs/DEVELOPMENT.md) · [AI orientation guide](docs/AI_ORIENTATION.md) · [Official V6 release](https://github.com/Jim-dc95811/The-Internet-ScreenTransporter/releases/tag/ST-PortV6)

## Contributors and acknowledgments

- **Jim Gaddy** ([Jim-dc95811](https://github.com/Jim-dc95811)) — project creator and owner; system design, operational testing, release approval and direction.
- **ChatGPT (OpenAI)** — AI-assisted contributor under Jim's direction, supporting software development, technical analysis, documentation, diagrams, publication verification and V6 release preparation. Jim conducted the real-world tests and approved the releases.

## Download V6 — Windows x64

| Package | Role | Download |
| --- | --- | --- |
| Broadcaster | Captures, encodes and serves the live stream | [ScreenTransporter IE-Broadcaster.zip](https://drive.google.com/file/d/1_z8nhFcJjsDbXNSYUHfzckIvL-Qz8lVw/view?usp=drivesdk) (161.2 MB) |
| Receiver | Dedicated viewer; optional for browser viewing | [ScreenTransporter IE-Receiver.zip](https://drive.google.com/file/d/1xLPqwHbcrmji1l5jI3PY6uPCGDD--Ohv/view?usp=drivesdk) (270.3 MB) |

**Both packages are self-contained. No separate Python or FFmpeg installation is required.** Extract the complete ZIP into a new folder and launch its Start batch file. The broadcaster includes FFmpeg/FFprobe; the receiver includes its own player. The [Google Drive distribution folder](https://drive.google.com/drive/folders/1e1DSJFpw9QCjGe1qjbKJF2C6eap8ToZT) contains the verified packages and manuals.

V6 was approved on December 31, 2026. The broadcaster ZIP is byte-identical to the field-tested `ST-PortV6.zip` (161,164,431 bytes; SHA-256 `675d7dcc21a55dd9836dc5e38a30f99a59f3e47d80085276f0073ebb3b3b2d09`); the dedicated receiver is unchanged. See [release history and checksums](docs/BASELINE.md), the [publication inventory (both ZIPs and all 17 PDFs)](docs/PUBLICATION.md), or [CHANGELOG.md](CHANGELOG.md).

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
- **Playback:** One logical viewer, independently adjustable 5 / 10 / 20-second buffer in the dedicated receiver and desktop, Android and iPhone browser viewing. Start with 20 seconds for Internet viewing. No LAN group playback clock.
- **Data:** No routine recording of media by ScreenTransporter; standard browsers retain their normal cache and history. No remote desktop control.
- **Certificate trust:** The dedicated receiver learns and remembers the broadcaster certificate after the first successful service check. PC mode uses the original V3 host leaf; Android / iPhone mode uses the original V4 local CA and IP-specific server leaf. The browser viewer receives the corresponding public `.cer`; the private key stays on the broadcaster. A port change alone does not require a new certificate for the same IP and certificate. TLS protects the connection; the viewer lease restricts concurrency, not individual viewer identity.

### Two ways to watch

At broadcaster startup, choose **PC (V3)** for the dedicated receiver or desktop Edge/Chrome, or **Android / iPhone (V4)** for Android Chrome or iPhone Safari. The V3/V4 labels identify the underlying certificate methods; the broadcaster is V6 in either mode. The same listening port and port forward work in either mode. Restart the broadcaster to change certificate mode and export the matching public certificate. Install certificates only from a broadcaster you trust; share no private keys.

1. **Dedicated receiver (PC mode):** Enter the complete HTTPS address supplied by the broadcaster; connect and select the playback buffer under Controls & information.
2. **Standard browser:** For a desktop PC, save the supplied PC .cer and import it in Edge/Chrome Certificate Manager under Trusted Certificates. Then open the HTTPS address. Follow the [illustrated Edge and Chrome certificate guide](https://drive.google.com/file/d/1ARLgYSLLgRGfO2TvDKhN7_OpnhoRImm2/view?usp=drivesdk).

For Android Chrome, save the supplied `<IP>-Android-CA.cer` file in Downloads. Open Android Settings, search for Install a certificate, select CA certificate, and install the supplied file. Open the HTTPS link in Chrome. Select 5/10/20 seconds in Controls & information; 20 is recommended. See the [receiver installation manual](https://drive.google.com/file/d/1YtnAFewzb55LXnEOWW8wKxPp3r3704hp/view?usp=drivesdk).

For iPhone, choose the same mobile mode and install the supplied public CA. Open the .cer from Files (USB-C flash drive was the tested transfer method), install the downloaded profile, then enable full trust under Settings → General → About → Certificate Trust Settings. Restart Safari, open the HTTPS link, choose the recommended 20-second buffer and tap Play with sound if prompted. See the [V6 iPhone test and certificate guide](https://drive.google.com/file/d/1pEj_KszxV-dpj17bh-nY3iQq4IsgxXH-/view?usp=drivesdk). iPhone viewing is supported in **Safari only**.

V5 desktop Edge and Moto G Android Chrome playback were field-tested successfully. Desktop Chrome certificate import was demonstrated previously. V6 iPhone Safari playback and continued burn-in were reported successful by Jim, who approved V6. To switch viewers, close the active receiver or tab and wait about 20 seconds after its last request. V6 retains the PC/Android paths; a separate physical-device V6 regression test and a measured iPhone endurance duration were not reported.

## Tested across independent ISPs

On December 27, 2026, Jim reported perfect operation, excellent video quality and good A/V synchronization over a fiber-to-Starlink connection. Satellite service was simply convenient for testing two providers at one location; ordinary land-based ISPs work with suitable connectivity.

| Recorded checkpoint | On-air time | Published | Viewers |
| --- | ---: | ---: | ---: |
| Original Direct Edition | 57:03 | 837.6 MB | 1 |
| Selectable-port follow-up | 53:38 | 783.0 MB | 1 |
| V3 with browser/certificate support, December 28 | 2:43:52 | 2163.0 MB | 1 |

On December 31, Jim reported excellent, synchronized Android playback and continued perfect operation, and approved V5. A 15.531-second capture contained 7,528,981 unique outbound encrypted TCP payload bytes and 485 fully reassembled TLS records; the selected flow lasted 14.146 s (4.258 Mbps), with no TCP resets or zero-window events. See the Technical Reference for the scope and interpretation.

These are broadcaster dashboard checkpoints and operator observations, not independent measurements of uninterrupted receiver uptime or a guarantee on every Internet connection. During burn-in, viewing felt like direct playback rather than a screen capture, while in-stream A/V synchronization was preserved. The [Theory of Operation](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk) records the field test and network design.

On December 31, Jim reported successful iPhone Safari video playback and continued excellent operation during V6 burn-in; he approved the release. The browser retains MediaSource first and adds a supported WebKit ManagedMediaSource fallback. The same V4 CA, encoder, TLS, selected TCP port and dedicated receiver are retained.

## Source and build

| Directory | Contents |
| --- | --- |
| [`source/v6-broadcaster/`](source/v6-broadcaster/) | Exact V6 application files and per-file SHA-256 manifest from the approved archive. |
| [`source/v5-broadcaster/`](source/v5-broadcaster/) | Historical V5 application files, launcher, artwork and notices extracted from the tested distribution, with a per-file hash manifest. |
| [`source/v3-broadcaster/`](source/v3-broadcaster/) | Historical V3 source snapshot. |
| [`broadcaster/`](broadcaster/) | Historical Direct Edition capture, encoding, serving, native audio helper and regression tests. |
| [`receiver/`](receiver/) | Original receiver source, including the HTTPS adapter and native CEF viewer. The official receiver ZIP is unchanged. |
| [`docs/`](docs/) | Public site, baseline and dependencies documentation, FFmpeg notices. |
| [`tools/verify_v6_source.py`](tools/verify_v6_source.py) | Exact V6 file integrity and syntax checks. V3 and V5 verification are retained separately. |

The original [Windows build workflow](.github/workflows/windows.yml) is preserved for historical reproducibility of the Direct Edition, not a V6 packaging workflow. It does **not** recreate the V6 archive as-is. For the precise release lineage, verification commands and build context, see [Developer notes](docs/DEVELOPMENT.md) and [tested source baseline](docs/BASELINE.md). The official downloads remain the tested archives, not a new rebuild.

## Documentation

The manuals and reference PDFs reflect the official V6 release and were reviewed December 31, 2026. The installation and user manuals are separate for each role. The documents are maintained in Google Drive; the links below point to the current PDFs. The [publication inventory](docs/PUBLICATION.md) lists the stable Drive IDs and exact SHA-256 values for every public file.

| | Installation | Operation |
| --- | --- | --- |
| Broadcaster | [Installation Manual (PDF)](https://drive.google.com/file/d/1_WHfLyO--NWKA-PrGUA4UojT8VjGh4EQ/view?usp=drivesdk) | [User Manual (PDF)](https://drive.google.com/file/d/1KHzNITYeAokq82JU2VgcUk-rQDMUb58D/view?usp=drivesdk) |
| Receiver | [Installation Manual (PDF)](https://drive.google.com/file/d/1YtnAFewzb55LXnEOWW8wKxPp3r3704hp/view?usp=drivesdk) | [User Manual (PDF)](https://drive.google.com/file/d/1Z1V54SIZ366r0nr2agcbbUHJS2cHNz8I/view?usp=drivesdk) |

- [V6 iPhone Test and Certificate Guide (PDF)](https://drive.google.com/file/d/1pEj_KszxV-dpj17bh-nY3iQq4IsgxXH-/view?usp=drivesdk)
- [Illustrated Edge and Chrome Certificate Guide (PDF)](https://drive.google.com/file/d/1ARLgYSLLgRGfO2TvDKhN7_OpnhoRImm2/view?usp=drivesdk)
- [Theory of Operation — V6, rev. 1.5 (PDF)](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk)
- [Technical Reference — V6, rev. 1.8 (PDF)](https://drive.google.com/file/d/1EqYbA7xCrGtzso8cSfe28_HvOeeNFoTD/view?usp=drivesdk)
- [V6 Software Assessment (PDF)](https://drive.google.com/file/d/14l0DG1miZ8qV3VkaDOCpFK8HMsf36s8a/view?usp=drivesdk) — software and dependency inventory, system and network requirements, security assessment, and recommended operation: select one unused public port between sessions, disable the router forwarding rule when not in use, and close the broadcaster.
- [V6 AI Orientation and Engineering Guide (Markdown)](docs/AI_ORIENTATION.md) · [Printable PDF](https://drive.google.com/file/d/1oeOdQM8ye2eYKuHbKvJrFjftC6rVfkCN/view?usp=drivesdk) — a starting point for new AI-assisted engineering sessions: baseline, architecture, source map, security boundaries, verification and publication workflow.
- [Direct HTTPS Connection Diagram (PDF)](https://drive.google.com/file/d/1HCoc0HZdimxAJl3RQCEqvji9JHcxGu3q/view?usp=drivesdk)
- [V6 Cellular Connection Diagram (printable PDF)](https://drive.google.com/file/d/1bVT6jIPTIJp4gkYGlYgjJvuOEjU2DC_y/view?usp=drivesdk)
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
