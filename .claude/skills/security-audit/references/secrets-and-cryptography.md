# Secrets and cryptography

Using crypto correctly (it's "typically bypassed, not penetrated"), randomness, choosing primitives, TLS, encryption at rest when it helps and when it's theater, and the secret lifecycle: creation, distribution, storage, rotation, revocation, detection. Container and Kubernetes secret delivery details are in `containers-and-kubernetes.md`; CI secrets in `supply-chain-and-dependencies.md`; tokens and JWTs in `authentication.md`.

Format: **Rule** → *Why* →. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Crypto principles · 2. Randomness · 3. Primitive choices · 4. TLS and certificates · 5. Encryption at rest · 6. Secrets in code, config, env · 7. Secret stores and KMS · 8. Rotation, revocation, detection · 9. Disagreements

## 1. Crypto principles

- **Misuse, not math, is the threat.** "Cryptography is typically bypassed, not penetrated" *(digest)*.
- **Never roll your own: no own algorithms, protocols, or even reimplementations.** "The easiest way you can mess up data encryption is to try to implement your own encryption algorithms, or even try to implement someone else's" *(digest)*. Secret algorithms: "Without exception, these are bogus" *(digest)*. Even custom protocols trip experts ("even experienced cryptographers have made serious mistakes when designing protocols" *(digest)*); if you can't use TLS, start from Noise.
- **Use high-level, misuse-resistant libraries at the right level of abstraction**: libsodium/NaCl, Tink, Themis. "Secure API design should make it very hard to write insecure code. It is not enough to merely make it possible" *(digest)*. Kit-of-parts APIs (JOSE) offer many insecure combinations.
- **Strong protection never relies on secrecy of the design.** Only keys are secret. "If full transparency about a design weakens it, you should fix the design" *(digest)*.
- **One key, one purpose.** Use separate HMAC and AES keys; don't sign with a key you also use for HKDF; derive per-purpose keys with HKDF. "A cryptographic key should be used for a single purpose" *(digest)*.
- **Secure defaults for every parameter.** "establish secure defaults for all security-sensitive algorithms and parameters" *(digest)*. Plan crypto agility: key-driven algorithm choice, versioned formats. "almost everything has a 'best before' date" *(digest)* (post-quantum).

## 2. Randomness

- **CSPRNG for anything security-relevant.** "if the hypothetical ability to predict the value of a supposedly random number weakens your security, use a CSPRNG" *(digest)*. That covers tokens, session IDs, nonces, salts, keys and password-reset links. PRNGs are fine for Monte Carlo and A/B buckets.
- **Use the OS source**: `SecureRandom`, `/dev/urandom`, `getrandom`, `secrets` in Python. Entropy doesn't "run out"; the exceptions are early boot and VM snapshot resume. Avoid blocking `/dev/random`.
- **Sizes**: ≥ 128 bits for tokens, 160+ when there are many long-lived tokens; 256-bit secrets for macaroon third-party caveats and keys.
- **Key exchange needs CSPRNG values on both sides**, or an attacker can mimic a formula.

## 3. Primitive choices

- **Authenticated encryption only.** CTR or CBC without a MAC allows bit-flipping (`user=brian` → `user=admin`) and padding oracles. Use AEAD (AES-GCM, ChaCha20-Poly1305); if you must compose, use Encrypt-then-MAC.
- **ECB is broken.** Identical blocks give identical ciphertext, which leaks patterns and enables replay.
- **Nonce reuse is catastrophic.** AES-GCM with a repeated nonce loses almost all security and lets an attacker forge MACs. Random 8-byte explicit nonces have collided in practice. Where randomness or uniqueness is shaky (many servers, devices without good entropy), use SIV/MRAE, 192-bit-nonce XChaCha/XSalsa (NaCl secretbox), or per-message keys from HKDF.
- **MACs: always HMAC** (or KMAC). "There are many wrong ways to construct a secure MAC from a hash function" *(digest)*. Compare tags in constant time.
- **Signatures**: prefer EdDSA; ECDSA needs unique, unbiased nonces (deterministic RFC 6979) or the key leaks; RSA ≥ 3072 bits for long-term security, PSS over PKCS#1 v1.5. Signatures give non-repudiation; MACs can't. Only asymmetric keys let many verifiers exist without each being able to mint.
- **Public-key encryption**: avoid RSA1_5; prefer ECDH-ES (X25519) or RSA-OAEP-256; sign then encrypt (nested) when authenticity matters. Pad guessable plaintexts (RSA without random padding is chosen-plaintext-guessable).
- **Don't compress before encrypting secrets with attacker-influenced data** (CRIME/BREACH length leaks).
- **Don't reveal why decryption failed.** Treat it as no token and log details to an admin-only log. *Why:* error differences are oracles.
- **Hashing vs encryption by usage.** Hash what you only compare (passwords with a slow KDF, tokens with SHA-256); encrypt what you must recover. Hashing something you need back, and storing a symmetric key with the data, are both on the "incorrect crypto" red-flag list.
- **Key sizes**: 128-bit symmetric is fine for short-lived tokens; 256-bit is cheap with AES-NI and gives margin against quantum and batch attacks. A 3072-bit RSA key ≈ a 256-bit EC key ≈ a 128-bit symmetric key.
- **Side channels.** Compare secrets in constant time; non-constant-time AES software and power or EM analysis matter on physically exposed devices.

## 4. TLS and certificates

- **HTTPS everywhere, including internal traffic.** "there is rarely a good reason not to encrypt communications" *(digest)*. TLS also defeats DNS rebinding, DNS cache poisoning and ARP spoofing inside a network. Encryption doesn't hide traffic volume or metadata (encrypted camera traffic reveals when a house is empty).
- **Follow Mozilla's TLS guidelines; don't trust defaults.** "don't trust the default settings that come with web servers and libraries, as those are generally too permissive" *(digest)*. Modern means TLS 1.3 (Intermediate adds 1.2), forward-secret AEAD suites. Test the configuration in CI (testssl.sh, tlsobs `-targetLevel`).
- **Never disable certificate or hostname verification.** "Don't be tempted to disable TLS certificate validation by passing the -k or --insecure options" *(digest)*. Custom Java `SSLParameters` without `setEndpointIdentificationAlgorithm("HTTPS")` skip the hostname check, which allows MITM. Several book samples turn hostname verification off; that's a red flag in review.
- **Internal clients trust only your private CA**, not every public CA. Trust the CA, not the leaf (certificates rotate).
- **Private PKI**: keep the root CA offline and issue from an intermediate (one per cluster, with name constraints); you revoke the intermediate instead of rebuilding everything.
- **Revocation is weak, so keep certificates short-lived.** CRL and OCSP fail open and cached answers go stale; require OCSP stapling if you rely on it. Prefer short-lived certificates with automated renewal and hot reload. "Kubernetes does not support certificate revocation" and most meshes lack it. "Expired certificates are an all too common reason for security issues caused by system unavailability", so monitor expiry, including partners'.
- **Certificate pinning only where you control both sides** (server-to-PSP, mobile to your API), pinning the CA or intermediate plus a backup pin. **HPKP in browsers is dead**: removed after misconfiguration bricked sites. Use Certificate Transparency monitoring and CAA records instead.
- **SSH**: ed25519 keys, one key per person (a shared team key leaks attribution), no password auth, MFA on the bastion, `LogLevel VERBOSE` for fingerprint audit. Don't forward the SSH agent (root on the bastion can use the socket); use ProxyJump instead.

## 5. Encryption at rest: when it helps

- **Name the threat it mitigates.** Disk/volume encryption stops stolen disks and decommissioned drives; it does nothing against SQL injection or a compromised app (transparent decryption). "if... I store the key I use in the same database, then I haven't really achieved much!" *(digest)*. Research how TDE handles keys.
- **Access control first.** "concentrate on basic database access controls before investigating more complex solutions" *(digest)*. Still enable built-in encryption on third-party or cloud hosting, and **always encrypt backups** (outsourced backup providers protect integrity, not confidentiality).
- **Encrypt high-value fields early and narrowly.** Encrypt card numbers at the frontend with a public key and pass opaque blobs; only the processor holds the private key. "Encrypt data when you first see it. Only decrypt on demand" *(digest)*.
- **Envelope encryption with a KMS**: a local DEK encrypts the data, the KMS wraps the DEK; access is granted to the instance role (`kms:Decrypt` on one key). Keys never leave the KMS.
- **Crypto-shredding for erasure**: a per-user key, deleted on request, for append-only logs, backups and event stores.
- **Don't flag redundant crypto as a must-fix**: encrypting data already sent over HTTPS adds complexity without a threat it stops. Call it out as theater.

## 6. Secrets in code, config, env

- **No secrets in source code or images.** "Secrets and credentials must not be stored with application code" *(digest)*. A constant like `PASSWORD = "yC6@SX5O"` is readable by "anyone with access to the codebase" and survives from prototype into production. Keys copied into Docker images are readable by "anyone who downloads the image". A secret deleted in a later image layer is still in the image.
- **No plaintext secrets in resource files or VCS.** "Never store sensitive data in resource files unless it's encrypted". There's no audit of who read them, the whole team has them, history can't be purged, and they differ per environment (unlike code). Use templates (Kustomize) with secrets injected at deploy, or Sops-encrypted values.
- **Environment variables are a weak secret channel.** `/proc/$PID/environ`, `kubectl describe pod`, crash dumps and child processes expose them; they can't hold binary data and only change on restart. Prefer file mounts (in-memory volumes) or fetching from a secret store at start.
- **Base64 is not encryption.** Kubernetes Secrets sit in etcd unencrypted by default; enable encryption with the `kms` provider (aescbc is unauthenticated and the key sits beside the data). Anyone who can create pods in a namespace can read its secrets. → `containers-and-kubernetes.md`.
- **Keystore passwords come from the environment or the platform**, so "developers writing the API do not know the password used for the production environment" *(digest)*.
- **Scan for committed secrets** with GitHub secret scanning and `git-secrets` as a pre-commit hook. Committed means compromised: rotate first, then clean history.
- **Never log secrets.** Make sensitive logging impossible, not switchable: "it is unacceptable to have switches in code that control whether sensitive content should be logged for debugging purposes".
- **Scrub secrets from memory when done** (Heartbleed leaked them); use char arrays you can clear, and read-once wrappers.

## 7. Secret stores and KMS

- **Lifecycle questions**: creation, distribution ("to the right place (and only the right place)"), storage, monitoring, rotation.
- **Secret managers give** encrypted storage, generated short-lived credentials (Vault dynamic DB users), fine-grained access, and an audit trail with alerting.
- **Bootstrapping trust is the hard part.** You need human verification, or access controls you trust (only if all provisioning is gated). Use cloud identity documents or instance roles, or a controller that injects single-use, short-lived bootstrap tokens per pod. A stolen-before-use token makes the pod fail noisily, which is a useful alarm.
- **Trade-offs.** A central secret service holds everything decrypted in memory, is reachable from everywhere, and is an availability dependency. Encrypted-file approaches (Sops with KMS + PGP master keys) leak some metadata. "forcing operators to use tools that frustrate them will only increase the likelihood of a mistake leaking data on the internet" *(digest)*.
- **HSMs** add physical tamper protection (FIPS 140-2), but certification says little about implementation quality. Cloud KMS is usually enough.
- **Use instance or workload identity instead of static cloud keys** (IAM roles, IRSA, workload identity, OIDC federation from CI). *Why:* an AWS key leak equals infrastructure takeover, and Code Spaces went out of business when its root account was taken.

## 8. Rotation, revocation, detection

- **Three R's: rotate, repave, repair.** Rotate secrets every few minutes or hours (ephemeral, in RAM only, per-application users); repave servers from known-good images every few hours; repair (patch) within hours by rebuilding images. Together they "reduce risk by increasing change".
- **Short-lived credentials make leaks harmless.** Operator AWS keys valid for < 1 h are useless by the time they're found on GitHub. Rotation incidents come from not knowing what uses a credential, so keep scopes narrow so rotation is safe.
- **Rotate with an overlap window**: old and new keys are both valid until the old ones expire (JWKS keeps old keys). On compromise, shorten the old key's expiry immediately.
- **Revoke on known leak; don't wait for the schedule.** Automate revoke-and-regenerate.
- **Derive instead of distribute.** HKDF from one master key, with the date in the context, gives daily keys without distribution (Facebook CATs: per client-service keys).
- **Log key lifecycle and usage** and alert on anomalies. Secret stores' access logs are evidence.

## 9. Disagreements

| Debate | Positions | Apply |
|---|---|---|
| Encrypt everything at rest vs pick targets | BM ch. 11: "Assuming everything should be encrypted can simplify things" *(digest)* but costs logging and migration work. ASiA ch. 5: access control first; DB encryption doesn't stop SQLi. | Platform disk/DB encryption on by default (cheap). App-level field encryption only for high-value fields with a named threat and keys held elsewhere. Backups always encrypted. |
| Central secret service (Vault) vs encrypted files (Sops/KMS) | SDO ch. 6 weighs both. BM/ASiA favor dynamic secrets. | Use dynamic, short-lived secrets where the platform supports them. Encrypted-at-rest files for static config secrets. Never plaintext in a repo. |
| Change freeze vs three R's | Traditional: change increases risk. SbD ch. 10: increase change to reduce risk. | Automate rotation and patching first. Repaving needs immutable, automated deploys; don't force it on hand-built systems. |
| Certificate revocation | MSiA ch. 6: CRL/OCSP fail open. ASiA/CSF: meshes and k8s lack revocation. | Short-lived certificates plus automated rotation are the revocation strategy. Keep CRL/OCSP stapling only where long-lived certificates are unavoidable. |
