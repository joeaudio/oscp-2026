# Shell access and file transfer

**Previous:** [Passwords and hashes](01-passwords-and-hashes.md) · **Index:** [Attack notes](README.md) · **Next:** [Encoding and crypto](03-encoding-and-crypto.md)

Use this after a specific access path is confirmed. The goal is a stable, interactive shell that lets you identify the account, host, and proof path. Do not use a shell payload as a substitute for validating the vulnerability.

## Before requesting a shell

1. Confirm the vulnerable service and exact in-scope target.
2. Record the observed version and the hypothesis that supports access.
3. Check the current listener/interface route and use the assigned lab/exam connection details.
4. Choose one payload or client method suited to the target OS and available interpreters.
5. Record the exact request/command, timestamp, and expected callback.

```bash
date -Is
ip -br addr
ip route get "$TARGET"
ss -lntp
```

## Verify a shell

On Linux:

```bash
id
hostname
pwd
ip addr
```

On Windows:

```powershell
whoami /all
hostname
ipconfig /all
Get-Date -Format o
```

Record identity, hostname, network context, shell type, and timestamp before continuing. For required proof screenshots, use the original proof path and interactive shell exactly as described in the current guide.

## Listener and terminal handling (practice first)

Use the assigned lab interface from `ip -br addr` and `ip route get "$TARGET"`; do not guess the callback interface. Start a listener only after confirming that a specific authorized lab exploit needs it. Keep one listener, bind it to the lab interface, record the port, and stop it after the test.

```bash
export CALLBACK_IP='LAB_INTERFACE_ADDRESS'
export LPORT='4444'
# Basic TCP listener; restrict it to the chosen lab interface.
nc -lvnp "$LPORT" -s "$CALLBACK_IP"
# Add local readline handling if the installed nc supports this workflow.
rlwrap -cAr nc -lvnp "$LPORT" -s "$CALLBACK_IP"
# Confirm the listener is bound where expected.
ss -lntp "sport = :$LPORT"
```

Listener syntax differs between netcat variants; check `nc -h` before relying on `-s`. A callback that does not arrive is not a reason to broaden scope. Check route, interface, local firewall, listener port, target architecture, and whether the target can reach Kali. Change one thing, retry once, and note the result.

## Pivot only to assigned hosts

OffSec's current FAQ says pivoting may be required for the AD set. A pivot is a route through a foothold to another host that is explicitly listed in the control panel; it does not authorize scanning adjacent addresses. Record the foothold, account, route evidence, destination IP/port, and why the test is needed. The Exam Guide prohibits Metasploit/Meterpreter pivoting because that would use it on multiple targets. Other tunnel tools are not automatically approved by name; assess the exact action against the current restrictions.

For an authorized SSH foothold that can reach one assigned destination, local forwarding maps one local loopback port to one confirmed remote service:

```bash
# Start a local-only forward to one assigned target service through the foothold.
# Start a local-only forward to one assigned host's observed HTTP service.
ssh -N -L "127.0.0.1:8080:$TARGET:80" "$USER@$PIVOT"
# In another terminal, test the forwarded service path and save its headers.
curl -sS -D "$HOSTDIR/08-lateral-movement/forward-headers.txt" \
  -o /dev/null "http://127.0.0.1:8080/"
```

This tests a TCP path; it does not prove the backend is vulnerable. Use the protocol and port actually confirmed by evidence. Stop the SSH process when finished, record the result, and repeat only when new evidence justifies it.

For a SOCKS route, start the dynamic forward and use the private ProxyChains config documented in the [tool note](../tools/network-recon/proxychains-ng/01-tool-notes.md):

```bash
# Bind the SOCKS listener to loopback on the Kali host.
ssh -N -D 127.0.0.1:1080 "$USER@$PIVOT"
# Check one assigned target and one observed TCP port through that route.
proxychains4 -f "$HOSTDIR/00-scope/proxychains.conf" nmap -n -Pn -sT \
  -p "$PORT" --reason "$TARGET"
```

Only use this when the tool and exact feature comply with the live guide. Do not change the proxy config to route to an unassigned host or scan a range.

## Compile an authorized source exploit

When a specific source proof-of-concept matches the observed service, inspect the source first, identify its language/architecture, then compile a private copy for the authorized lab target. Do not compile or run code from an unverified source.

```bash
# Record compiler version and identify the source architecture/format.
gcc --version
file ./candidate.c
# Build a normal Linux C source with warnings enabled.
gcc -Wall -Wextra -O0 ./candidate.c -o ./candidate
# Build a 32-bit lab program only if the target/source evidence requires it
# and the local 32-bit development libraries are installed.
gcc -m32 -Wall -Wextra -O0 ./candidate.c -o ./candidate-32
# Cross-compile Windows source only when the target is Windows and source supports it.
x86_64-w64-mingw32-gcc -Wall -O0 ./candidate.c -o ./candidate.exe
# Verify output architecture and checksum before any transfer.
file ./candidate ./candidate-32 ./candidate.exe
sha256sum ./candidate ./candidate-32 ./candidate.exe
```

If a build fails, preserve the error, inspect includes and architecture assumptions, and make one documented change. Do not blindly add linker flags or suppress warnings. Use `gdb` only against a local copy of the authorized program; record the input, crash/success behavior, and build command. Prefer the least complex working proof that the target's flaw is exploitable.

For source-specific notes, see the [GCC](../tools/research/gcc/01-tool-notes.md) and [MinGW-w64](../tools/research/mingw-w64/01-tool-notes.md) pages.

## Transfers

Use a transfer only when needed to run or inspect a specific authorized tool or exploit. Prefer an existing target-side utility and a short-lived file. Before transfer, record source, destination, hash, and why the file is necessary. During the exam, do not download applications/files/source from the exam target unless necessary to compromise it; delete those target-sourced files after completing objectives as the current guide directs.

In a private lab, a simple temporary HTTP server can serve files from a dedicated directory:

```bash
cd "$HOSTDIR/05-access/transfer"
python3 -m http.server 8000 --bind "$CALLBACK_IP"
```

On a controlled target shell, use the available native client only if the network path is confirmed. Do not leave listeners or transferred files running after the test. This example is lab-only unless the exam guide and specific target requirements permit the exact transfer.

## Troubleshoot a failed callback

1. Confirm the payload architecture and target OS.
2. Confirm the callback address is reachable from the target and is the right interface.
3. Confirm listener port and payload port match.
4. Check local firewall, route, and whether another process owns the port.
5. Change one variable, retry once, record the outcome, then park the lead if no new evidence appears.

**Previous:** [Passwords and hashes](01-passwords-and-hashes.md) · **Index:** [Attack notes](README.md) · **Next:** [Encoding and crypto](03-encoding-and-crypto.md)
