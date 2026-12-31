ScreenTransporter HTTPS Internet Edition - ST-PortV6
EXPERIMENTAL | iPhone playback test | PC / Android certificate selection | Windows x64 broadcaster

1. Close V5. Extract this ZIP to a new short folder named ST-PortV6.
2. Double-click Start.bat. Python, FFmpeg, FFprobe and the capture helper
   are included. No separate installation or normal download is needed.
3. In the Receiving device dialog, select PC (V3) or Android / iPhone (V4).
4. Enter your usual listening TCP port and public IPv4 address. Select the
   audience network as before. The dashboard shows the selected mode.
5. Use Export Public Certificate if the viewer needs a certificate.
6. Start the screen-region broadcast and use the same complete HTTPS
   address, including the port, for either receiving method.

PC (V3)
Uses the original V3 self-signed TLS identity, including the certificate
and key already stored on this PC for this public IP. No V4 chain is
presented. Export Public Certificate writes <public-IP>.cer, the exact
active V3 public server certificate. Use the original Receiver or desktop
Edge/Chrome certificate-manager procedure. Existing V3 trust for this
same IP and saved certificate should remain valid.

Android / iPhone (V4)
Uses the V4 CA-signed TLS identity, including the same saved V4 certificate
chain for this public IP. Export Public Certificate writes
<public-IP>-Android-CA.cer, the CA certificate from that chain.
Copy it to the phone by USB and install as a CA certificate if not already
installed. Open the same HTTPS address in Android Chrome.
iPhone: use the same V4 CA certificate already installed and trusted on
the iPhone. In Safari or Chrome open the same full HTTPS address. Start
with the 20-second playback buffer. Tap Play with sound if prompted.
V6 retains standard MediaSource where supported, and adds a WebKit
ManagedMediaSource fallback for VP8/Opus WebM. The capture quality
indicator includes "ManagedMediaSource" when that fallback is active.
Actual iPhone playback must be confirmed by field testing.

Switching modes
Close the viewer and broadcaster, then reopen Start.bat and select the
other receiving device. Selecting the mode before creating the listener
avoids replacing the TLS identity of an active connection. No extra port
or extra router forwarding rule is required. Port settings within the
dashboard continue to work as in V3; they do not change the selected mode.

Unchanged: one viewer; capture and encoding; 720p/30 FPS VP8 + Opus;
5/10/20-second buffers; standard browser playback; native receiver; router
and firewall behavior. Neither original certificate implementation is
modified. The official V5 downloads and website remain unchanged.
V6 requires actual iPhone field testing before public release.
