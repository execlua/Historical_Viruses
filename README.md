# Historical Virus Collection

This repository archives historical malware samples, executables, and source code for research and preservation purposes (authenticity and completeness are not guaranteed).

Most executable samples include the first 3 hex characters of their SHA-256 hash in the filename (for example, `MyDoom (1c5).exe`). Build-tool artifacts inside source trees (such as `stub.exe`) keep their original names so build scripts remain intact.

## Reference Hashes

- **WannaCry Payload SHA-256:** `ed01ebfbc9eb5bbea545af4d01bf5f1071661840480439c6e5babe8e080e41aa` — see `WannaCry/WannaCry Samples/` (`ed0` variants)
- **WannaCry Dropper SHA-256:** `24d004a104d4d54034dbffc2a4b19a11f39008a575aa614ea04703480b1022c` — see `WannaCry/WannaCry Samples/` (`24d` variant); includes the `iuqerfsodp9ifjaposdfjhgosurijfaewrwergwea[.]com` kill-switch domain
