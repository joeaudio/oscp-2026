# Advanced tunneling course-lab notes

**Previous:** [Memory-corruption lab](06-memory-corruption-lab.md) · **Index:** [Attack notes](README.md) · **Next:** [Active Directory attack map](08-active-directory-attack-map.md)

PEN-200 covers SSH forwarding, Windows forwarding tools, Chisel, and DNS tunneling. These are topology exercises, not permission to scan or access a network. Practice with the exact isolated course topology, one assigned destination, and a written route diagram. The current Exam Guide does not approve a tunnel tool by name; follow the control-panel scope and verify the exact feature.

## Contents

- [1. Plan the route](#1-plan-the-route)
- [2. Chisel: one reverse TCP forward](#2-chisel-one-reverse-tcp-forward)
- [3. SOCKS route checks](#3-socks-route-checks)
- [4. DNS tunneling lab](#4-dns-tunneling-lab)
- [5. Troubleshoot and clean up](#5-troubleshoot-and-clean-up)

## 1. Plan the route

Write the client, server, bind address, port, destination, and direction before starting a tunnel. Confirm the destination is explicitly assigned to the lab. Use loopback for a listener consumed only on the Kali host. Check the installed version and local help before copying syntax; tool behavior changes between releases.

```bash
date -Is
ip -br addr
ip route get "$TARGET"
command -v chisel dnscat2 dnscat2-client
chisel --help
```

## 2. Chisel: one reverse TCP forward

This example assumes Kali can receive a connection from one lab pivot and the pivot can reach one assigned lab service. Set `CALLBACK_IP`, `PIVOT`, `INTERNAL_HOST`, and ports from the isolated lab. Bind the Chisel server only to the Kali lab interface; do not use `0.0.0.0` by default.

On Kali:

```bash
chisel server --host "$CALLBACK_IP" --port 8000 --reverse
```

On the authorized lab pivot:

```bash
chisel client "$CALLBACK_IP:8000" "R:127.0.0.1:8080:$INTERNAL_HOST:80"
```

On Kali, verify the local listener and make one request to the forwarded service:

```bash
ss -lntp 'sport = :8080'
curl -i --max-time 5 http://127.0.0.1:8080/
```

A response proves only that this configured route reached an application response. It does not prove the service is vulnerable or authorize access to another host. Stop both processes after the exercise. For SOCKS remotes, inspect the [upstream Chisel documentation](https://github.com/jpillora/chisel) and bind the listener to a private interface supported by your exact version.

## 3. SOCKS route checks

The course may ask you to route one client through a lab SOCKS endpoint. Confirm the local endpoint and proxy DNS behavior before testing. Keep the ProxyChains config in the private host folder and check a single assigned service, not a range.

```bash
proxychains4 -f "$HOSTDIR/00-scope/proxychains.conf" curl -I --max-time 5 "http://$INTERNAL_NAME/"
```

If a name fails, determine where it resolves. Do not replace it with guessed addresses or broaden the target list. See the [ProxyChains tool note](../tools/network-recon/proxychains-ng/01-tool-notes.md) and [scoped pivot workflow](02-shells-and-transfers.md#pivot-only-to-assigned-hosts).

## 4. DNS tunneling lab

Use only the private DNS server/domain provided for the course exercise. Do not configure an external authoritative domain or public resolver for a lab imitation. Start by checking the installed client/server help and the lab's DNS path:

```bash
dnscat2 --help
dnscat2-client --help
dig @"$LAB_DNS" "$LAB_DOMAIN" SOA +noall +answer
```

Then follow the exact course instructions for the isolated client/server. Record the DNS server, domain, transport port, client host, session identifier, and route. DNS tunneling is a course topic; do not use it to evade a proctor control, reach an unassigned system, or conceal activity.

Upstream behavior references: [Chisel README](https://github.com/jpillora/chisel) and [dnscat2 README](https://github.com/iagox86/dnscat2/blob/master/README.md). The latter describes a DNS command-and-control tool; this playbook limits it to the assigned course lab and provides no public-domain setup recipe.

## 5. Troubleshoot and clean up

Check one layer at a time:

1. Is the server listening on the expected lab interface and port?
2. Did the client authenticate/connect to that server?
3. Can the pivot reach the exact internal host and port?
4. Is the local forward bound to the intended loopback/interface?
5. Does the application protocol and Host header match the observed service?

Stop on an unexpected destination or exposure. Close the tunnel, verify its listener is gone, and remove temporary files as the course lab directs.

**Related local examples:** [SSH/ProxyChains](02-shells-and-transfers.md), [AD route checklist](../stages/06-active-directory-and-transitions.md#validate-a-transition-one-host-at-a-time), [pivoting lesson](../../study/lessons/11-pivoting.md).

**Previous:** [Memory-corruption lab](06-memory-corruption-lab.md) · **Index:** [Attack notes](README.md) · **Next:** [Active Directory attack map](08-active-directory-attack-map.md)
