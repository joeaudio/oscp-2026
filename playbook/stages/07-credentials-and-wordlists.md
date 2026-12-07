# 7. Credential handling and candidate lists

Keep credential material in the private host workspace only. Use supplied or evidence-derived credentials for a specific authentication check. The current guide does not define bounds for online password-list attempts; this playbook omits those from the live exam path until the exact action is confirmed with OffSec. PEN-200 includes password-attack topics, so this is a compliance gap to resolve rather than a claim that the guide explicitly bans all password attacks.

## Safely record evidence

In notes, record a secret’s source and location using a private reference such as `credential C-01`, not the literal value. Record the account/domain, service, file or screenshot source, timestamp, and whether the value was tested. Keep the secret in a separate mode-600 private file if needed.

```bash
umask 077
mkdir -p "$HOSTDIR/02-enumeration/credentials"
chmod 700 "$HOSTDIR/02-enumeration/credentials"
```

## Use one known credential interactively

```bash
smbclient -L "//$TARGET" -U "$DOMAIN/$USER"
ssh "$USER@$TARGET"
```

These prompt for a password. Record service, host, identity reference, and result. A failure is `Tried / no result`; do not repeat without new evidence. For repeated SMB checks in an isolated practice lab only, see `scripts/practice-only/recheck-smb-known-credential.sh`; it uses one explicitly supplied credential against a small manually listed RFC1918 set.

## Build an offline lab candidate list

Only use the local helper with facts you gathered in your authorized practice lab. It creates candidates; it does not test them. Keep generated lists private and delete them when no longer needed.

```bash
python3 playbook/scripts/practice-only/make-wordlist.py HOST-LABEL
```

Do not use generated candidates for online login attempts in the exam without explicit confirmation that the exact action is allowed. Practice-list testing stays in the isolated lab. Avoid collecting unrelated personal data; use only lab-provided, authorized application/domain facts.

## Use SecLists wordlists

SecLists is installed at `/usr/share/seclists` on this Kali machine. Confirm paths before the exam and select a list that fits the evidence; the largest list is rarely the best first choice.

```bash
export SECLISTS='/usr/share/seclists'
export PASSWORD_LIST="$SECLISTS/Passwords/Common-Credentials/probable-v2_top-12000.txt"
export SHORT_PASSWORD_LIST="$SECLISTS/Passwords/Common-Credentials/probable-v2_top-207.txt"
test -r "$PASSWORD_LIST" && test -r "$SHORT_PASSWORD_LIST"
```

Use these lists for offline hash work, practice candidate generation, or in-scope content discovery. Keep generated user/domain lists evidence-derived; do not treat a public username list as evidence that an account exists.

## Check one unsalted hash with a direct lookup

For a simple unsalted hash such as MD5, a dedicated reverse-lookup page such as [CrackStation](https://crackstation.net/) may return a precomputed match. Enter only the hash into the site's form; do not search the hash or target details through Google, another search engine, or an AI assistant. This is a lookup, not decryption: salted hashes and values outside its tables will not match. The hash is sent to a third-party site, so use only when the current exam instructions and your judgment permit that disclosure. Record the service, date, hash type, and result in private notes. Do not put the plaintext result into command history or a transcript.

If no match appears, use local offline cracking instead:

```bash
john --wordlist="$PASSWORD_LIST" "$HOSTDIR/02-enumeration/credentials/hash.txt"
john --show "$HOSTDIR/02-enumeration/credentials/hash.txt"
```

The `hash.txt` file is private and should contain only the captured hash in the format John expects. Identify the hash type first; if John cannot identify it, use `john --list=formats` and the relevant local hash-format documentation.

## Check a discovered secret

Before using a value, write down where it came from and which observed account/service it plausibly belongs to. Test one host/service interactively, with the password prompt. If successful, record the exact scope and proceed to focused enumeration; do not assume it works elsewhere.
