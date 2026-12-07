# Passwords, SecLists, and hashes

**Previous:** [Attack index](README.md) · **Index:** [Attack notes](README.md) · **Next:** [Shells and transfers](02-shells-and-transfers.md)

Use a credential only when you can name its source and the specific account or service it may belong to. Keep plaintext passwords and hashes out of Git, terminal transcripts, screenshots, and public notes.

## Choose a wordlist for the question

SecLists is installed at `/usr/share/seclists`. Verify the file before use:

```bash
export SECLISTS='/usr/share/seclists'
export PASSWORDS="$SECLISTS/Passwords/Common-Credentials/probable-v2_top-12000.txt"
export USERS="$SECLISTS/Usernames/top-usernames-shortlist.txt"
export WEB_WORDS="$SECLISTS/Discovery/Web-Content/common.txt"
test -r "$PASSWORDS" && test -r "$USERS" && test -r "$WEB_WORDS"
```

Use `WEB_WORDS` for a measured content-discovery pass. Public username lists are generic candidates, not evidence that an account exists. Prefer the private `users.txt` built from actual service output.

## Create a small evidence-derived lab list

For an authorized practice lab, put observed application/domain facts in the host's private `facts.txt` and only intentional suffixes in `suffixes.txt`. The helper makes case variants, caps output at 20,000 entries, sets mode 0600, and does not test logins.

```bash
python3 playbook/scripts/practice-only/make-wordlist.py LAB-HOST-LABEL
```

Do not derive lists from unrelated people or public user data. Online password-list attempts are not in the live exam workflow because current OffSec documentation does not state clear bounds; confirm the exact action before considering it.

## Reverse a simple unsalted hash

Identify the likely format first. A 32-character hex value may be MD5, but length alone is not proof. Use application context, file format, or a local identifier such as `hashid` if installed.

For one authorized unsalted hash, a direct lookup at [CrackStation](https://crackstation.net/) may return a precomputed match. Enter only the hash in its form. Do not search the hash or target-specific material through Google, another search engine, or AI. The hash is sent to a third party; use only where allowed and appropriate. Salted hashes and hashes absent from its tables will not be recovered by lookup.

## Crack locally when needed

Store the hash privately and choose a wordlist proportionate to the task. For John:

```bash
john --wordlist="$PASSWORDS" "$HOSTDIR/02-enumeration/credentials/hash.txt"
john --show "$HOSTDIR/02-enumeration/credentials/hash.txt"
```

For a confirmed Kerberos TGS etype 23 hash with Hashcat mode 13100:

```bash
hashcat -m 13100 -a 0 "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt" "$PASSWORDS"
hashcat -m 13100 --show "$HOSTDIR/02-enumeration/credentials/kerberoast-hashes.txt"
```

Confirm hash format before selecting a mode; a wrong mode produces no useful result. Offline cracking does not authenticate to a target. Store cracked plaintext privately and refer to it as `credential C-01` in general notes.

## Validate one known credential

After recording the source, test one account against one observed service. Prefer clients that prompt for the password:

```bash
smbclient -L "//$TARGET" -U "$DOMAIN/$USER"
ssh "$USER@$TARGET"
```

Record target/service/account reference/result. Do not assume the credential works on other hosts. For the live exam, follow the current guide and panel; the cross-host credential recheck helper is practice-only.

**Previous:** [Attack index](README.md) · **Index:** [Attack notes](README.md) · **Next:** [Shells and transfers](02-shells-and-transfers.md)
