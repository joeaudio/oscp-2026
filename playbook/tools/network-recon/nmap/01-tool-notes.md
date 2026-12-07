# nmap

[← Prev: netcat](../netcat/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: openssl →](../openssl/01-tool-notes.md)

Category: network-recon

MANPAGE: nmap

Manual lookup: man nmap when a local page exists; otherwise use the tool's --help and the upstream link below.

Upstream documentation: [https://nmap.org/book/man.html](https://nmap.org/book/man.html)

Canonical workflow: see [the command index](../../../04-command-index.md) and its stage sheet. Set TARGET, HOSTDIR, and other values from the in-scope host first.

## Common examples

```bash
# Record the installed Nmap release when documenting scan evidence.
nmap --version
# Local syntax reference.
nmap -h
mkdir -p "$HOSTDIR/01-recon/scans"
# Initial scan: default top 1,000 TCP ports, versions, default scripts, progress, and saved output.
nmap -v -sC -sV -T3 --reason -oA "$HOSTDIR/01-recon/scans/initial" "$TARGET"
# Extract the open TCP port numbers for focused follow-up commands.
export PORTS="$(awk '$1 ~ /^[0-9]+\/tcp$/ && $2 == "open" { sub(/\/tcp$/, "", $1); print $1 }' \
  "$HOSTDIR/01-recon/scans/initial.nmap" | paste -sd, -)"
printf 'Open TCP ports: %s\n' "${PORTS:-none found}"
# Check every TCP port when scope and time allow; this scan discovers ports but does not version them.
nmap -v -Pn -n -p- -T3 --open --reason -oA "$HOSTDIR/01-recon/scans/full-tcp" "$TARGET"
# Set PORTS to only new port numbers found by the full scan, then check their service/version.
export PORTS='NEW_OPEN_TCP_PORTS_ONLY'
nmap -v -Pn -n -sC -sV -p "$PORTS" -T3 -oA "$HOSTDIR/01-recon/scans/new-port-services" "$TARGET"
# Common UDP ports; slower, so defer when time is short.
nmap -Pn -n -sU --top-ports 20 -T3 --reason -oA "$HOSTDIR/01-recon/scans/udp-top20" "$TARGET"
# Focus one UDP service after evidence suggests it (example DNS/53).
nmap -Pn -n -sU -sV -p 53 -T3 -oA "$HOSTDIR/01-recon/scans/udp-53" "$TARGET"
# TCP connect scan where raw SYN scanning is unavailable.
nmap -Pn -n -sT -p "$PORTS" -T3 -oA "$HOSTDIR/01-recon/scans/connect" "$TARGET"
# Short, targeted recheck of one ambiguous port.
nmap -Pn -n -p 445 --reason --max-retries 2 --host-timeout 2m -oA "$HOSTDIR/01-recon/scans/recheck-445" "$TARGET"
# Low-impact HTTP metadata on a confirmed web port.
nmap -Pn -n -p 80 --script http-title,http-headers -oA "$HOSTDIR/02-enumeration/http/nmap-http-meta" "$TARGET"
# TLS certificate metadata on a confirmed TLS port.
nmap -Pn -n -p 443 --script ssl-cert -oA "$HOSTDIR/02-enumeration/http/nmap-tls-cert" "$TARGET"
# SMB protocol/security metadata on a confirmed SMB port.
nmap -Pn -n -p 445 --script smb-protocols,smb-security-mode -oA "$HOSTDIR/02-enumeration/smb/nmap-smb-meta" "$TARGET"
# Anonymous FTP check only when FTP is open.
nmap -Pn -n -p 21 --script ftp-anon -oA "$HOSTDIR/02-enumeration/ftp/nmap-ftp-anon" "$TARGET"
# Check what an NSE script does before running it.
nmap --script-help 'http-title'
# Review saved output without rescanning.
less "$HOSTDIR/01-recon/scans/initial.nmap"
# Scan only a single explicitly authorized practice-lab CIDR for live hosts.
# Practice lab only; do not substitute a subnet for a single exam target.
nmap -sn -n -T3 -oA "$HOSTDIR/01-recon/scans/lab-discovery" "$TARGET_SUBNET"
```

The initial `-sC -sV` scan already identifies services and runs default scripts on its discovered ports. `-oA PREFIX` preserves three formats; `-v` shows progress and open ports as they are found. `-Pn` skips ping discovery when ICMP is filtered; `-n` avoids DNS delays; `-T3` is a steady default. Use the full TCP scan to find ports outside the default top 1,000, then run service checks only on new ports. Scripts are separate actions: inspect each specific script, avoid broad/vulnerability scripts, and stay in scope. `TARGET_SUBNET` discovery is for explicitly authorized practice labs only. Do not use `-A`, `--script vuln`, high-rate settings, or a full-port subnet scan as defaults. Record timestamps, exact command, output prefix, open/filtered state, service/version confidence, unknowns, and next action. Do not rerun unchanged scans without a reason.

[← Prev: netcat](../netcat/01-tool-notes.md) · [↑ Network reconnaissance](../README.md) · [All tool categories](../../README.md) · [Next: openssl →](../openssl/01-tool-notes.md)
