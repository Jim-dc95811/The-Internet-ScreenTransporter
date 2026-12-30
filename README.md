# ScreenTransporter HTTPS Internet Edition

Play a video on your computer while someone else watches it over the Internet, directly from PC to PC using HTTPS, without a separate streaming server service.

ScreenTransporter HTTPS Internet Edition is a free Windows software package that turns a computer into its own Internet broadcasting station. The originating PC captures a selected desktop region and audio; one viewer plays the presentation over a direct HTTPS connection, using the dedicated receiver or Microsoft Edge.

## What makes the Internet Edition different?

- Selectable broadcaster TCP listening and advertised ports in the private-use range (49152–65535); default listener 64444. The receiver accepts the complete HTTPS endpoint without changes.
- No static public IP required. A dynamically assigned, reachable public IPv4 address works; if it changes, update the broadcaster's advertised address, share the new HTTPS endpoint and reconnect. Carrier-grade NAT or upstream restrictions may prevent incoming connections.
- One viewer at a time; both the dedicated receiver and Edge/Chrome offer the same independent 5, 10 or 20 second playback buffer. **20 seconds is recommended for Internet viewing** to allow the most headroom for temporary delivery variation.
- No LAN group playback clock: the one Internet receiver controls its buffer and playback timeline independently. During burn-in, Jim reported viewing that felt like direct media playback rather than screen capture; the original capture/encode pipeline and intra-stream audio/video synchronization remain. This is an operator observation, not a measured performance comparison.
- 720p / 30 FPS VP8 video and Opus audio in a single timestamped WebM stream.
- Automatic broadcaster certificate memory in the dedicated receiver with no manual pairing code.
- V3 adds **Export Public Certificate** (.cer) and supports viewing in Microsoft Edge after certificate import. Chrome certificate import was demonstrated; Chrome and Firefox playback remain unconfirmed.
- No third-party media relay, external signaling service, streaming account, or remote desktop control.
- No routine recording of the media stream by ScreenTransporter; browsers maintain their own cache and history.

The [comparison and differentiation PDF](https://drive.google.com/file/d/1usGdrmvXpYRwEYgkj_dHe73mUeL9_p5R/view?usp=drivesdk) compares nine alternatives, including XL Screen Streamer, OBS + VLC, Sunshine + Moonlight, NCH ScreenStream, OBS + MediaMTX and WebRTC-based tools. Direct streaming is an established capability, but no verified turnkey match for the whole ScreenTransporter workflow was found in the documentation review. This is not a worldwide-first claim or a hands-on benchmark.

The broadcaster PC encrypts its outgoing media with HTTPS/TLS. The viewing PC decrypts it locally before playback. There is no third-party media relay or intermediary TLS termination; ordinary routers and Internet providers carry encrypted traffic. Network addresses and traffic volumes may still be visible. The Internet Edition does not authenticate individual viewers; the one-receiver lease is a concurrency control, not a password. Use non-sensitive media for openly reachable tests and make the service unavailable when no longer needed.

## Field test: December 27, 2026

A fiber-connected broadcaster successfully delivered a live presentation to a Starlink-connected receiver. These were two independent Internet providers available at the same test location; satellite service is not required. The direct design also applies between ordinary land-based ISPs with suitable connectivity. Jim reported **perfect operation, amazing video quality and good audio/video synchronization**. The broadcaster screenshot showed 11 minutes 22 seconds on air, 141.6 MB published and one viewer. A separate 20.35-second capture corroborated sustained bidirectional TCP activity. At a later recorded check, the broadcaster showed **57 minutes 3 seconds on air, 837.6 MB published and one viewer**, and Jim reported continued perfect behavior.

Following the successful fixed-port test, Jim reported continued perfect behavior with the selectable-port build. The later selectable-port checkpoint showed 53 minutes 38 seconds on air, 783.0 MB published and one viewer. The exact ST-Port.zip he tested was approved for public release on December 27, 2026. The observations are not a universal network-performance guarantee.

## V3 release — December 28, 2026

Jim confirmed that V3's public certificate export worked and Microsoft Edge played the stream successfully. The Chrome screenshot demonstrates successful certificate import, not yet confirmed playback. V3 retains selectable ports and one-viewer operation. Its public certificate is shareable; its private key stays on the broadcaster. A change of port alone does not require a different certificate if the IP and certificate remain the same. The dedicated receiver ZIP is unchanged. Both viewing options provide the same Playback buffer dropdown under Controls & information (20 seconds recommended).

## Documentation

- [Public website](https://jim-dc95811.github.io/The-Internet-ScreenTransporter/)

- [Broadcaster User Manual (PDF)](https://drive.google.com/file/d/1KHzNITYeAokq82JU2VgcUk-rQDMUb58D/view?usp=drivesdk) — startup, port settings, broadcast operation, viewing invitations and shutdown.
- [Receiver User Manual (PDF)](https://drive.google.com/file/d/1Z1V54SIZ366r0nr2agcbbUHJS2cHNz8I/view?usp=drivesdk) — dedicated receiver and Edge/Chrome playback, buffering and controls.
- [Broadcaster Installation Manual (PDF)](https://drive.google.com/file/d/1_WHfLyO--NWKA-PrGUA4UojT8VjGh4EQ/view?usp=drivesdk) — software installation, port selection and host port forwarding.
- [Receiver Installation Manual (PDF)](https://drive.google.com/file/d/1YtnAFewzb55LXnEOWW8wKxPp3r3704hp/view?usp=drivesdk) — dedicated receiver installation or illustrated Edge/Chrome certificate installation.
- [Theory of Operation (PDF, V3 update)](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk)
- [Technical Reference (PDF, V3 update)](https://drive.google.com/file/d/1EqYbA7xCrGtzso8cSfe28_HvOeeNFoTD/view?usp=drivesdk)
- [Privacy and Data Handling (PDF)](https://drive.google.com/file/d/1UN6WmlAuqPAd0YBZqwgewFqz8R6PUdGB/view?usp=drivesdk)
- [Applications and Use Cases (PDF)](https://drive.google.com/file/d/1QRtlZcXo46QWV_bBGyYsNDrMvmWagHdF/view?usp=drivesdk)
- [Comparison and Differentiation (PDF, V3 update)](https://drive.google.com/file/d/1usGdrmvXpYRwEYgkj_dHe73mUeL9_p5R/view?usp=drivesdk)
- [Illustrated Edge and Chrome Certificate Guide (PDF)](https://drive.google.com/file/d/1ARLgYSLLgRGfO2TvDKhN7_OpnhoRImm2/view?usp=drivesdk)
- [Direct HTTPS Connection Diagram (PDF)](https://drive.google.com/file/d/1HCoc0HZdimxAJl3RQCEqvji9JHcxGu3q/view?usp=drivesdk)
- [12-Step Connection Process (PDF)](https://drive.google.com/file/d/1-m8zCfl7vxNPThaZv-YD6rXn9o8n1dWQ/view?usp=drivesdk)
- [12-Step Connection Process — Widescreen (PDF)](https://drive.google.com/file/d/1OvfhSzn3j38vJDuWoNUWTreyZtPAxDJu/view?usp=drivesdk)
- [All manuals and documentation (Google Drive)](https://drive.google.com/drive/folders/1dqwjzzRjgIbLPIz5PY9-HoBmVSh1RVVK)
- [Tested source baseline and build provenance](docs/BASELINE.md)
- [Dependencies and distribution notes](docs/DEPENDENCIES.md)

## Current Windows x64 packages — V3 release

[Internet Edition Google Drive — both ZIP packages and documentation](https://drive.google.com/drive/folders/1e1DSJFpw9QCjGe1qjbKJF2C6eap8ToZT)

- [ScreenTransporter IE-Broadcaster.zip (selectable ports and public certificate export; FFmpeg included, 161.2 MB)](https://drive.google.com/file/d/1_z8nhFcJjsDbXNSYUHfzckIvL-Qz8lVw/view?usp=drivesdk)
- [ScreenTransporter IE-Receiver.zip (verified original build, Google Drive)](https://drive.google.com/file/d/1xLPqwHbcrmji1l5jI3PY6uPCGDD--Ohv/view?usp=drivesdk)

**Both packages are self-contained. No separate Python installation is required on either PC.** Each Start batch file launches Python directly from its own extracted `system` folder. The broadcaster includes the encoder tools; the receiver includes the dedicated media player. Extract each complete ZIP into its own new folder and double-click its Start batch file. Do not extract over a LAN or older Internet Edition installation. ScreenTransporter IE-Broadcaster.zip is the byte-identical archive field-tested by Jim under its original name ST-PortV3.zip, with FFmpeg and FFprobe included. Extract into a new folder and run Start.bat. No first-launch encoder download is needed. The earlier experiment label remains inside the unchanged archive. The receiver archive is unchanged. The historical source baseline records the original test archives; the current broadcaster contains the released application source in its system folder.

Current broadcaster SHA-256: `2d37162e622cbfd767dc097af4d48fec466059b72bcdb9d2b1757bae5515a675`.

Current receiver SHA-256: `3d7482fc084d91b5b44ab5d5053c4be358cc0ddf9f2847f6f14268d63832d82f`.

The bundled dependency notices remain in their respective packages. The included Gyan FFmpeg 9.1 Essentials tools are GPLv3; see the [pinned upstream FFmpeg source](https://github.com/FFmpeg/FFmpeg/commit/74e4393595), [GPLv3 license](docs/third-party/ffmpeg/LICENSE.txt), [vendor build information](docs/third-party/ffmpeg/BUILD-README.txt) and [Dependencies and distribution notes](docs/DEPENDENCIES.md).

## Related project

For broadcasting to multiple devices inside a local network, see [ScreenTransporter LAN Edition](https://jim-dc95811.github.io/The_ScreenTransporter/). The Internet Edition is a distinct project; it does not replace or modify the LAN release.
