# Released V3 broadcaster source snapshot

These files are extracted from the **official V3 broadcaster archive**, not reconstructed from the earlier Direct Edition code. The public archive (formerly `ST-PortV3.zip`) has SHA-256:

`2d37162e622cbfd767dc097af4d48fec466059b72bcdb9d2b1757bae5515a675`

**26 files** (270,969 bytes) were verified against the archive's own `system/SHA256SUMS.txt` and are preserved here with their original paths and bytes. This includes the original launcher, all packaged application Python/HTML, the UI artwork, source license, dependency notices and original test-gate notes. Original experimental wording is intentionally retained in `README.txt` and `system/WINDOWS_GATE.txt`; the subsequent field validation and official release are documented in the [baseline](../../docs/BASELINE.md).

- `Start.bat` and `system/appliance.py`: released launcher and broadcaster GUI.
- `system/port_settings.py`: selectable port validation.
- `system/internet_security.py`: local TLS identity, public certificate export data and one-viewer lease.
- `system/engine.py`, `system/region_*.py`, `system/webm_mse.py`: capture, encoding and media pipeline.
- `system/receiver/`: host HTTP/HTTPS service, WebM indexing and viewer UI; not the standalone receiver installer.
- `system/tools/`: FFmpeg notices only.

The bundled Python runtime, FFmpeg/FFprobe, compiled audio helper and full runtime checksum manifest are intentionally not copied to Git. They are included in the [verified Windows download](https://drive.google.com/file/d/1_z8nhFcJjsDbXNSYUHfzckIvL-Qz8lVw/view?usp=drivesdk). The native audio helper source is preserved in [the original baseline](../../broadcaster/native/).

This folder is a source snapshot, not an independently runnable installation or a complete rebuild recipe. Use the public ZIP for normal operation; see [developer notes](../../docs/DEVELOPMENT.md) for verification and build boundaries.
