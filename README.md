# ScreenTransporter HTTPS Internet Edition

Play a video on your computer while someone else watches it over the Internet, directly from PC to PC using HTTPS, without a separate streaming server service.

ScreenTransporter HTTPS Internet Edition is a free experimental Windows software package that turns a computer into its own Internet broadcasting station. The originating PC captures a selected desktop region and audio; one dedicated receiver plays the presentation over a direct HTTPS connection.

## What makes the Internet Edition different?

- A single dedicated Internet receiver with independent 5, 10 or 20 second playback buffering. **20 seconds is recommended for Internet viewing** to allow the most headroom for temporary delivery variation.
- 720p / 30 FPS VP8 video and Opus audio in a single timestamped WebM stream.
- Automatic broadcaster certificate memory with no manual pairing code.
- No cloud media relay, external streaming account, or remote desktop control.

HTTPS encrypts the transport. The current Direct edition does not authenticate individual viewers; the one-receiver lease is a concurrency control, not a password. Use non-sensitive media for openly reachable tests and make the service unavailable when no longer needed.

## Field test: December 27, 2026

A fiber-connected broadcaster successfully delivered a live presentation to a Starlink-connected receiver. These were two independent Internet providers available at the same test location; satellite service is not required. The direct design also applies between ordinary land-based ISPs with suitable connectivity. Jim reported **perfect operation, amazing video quality and good audio/video synchronization**. The broadcaster screenshot showed 11 minutes 22 seconds on air, 141.6 MB published and one viewer. A separate 20.35-second capture corroborated sustained bidirectional TCP activity. At a later recorded check, the broadcaster showed **57 minutes 3 seconds on air, 837.6 MB published and one viewer**, and Jim reported continued perfect behavior.

This is an experimental field-tested baseline; burn-in is ongoing. The observations are not a universal network-performance guarantee.

## Documentation

- [Public website](https://jim-dc95811.github.io/The-Internet-ScreenTransporter/)

- [Installation Manual (PDF)](https://drive.google.com/file/d/1_WHfLyO--NWKA-PrGUA4UojT8VjGh4EQ/view?usp=drivesdk)
- [Theory of Operation (PDF, Rev 0.4)](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk)
- [Internet Edition Google Drive](https://drive.google.com/drive/folders/1e1DSJFpw9QCjGe1qjbKJF2C6eap8ToZT)
- [Tested source baseline and build provenance](docs/BASELINE.md)
- [Dependencies and distribution notes](docs/DEPENDENCIES.md)

## Experimental Windows x64 packages

- [Broadcaster ZIP (verified original build, Google Drive)](https://drive.google.com/file/d/18gEaUvzatNzgxF04wDcuvHpXU3DgihY2/view?usp=drivesdk)
- [Receiver ZIP (verified original build, Google Drive)](https://drive.google.com/file/d/1xLPqwHbcrmji1l5jI3PY6uPCGDD--Ohv/view?usp=drivesdk)

Extract each archive into its own new folder. Do not extract over a LAN or older Internet Edition installation. These are the field-tested engineering archives, not a declaration that burn-in is complete.

## Related project

For broadcasting to multiple devices inside a local network, see [ScreenTransporter LAN Edition](https://jim-dc95811.github.io/The_ScreenTransporter/). The Internet Edition is a distinct project; it does not replace or modify the LAN release.
