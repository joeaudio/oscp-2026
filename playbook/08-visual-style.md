# Visual style

No Figma file or design tokens were available in the local workspace, so this playbook uses a small, accessible fallback rather than claiming to match a Figma design.

| Label | Use | Color |
| --- | --- | --- |
| `S` Scope | Readiness, scope, target inventory | Slate `#344054` |
| `R` Recon | Discovery and port/service scanning | Teal `#087E8B` |
| `E` Enum | Service and local enumeration | Blue `#2F6690` |
| `V` Validate | Hypothesis and manual validation | Amber `#B26A00` |
| `A` Access | Confirmed initial access | Purple `#6941A5` |
| `P` Privilege | Privilege escalation or lateral movement | Orange `#B54708` |
| `Q` Proof | Proof, screenshots, and reporting | Green `#24734D` |
| `?` Untested | Unknown or not attempted | Gray `#667085` |
| `!` Blocked | Stop, scope concern, or policy question | Red `#B42318` |

Color always appears with a short text label or letter. Mermaid diagrams use these same colors; no status is conveyed by color alone. The Pandoc report uses high-contrast navy/teal headings, Latin Modern Sans for body text, and Latin Modern Mono for commands. Images use restrained captions and a single width rule.
