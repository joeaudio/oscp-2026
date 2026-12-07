# 2. Service enumeration

Only follow services found in the recon output. For each service, record the time, exact command, relevant output, interpretation, and next check.

## FTP and other cleartext banners

```bash
nc -nv "$TARGET" 21
```

Record the banner and whether anonymous access is explicitly offered. If it is, use the interactive client and inspect only files within scope:

```bash
ftp "$TARGET"
```

If a login succeeds, record its source and accessible paths; do not reuse a credential elsewhere without a reason and scope check.

## SSH

```bash
ssh -vv -o PreferredAuthentications=none -o PubkeyAuthentication=no \
  "$USER@$TARGET"
```

This checks the SSH handshake/authentication response without attempting a password. Record the banner, host-key type, and supported authentication methods. Do not brute-force SSH.

## SMB and NetBIOS

Start with a null/anonymous listing only when SMB is open:

```bash
smbclient -N -L "//$TARGET"
```

`smbclient` uses TCP/445 by default. If only TCP/139 is reachable, specify the NetBIOS session port:

```bash
smbclient -p 139 -N -L "//$TARGET"
```

Record share names, descriptions, and access errors. For an explicitly accessible share:

```bash
smbclient -N "//$TARGET/$SHARE" -c 'ls'
```

For one known username and domain, `smbclient` prompts for the password so it does not need to appear in the command line:

```bash
smbclient -L "//$TARGET" -U "$DOMAIN/$USER"
smbclient "//$TARGET/$SHARE" -U "$DOMAIN/$USER" -c 'ls'
```

Record the credential source, target, result, and share/file evidence. Do not try a username or password list against services in the exam. The cross-host known-credential helper in `scripts/practice-only/` is lab-only.

## RPC

Check RPC only when the related ports are open. Record whether each anonymous query is accepted; an access-denied response is still useful evidence.

When TCP/135 is open, enumerate the RPC endpoint mapper once on this host. This lists advertised RPC interfaces; it does not exploit them. Check the [tool note](../tools/smb-rpc-ldap/impacket-rpcdump/01-tool-notes.md) for examples and local help:

```bash
impacket-rpcdump "$TARGET"
```

The `rpcclient` examples below use SMB/RPC over TCP/445, so use them when SMB is also reachable.

```bash
rpcclient -N -U '' "$TARGET" -c 'srvinfo'
rpcclient -N -U '' "$TARGET" -c 'querydominfo'
rpcclient -N -U '' "$TARGET" -c 'enumdomusers'
rpcclient -N -U '' "$TARGET" -c 'enumdomgroups'
```

For a confirmed account, the client prompts for a password:

```bash
export RID='RID_FROM_ENUMDOMUSERS'
rpcclient -U "$DOMAIN/$USER" "$TARGET" -c "queryuser $RID"
```

`queryuser` needs a RID from `enumdomusers`. Do not infer a valid password from a listed user. For a broader manual summary when SMB/RPC is present, inspect the installed version and options first:

```bash
enum4linux-ng --help
enum4linux-ng -A "$TARGET"
```

Record tool version, exact output file or relevant lines, and which protocol returned each fact. Do not treat a failed null session as a reason to guess credentials.

## DNS

Use the assigned DNS server or a discovered in-scope name server. Do not transfer or enumerate a domain you have not established from scope/evidence.

```bash
export DC='ASSIGNED_OR_CONFIRMED_DNS_IP'
export DOMAIN='CONFIRMED_DOMAIN'
dig +noall +answer @"$DC" "$DOMAIN" SOA
dig +noall +answer @"$DC" "$DOMAIN" NS
dig +noall +answer @"$DC" "$DOMAIN" MX
dig +noall +answer @"$DC" "www.$DOMAIN" A
dig +noall +answer @"$DC" -x "$TARGET"
```

If a zone transfer is justified, test one advertised name server and record the exact response:

```bash
dig +noall +answer @"$DC" "$DOMAIN" AXFR
```

An empty or refused answer is a result; do not loop over arbitrary servers or guessed domain lists in the exam.

## SMTP

```bash
nc -nv "$TARGET" 25
```

Record the greeting, supported extensions, and response to a harmless `HELP` request. Use user-verification commands only when justified by scope and a specific hypothesis; a response does not establish that the account has a valid password.

## SNMP

Check SNMP only when UDP evidence supports it. Do not guess community strings.

```bash
snmpwalk -v2c -c "$COMMUNITY" "$TARGET" system
snmpwalk -v2c -c "$COMMUNITY" "$TARGET" 192.0.2.1.2.1.1
```

Use only a community string supplied or discovered from evidence. Record the OID queried, response, and whether it exposed system information. Never put a real community string in public notes.

## LDAP and Kerberos on a confirmed AD host

```bash
ldapsearch -x -H "ldap://$DC" -s base namingContexts
```

For an observed Global Catalog port, query its RootDSE on that port. For LDAPS or secure Global Catalog, first check the TLS handshake/certificate; `tcpwrapped` in Nmap is not confirmation that LDAP is working.

```bash
ldapsearch -x -H "ldap://$DC:3268" -s base namingContexts defaultNamingContext
openssl s_client -connect "$DC:636" -brief </dev/null
openssl s_client -connect "$DC:3269" -brief </dev/null
```

If the TLS certificate verifies successfully, query the secure LDAP endpoint with the corresponding `ldaps://` URL:

```bash
ldapsearch -x -H "ldaps://$DC" -s base namingContexts defaultNamingContext
ldapsearch -x -H "ldaps://$DC:3269" -s base namingContexts defaultNamingContext
```

With a known username, prompt for its password rather than placing it in the command line:

```bash
ldapsearch -x -H "ldap://$DC" -D "$USER@$DOMAIN" -W \
  -b "$BASE_DN" '(objectClass=user)' sAMAccountName userPrincipalName
```

Record naming context, user/group attributes relevant to a hypothesis, and the exact account used. Avoid dumping the directory without a reason.

## Databases

Check a database only when its port is open and the product is identified. Use the matching client interactively; do not put a password after `-p` or in the URL.

```bash
mysql --host="$TARGET" --user="$USER" --password
psql --host="$TARGET" --username="$USER" --password
```

Record whether the service is reachable, authentication result, and databases or metadata visible to that account. Do not attempt credential guessing.

## NFS

Check exports only when NFS/RPC evidence is present:

```bash
showmount -e "$TARGET"
rpcinfo -p "$TARGET"
```

Record advertised export paths and RPC program/port mappings. In the exam, mount only an explicitly in-scope export when its contents are relevant; avoid writing to it. In a lab, a read-only mount limits accidental changes:

```bash
sudo mount -t nfs -o ro,nosuid,nodev "$TARGET:/EXPORT" /mnt/nfs
find /mnt/nfs -maxdepth 3 -type f -ls
sudo umount /mnt/nfs
```

## RDP

First capture the service banner/version from the service scan. If a known credential is supported by evidence, make one interactive login attempt:

```bash
xfreerdp /v:"$TARGET" /u:"$USER" /cert:ignore
```

Enter a known password only at the prompt. Record whether login succeeds and the resulting account context. Do not test a password list or use RDP as a credential-validation oracle.

## POP3 and IMAP

For an exposed mail service, inspect its greeting and supported commands with a normal client or by opening one network connection. Avoid sending guessed users or passwords:

```bash
nc -nv "$TARGET" 110
nc -nv "$TARGET" 143
```

Record the banner and TLS/authentication behavior. Do not send credentials unless a specific known account and scope justify one manual test.

## Other identified services

Do not run every protocol client against every host. Use the service/version identified in Nmap, then check the matching client’s local `--help` or man page. Examples include `redis-cli`, `mongosh`, `impacket-mssqlclient`, and `openssl s_client` for an identified TLS endpoint. Record exact version, one query, response, and what the response establishes. Do not use default-password lists, protocol brute force, or broad NSE vulnerability categories.
