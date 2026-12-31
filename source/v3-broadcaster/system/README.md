ScreenTransporter HTTPS Internet Edition - ST-PortV3 (browser + certificate export experiment)
Windows x64 | Broadcaster only | Existing Internet Receiver remains compatible

Extract to a NEW folder named ST-PortV3. Double-click Start.bat.
Python, FFmpeg, FFprobe and the capture helper are already included.
No separate Python installation is required.

Start the broadcaster with your existing tested address and port settings.
Use the complete HTTPS link in Edge on the receiving computer. Edge must
trust the broadcaster public certificate and its address must match.
Confirm the public certificate came directly from the broadcaster before
trusting it; never share the broadcaster private key. V3 reuses the existing local
TLS identity for the same IP address. No certificate/private key is bundled.

NEW IN V3: EXPORT PUBLIC CERTIFICATE
After the broadcaster has started its audience service, click
Export Public Certificate. Choose a location in the Save As dialog
(Downloads is suggested when present). The default file name is the
public IP address plus .cer. Send that .cer and the complete HTTPS
viewing address to the recipient. The file is the existing public
certificate in Windows-compatible DER form; it contains no private key.
Changing only the listener or external port does not require a new
certificate. A new public IP or replacement TLS identity does.
No receiver software or streaming changes were made for V3.

Stop the old broadcaster and close the other receiver/browser before
testing V3. Open just one browser profile or the existing receiver.
The browser receives a temporary secure cookie automatically at the first
page load. There is no pairing step or receiver-specific header required
for browser viewing. It can make the several HTTPS requests the player needs.
A different browser profile or native receiver is denied while the viewer's
20-second lease is active. Close the viewer and wait 20 seconds before
switching. Multiple tabs in one browser profile share a logical viewer;
use one viewing tab. Reload the full HTTPS address if the session expires.
The receiver has adjustable 5/10/20-second buffering; 20 seconds is a good
starting point for WAN viewing. If playback asks, click Play with sound.

The port-selection controls and router configuration are unchanged.
The capture engine, media format, 720p/30 FPS VP8 + Opus encoding,
independent buffer, and A/V playback code are unchanged.
HTTPS encrypts the transport; it does not authenticate or authorize viewers.
Anyone able to connect to a reachable broadcaster can claim the available
viewer slot; use non-sensitive test content and make it unavailable when
finished. The slot limit is not access control.
Existing official release and downloads are unaffected.
Windows/Edge and live Internet playback are still to be field-tested.
