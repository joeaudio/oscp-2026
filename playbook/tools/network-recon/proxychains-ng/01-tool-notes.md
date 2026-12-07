# ProxyChains-NG (`proxychains4`)

[← Prev: openssl](../openssl/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md)

Category: network-recon / lab-only routing

MANPAGE: proxychains4

Manual lookup: run `man proxychains4` if installed; the upstream README is the main reference.

Upstream documentation: [https://github.com/rofl0r/proxychains-ng](https://github.com/rofl0r/proxychains-ng)

Exam status: ProxyChains is not named individually by OffSec. The OSCP+ FAQ says pivoting may be required, and the guide's explicit pivot restriction is for Metasploit/Meterpreter. The allowed-tool list is non-exhaustive, but every exact feature must avoid prohibited actions. Use a proxy only to reach an explicitly assigned in-scope host through an authorized foothold; never to expand scope or evade proctor controls. If unsure, omit it and follow current OffSec instructions.

## Examples for an isolated lab or an in-scope routed host

```bash
# Confirm the local program and inspect available options.
proxychains4 -h
# Check local package/tool details before relying on this installation.
command -v proxychains4
# Copy the example to a private per-user config, then edit the lab proxy endpoint.
cp playbook/tools/network-recon/proxychains-ng/proxychains-scope.conf.example "$HOSTDIR/00-scope/proxychains.conf"
# Review the private config without changing system-wide settings.
sed -n '1,200p' "$HOSTDIR/00-scope/proxychains.conf"
# Query one assigned service through the confirmed SOCKS route.
proxychains4 -f "$HOSTDIR/00-scope/proxychains.conf" curl -I "$URL"
# Check one observed TCP service with a connect scan; never substitute a subnet.
proxychains4 -f "$HOSTDIR/00-scope/proxychains.conf" nmap -n -Pn -sT -p "$PORT" --reason "$TARGET"
```

The private config must contain the SOCKS endpoint created by an authorized foothold under `[ProxyList]`; do not copy secrets or proxy credentials into this repository. ProxyChains hooks dynamically linked TCP applications; it does not transparently proxy every program/protocol, and UDP/raw SYN scans such as Nmap `-sS` do not work through it. Verify the SOCKS listener, route, and one assigned destination separately. Do not use proxies to evade scope, attribution, rate limits, or proctor controls.

[← Prev: openssl](../openssl/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md)
