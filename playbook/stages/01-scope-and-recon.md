# 1. Scope and reconnaissance

## Record scope before touching a target

Copy target addresses and objectives from the live control panel. Do not infer addresses from a route, old note, neighbor scan, or AD naming pattern.

```bash
export TARGET='ASSIGNED_TARGET_IP'
export HOSTDIR='/path/to/private/work/targets/HOST-LABEL'
mkdir -p "$HOSTDIR/01-recon/scans"
date -Is
ip -br addr
ip route
timedatectl status
```

Record the output timestamp, assigned target, VPN interface/route, scan file path, and next checkpoint. If the VPN route or target differs from the panel, stop and resolve scope before scanning.

## Initial TCP scan: top 1,000 ports and service checks

This follows the common IppSec first-scan pattern. With no `-F` or `-p` option, Nmap checks its default top 1,000 TCP ports. `-sV` identifies service/version details and `-sC` runs Nmap's default scripts on discovered services, so you do **not** need a separate service/version scan for these same ports. `-v` shows scan progress and `-oA` saves normal, XML, and grepable output.

```bash
export SCAN_DIR="$HOSTDIR/01-recon/scans"
mkdir -p "$SCAN_DIR"
export INITIAL_SCAN="$SCAN_DIR/initial"
nmap -v -sC -sV -T3 --reason -oA "$INITIAL_SCAN" "$TARGET"
```

Read `initial.nmap` first. For every row in its `PORT  STATE  SERVICE  VERSION` table, capture the port/protocol, state, service name, version/banner, relevant NSE result, scan time, and next check. Treat a version as a lead, not proof that an exploit applies. Keep all three output formats with the private host notes.

If Nmap says the host seems down but the control panel and route confirm it is in scope, repeat the one-host scan with `-Pn` to skip host discovery and a new output name so the first result is preserved:

```bash
export INITIAL_SCAN="$SCAN_DIR/initial-pn"
nmap -v -Pn -n -sC -sV -T3 --reason -oA "$SCAN_DIR/initial-pn" "$TARGET"
```

Do not add `-F`: it limits the scan to 100 ports.
After the rerun, repeat the port-extraction block below so `initial.ports` reflects the successful scan.

### Extract open TCP port numbers

`PORTS` is a comma-separated list for Nmap's `-p` option. Extract it from the normal Nmap output rather than copying service names:

```bash
awk '$1 ~ /^[0-9]+\/tcp$/ && $2 == "open" { sub(/\/tcp$/, "", $1); print $1 }' \
  "$INITIAL_SCAN.nmap" | sort -u > "$SCAN_DIR/initial.ports"
export PORTS="$(paste -sd, "$SCAN_DIR/initial.ports")"
printf 'Open TCP ports: %s\n' "${PORTS:-none found}"
```

The service/version table tells you what those numbers mean. Do not infer the service from the port number alone: `tcpwrapped`, `microsoft-ds?`, or a missing version means the protocol still needs confirmation.

### Common Windows and AD port map

Use this as a starting point. The Nmap service/version result and a focused protocol check take precedence over a port-number guess. Follow the linked sheet for commands and record the result beside each port in the host notes.

| Port | Common service | Next command sheet |
| --- | --- | --- |
| 53/tcp or 53/udp | DNS | [DNS checks](02-service-enumeration.md#dns) |
| 88/tcp or 88/udp | Kerberos | [AD Kerberos checks](06-active-directory-and-transitions.md#4-identify-accounts-eligible-for-kerberos-checks) |
| 135/tcp | Microsoft RPC endpoint mapper | [RPC endpoint and RPC checks](02-service-enumeration.md#rpc) |
| 139/tcp | NetBIOS session service; often SMB | [SMB and NetBIOS checks](02-service-enumeration.md#smb-and-netbios) |
| 389/tcp | LDAP | [LDAP checks](02-service-enumeration.md#ldap-and-kerberos-on-a-confirmed-ad-host) |
| 445/tcp | SMB | [SMB checks](02-service-enumeration.md#smb-and-netbios) |
| 464/tcp or 464/udp | Kerberos password-change service | Record it; no unauthenticated password-change attempt. Continue with the [AD workflow](06-active-directory-and-transitions.md). |
| 593/tcp | RPC over HTTP | [RPC checks](02-service-enumeration.md#rpc) |
| 636/tcp | LDAP over TLS (LDAPS), if confirmed | [LDAP/TLS checks](02-service-enumeration.md#ldap-and-kerberos-on-a-confirmed-ad-host) |
| 3268/tcp | LDAP Global Catalog | [LDAP checks](02-service-enumeration.md#ldap-and-kerberos-on-a-confirmed-ad-host) |
| 3269/tcp | Global Catalog over TLS, if confirmed | [LDAP/TLS checks](02-service-enumeration.md#ldap-and-kerberos-on-a-confirmed-ad-host) |
| 49152/tcp and other high ports | Often dynamic Windows RPC; range varies | [RPC checks](02-service-enumeration.md#rpc). Do not treat each port as a separate service. |
| 5985/tcp or 5986/tcp | WinRM | [AD known-credential checks](06-active-directory-and-transitions.md#6-recheck-one-known-credential-on-observed-services) |

## Full TCP port inventory

The first scan covers common ports, not every TCP port. Run a full TCP scan on this one in-scope host. You can start service-specific checks from the initial results while the full scan runs in another terminal tab; re-export `TARGET` and `HOSTDIR` from your private notes in that tab. Do not launch heavy scans across all targets at once.

```bash
export FULL_SCAN="$SCAN_DIR/full-tcp"
nmap -v -Pn -n -p- --open -T3 --reason -oA "$FULL_SCAN" "$TARGET"
```

Record whether it completed and save its output. An incomplete scan does not establish that unreported ports are closed. Automatically compare the full scan with the initial scan to get just the new open TCP ports:

```bash
awk '$1 ~ /^[0-9]+\/tcp$/ && $2 == "open" { sub(/\/tcp$/, "", $1); print $1 }' \
  "$FULL_SCAN.nmap" | sort -u > "$SCAN_DIR/full-tcp.ports"
export NEW_PORTS="$(comm -13 "$SCAN_DIR/initial.ports" "$SCAN_DIR/full-tcp.ports" | paste -sd, -)"
printf 'New open TCP ports: %s\n' "${NEW_PORTS:-none}"
```

If the scan finds new ports, run service/version detection and default scripts only against those ports; do not repeat the check for ports already covered by the initial `-sC -sV` scan.

`NEW_PORTS` now contains only ports found by the full scan but not the initial scan. Run the focused check only when that list is non-empty:

```bash
if [ -n "$NEW_PORTS" ]; then
  nmap -v -Pn -n -sC -sV -T3 --reason -p "$NEW_PORTS" \
    -oA "$SCAN_DIR/new-port-services" "$TARGET"
fi
```

If no new ports are found, skip this command and continue enumerating the services already identified. Inspect any specific NSE script before running it; the Exam Guide permits Nmap/NSE but not features that automate exploitation or otherwise violate exam restrictions.

## Focused UDP

UDP scans can take time and often report `open|filtered`. Use only when service evidence or objectives justify it; scan one target at a time.

```bash
sudo nmap -Pn -n -sU --top-ports 20 -T3 --reason \
  -oA "$HOSTDIR/01-recon/scans/udp-top20" "$TARGET"
```

Record `open`, `closed`, and `open|filtered` distinctly. Follow an ambiguous result with a focused service probe; do not call it confirmed open.

## Practice-lab subnet discovery only

`TARGET_SUBNET` is not a substitute for the exam target list. Use this only on an isolated, explicitly authorized lab subnet. It identifies responding hosts; it does not prove that every discovered address is in scope.

```bash
export TARGET_SUBNET='AUTHORIZED_PRIVATE_CIDR'
nmap -sn -n -T3 -oA "$HOSTDIR/01-recon/scans/lab-host-discovery" "$TARGET_SUBNET"
```

Review the output and explicitly put only authorized lab hosts into the target board. The helper `scripts/practice-only/recon-subnet-lab.sh` adds RFC1918 and maximum-size checks and asks for a confirmation.

## Recheck route and logs after connection changes

```bash
date -Is
ip -br addr
ip route get "$TARGET"
```

Record route/interface and time. If route selection changed, verify the connection with the proctor or lab instructions before resuming.
