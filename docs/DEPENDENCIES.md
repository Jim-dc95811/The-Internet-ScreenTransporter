# HTTPS Internet Edition V5 dependency and distribution notes

The project source remains under the original [MIT license](../LICENSE). Third-party runtimes and libraries retain their respective licenses.

The tested broadcaster uses Windows x64, Python/Tk 3.12, Pillow 12.0.0, cryptography 50.0.0, a native Windows audio helper and FFmpeg with VP8 and Opus support. The historical Direct Edition package used a first-launch helper that downloads the pinned Gyan FFmpeg 9.1 Essentials archive from its original provider, checking the archived SHA-256 and executable hashes. The original Direct broadcaster CI artifact omitted FFmpeg and FFprobe. The official ScreenTransporter IE-Broadcaster.zip (formerly ST-PortV5.zip) archive includes both pinned tools and their accompanying license/build notices, so no first-launch encoder download is needed. The fallback helper remains for missing tools.

The tested receiver uses the pinned standard Windows x64 CEF 158.0.7+g8900448+chromium-158.0.8127.108 build and a packaged Python HTTPS adapter. The CI build verifies the CEF vendor archive and retains its runtime notices. It does not require a separately installed browser. No FFmpeg executable is needed in the receiver package.

- [FFmpeg licensing information](https://ffmpeg.org/legal.html)
- [Gyan Windows builds](https://www.gyan.dev/ffmpeg/builds/)
- [Original FFmpeg license notice](third-party/ffmpeg/LICENSE.txt)
- [Original FFmpeg build README](third-party/ffmpeg/BUILD-README.txt)
- [Original Direct Edition Windows build workflow](../.github/workflows/windows.yml) (historical; does not build V5 as-is)

Preserve the notices and exact dependency versions in distribution archives. Verify the source and license obligations of each third-party component before a formal release; this document describes the tested packaging policy rather than certifying legal compliance. Keep the separate Internet and LAN artifacts distinct.
