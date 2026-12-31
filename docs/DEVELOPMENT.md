# Developer notes

## Source lineage and repository layout

The Internet Edition originated from the LAN project's shared capture, media and receiver engines. The source in `broadcaster/` and `receiver/`, including tests, native helpers and build scripts, is the December 27 Direct Edition baseline copied from [the original commit](https://github.com/Jim-dc95811/The_ScreenTransporter/tree/39a0bc7b4eedfa0b3f292e3073b7cbaa73b80522). Their historical component READMEs describe that baseline, including LAN-only launch paths. They are not current Internet Edition operating instructions.

The official December 28 V3 broadcaster application snapshot is in [`source/v3-broadcaster/`](../source/v3-broadcaster/). Its contents correspond exactly to the source and notices in the distributed ZIP. The standalone Internet receiver has not changed since the Direct Edition release; inspect [`receiver/internet_receiver.py`](../receiver/internet_receiver.py) for the HTTPS adapter and [`receiver/receiver_win.cc`](../receiver/receiver_win.cc) for the native viewer.

## Verify the released source

From a checkout, with Python 3.12:

```sh
python tools/verify_v3_source.py
```

The script verifies each of the 26 included files against the SHA-256 values from the released archive, and parses all 16 Python sources without running the Windows app. The files retain their original line endings to make byte verification meaningful.

Optional focused local checks (requires the release's cryptography version, 50.0.0):

```sh
python tools/verify_v3_source.py --smoke
```

The smoke checks exercise port boundaries, address parsing, public certificate DER data and reuse across ports, and the one-viewer lease with temporary test certificates. No actual broadcast, GUI, router changes or Internet connection is involved. Both checks passed during the December 31, 2026 repository review. These checks do not replace the Windows field test.

## Build boundaries

The historical [.github/workflows/windows.yml](../.github/workflows/windows.yml) uses GitHub Actions Windows runners, Python 3.12, Visual Studio 2022/CMake and pinned dependencies. It retains the original experimental branch trigger and manual dispatch. It builds the original Direct Edition, not the V3 archive. The original workflow first provisions FFmpeg and then verifies a first-launch download; this is **not** the current V3 end-user installation process.

No independently verified, end-to-end V3 rebuild pipeline is present. The V3 package is the tested archive, containing its launcher and application source, pinned tools, bundled Python and unchanged native helper. Retained build scripts and tests are useful engineering context, but must not be presented as a reproducible V3 packaging procedure. The original receiver archive still matches its published hash, and its source and build provenance are preserved.

Do not needlessly rerun the full Windows artifact builds when changing documentation. Public distribution uses the external archives, leaving the repository lightweight.

## Release integrity

See [BASELINE.md](BASELINE.md) for the archive SHA-256 values, original CI provenance, the superseded release and field-test evidence. On Windows, check downloaded packages with PowerShell:

```powershell
Get-FileHash -Algorithm SHA256 "ScreenTransporter IE-Broadcaster.zip"
Get-FileHash -Algorithm SHA256 "ScreenTransporter IE-Receiver.zip"
```

Match the output to the published values before using a package for development. For component versions and notices, see [DEPENDENCIES.md](DEPENDENCIES.md).

## Reporting an issue

Use the [GitHub issue tracker](https://github.com/Jim-dc95811/The-Internet-ScreenTransporter/issues) for reproducible behavior. Include the package and version used, Windows version, selected viewing method, buffer selection, and concise reproduction steps. The [public site](https://jim-dc95811.github.io/The-Internet-ScreenTransporter/) and [all current manuals](https://drive.google.com/drive/folders/1dqwjzzRjgIbLPIz5PY9-HoBmVSh1RVVK) link the role-specific installation and operation guides. For engineering detail see the [V3 Technical Reference, rev. 1.4](https://drive.google.com/file/d/1EqYbA7xCrGtzso8cSfe28_HvOeeNFoTD/view?usp=drivesdk) and [V3 Theory of Operation, rev. 1.1](https://drive.google.com/file/d/16ccSYWN1yKVWM3JfDjsaG4fvNmz524ph/view?usp=drivesdk), revised December 31, 2026.
