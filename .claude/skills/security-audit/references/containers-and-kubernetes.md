# Containers and Kubernetes

Reviewing images, container runtime settings, pod specs, cluster RBAC, network policy, secrets, admission control and runtime detection. Image provenance and registries overlap with `supply-chain-and-dependencies.md`; secret handling in general with `secrets-and-cryptography.md`. Cluster operations (upgrades, autoscaling, observability pipelines, deploy strategy) are owned by **devops-sre** (`references/platform-and-cluster-operations.md`, `deployment-strategies-and-release-safety.md`).

Format: **Rule** → *Why* →. Quotes are verbatim; *(digest)* marks quotes taken from a Notion digest of the book.

Contents: 1. Threat model and isolation strength · 2. Images · 3. Runtime privileges · 4. Host access and breakout paths · 5. Pod spec baseline · 6. Service accounts and RBAC · 7. Network · 8. Secrets and storage · 9. Admission and policy · 10. Control plane and nodes · 11. Runtime detection · 12. Review checklist · 13. Disagreements and source issues

## 1. Threat model and isolation strength

- **Fix hygiene before advanced threat modeling.** "If your systems can be compromised by published CVEs and a copy of Kali Linux, a threat model will not help you!" Supported Kubernetes means the last three minor releases.
- **Model actors and the container lifecycle**: external attackers, attackers with a foothold, insiders, inadvertent actors, CI processes, cloud-provider insiders. Attack vectors: vulnerable code, bad image config (running as root), build-host compromise, registry tampering, bad container config, vulnerable hosts, exposed secrets, flat networks, escapes.
- **Containers share one kernel, which is weaker than VMs.** "it's unlikely that you want to use containers on the same machine as a party that you don't trust". Containers "are generally not considered suitably secure for hard multitenancy environments". For hostile tenants use VMs or sandboxes (gVisor, Kata, Firecracker), chosen by "performance, price, convenience, risk, and the strength of security boundary".
- **Namespaces are an API boundary, not a runtime one.** After an escape, "the Kubernetes namespace boundary makes not one jot of difference".
- **Fix misconfiguration before buying sandboxes.** "Zero-days and container breakouts are rare in comparison to simple security-sensitive misconfigurations." Sandbox sensitive or untrusted workloads (CI, transcoders, deserializers) on dedicated nodes via `RuntimeClass`.
- **The pod is one trust boundary.** Containers in a pod share the network namespace (loopback-only services are reachable), and sidecars are high-value targets.
- **Chains are the real risk.** App RCE → container root → escape → host root is "trivial if your application code is running as root inside the container". Every added boundary breaks the chain.

## 2. Images

- **No secrets in any layer.** "any file that ever existed in any layer can easily be obtained by unpacking the image". "Don't include anything in any layer that you aren't prepared to be seen by anyone who has access to the image." Build history shows the commands.
- **Minimal base and multi-stage builds**: scratch or distroless, no shell or curl for the attacker, fewer patches. A Bash `/dev/tcp` reverse shell is "a good reason to remove Bash from your containers". Strip `kubectl` from images.
- **Non-root `USER` in every Dockerfile.** "the vast majority of container images on public repositories are configured to use root because they don't have a USER setting". Use high ports instead of binding 80 as root. Use `runAsUser` > 10000 to avoid colliding with host UIDs.
- **Pin by digest.** Tags are mutable ("the same tag can be moved from one image to another"), so scan records keyed by tag are unreliable.
- **Protect the build.** Docker-daemon builds = root on the build host: "any user who can trigger a docker build on this machine can also perform a docker run". Use daemonless/rootless builders and harden build machines "as if they were as important as the production cluster itself".
- **Install software through package managers only.** Installs via `curl` are invisible to scanners.
- **Scan at build and continuously.** Fail the build above a severity threshold and rescan deployed images ("A very common approach is to rescan all deployed images every 24 hours"). Use distro advisories, not just NVD (backports). Expect scanner disagreement, and allowlist accepted findings explicitly. Scanning is minimum viable security, not the whole program.
- **Gate third-party images**: verify signatures and checksums, scan for CVEs and malware, re-sign, push to an internal registry; allow only trusted registries.
- **Review deployment YAML like code.** "please don't run them without carefully checking that they do not include insecure settings!"; one changed character in a registry URL runs a malicious image.

## 3. Runtime privileges

- **Root in container = root on host** without user namespaces. "Root inside the container is root on the host". Use user namespaces or rootless runtimes so an escapee lands as an unprivileged user (Kubernetes `hostUsers: false`; Docker `userns-remap` or rootless).
- **Drop all capabilities, add back only what's needed.** Dangerous ones: SYS_ADMIN (mount, effectively privileged), NET_RAW (on by default in runc; ARP/DNS spoofing, and UDP bypasses TCP meshes), NET_ADMIN (bypass mesh rules in a shared netns), SYS_PTRACE, SYS_MODULE, DAC_OVERRIDE, SETUID/SETGID.
- **`allowPrivilegeEscalation: false` / `--no-new-privileges`** blocks setuid escalation; flag setuid binaries in images.
- **Read-only root filesystem + tmpfs where needed**; forbid runtime package installs (unscanned, and "you won't know which containers to kill and redeploy").
- **Seccomp `RuntimeDefault` everywhere**; Kubernetes doesn't apply it by default, so enable it with kubelet `--seccomp-default`. Use custom profiles for tools that need more, never `Unconfined`. AppArmor/SELinux for MAC. These don't stop kernel bugs (Dirty COW).
- **CPU, memory and pids limits** against noisy neighbors, fork bombs and cryptomining; "cgroups v1 are not a security boundary".

## 4. Host access and breakout paths

- **`--privileged` ≈ host root.** It disables everything but the PID namespace: "all but the process namespace is disabled, virtual filesystems are unmasked, LSMs are disabled, and all capabilities are granted". Root can then mount the host disk.
- **The Docker/containerd socket is host root.** "access to the Docker socket is effectively the equivalent of root access on the host"; "it's exceptionally bad practice to run a CI/CD pipeline that mounts a Docker socket in a production cluster". The docker group counts too.
- **Writable hostPath = node takeover.** `/` lets a pod rewrite cron, `/etc/shadow` or systemd units; `/var/log` plus symlinks reads host files via `kubectl logs`; and "Any filesystem that an attacker can write a symlink to is vulnerable". Avoid hostPath; if unavoidable, use an exact path, read-only.
- **Host namespaces.** hostPID (+privileged) gives `nsenter` into PID 1 and access to the host root filesystem; hostNetwork **evades network policy** and reaches host-loopback services; hostIPC reaches `/dev/shm`.
- **Probes and runtime images are attack primitives.** Anyone who can create pods can make kubelet probes hit host-network endpoints; a malicious image can attack the runtime (runc CVE-2019-5736).

## 5. Pod spec baseline

```yaml
securityContext:            # pod + container
  runAsNonRoot: true
  runAsUser: 10001
  allowPrivilegeEscalation: false
  readOnlyRootFilesystem: true
  capabilities: { drop: ["ALL"] }
  seccompProfile: { type: RuntimeDefault }
automountServiceAccountToken: false   # unless the pod calls the API server
# never: privileged, hostPID, hostIPC, hostNetwork, hostPath (write), docker.sock
resources: { limits: { cpu:..., memory:... } }
```
"The securityContext is your most effective tool to prevent container breakout." An empty securityContext means root with default capabilities. Enforce the Restricted Pod Security Standard via admission.

## 6. Service accounts and RBAC

- **One service account per workload; no automount unless needed.** The default SA is shared by all pods in the namespace (and under Istio it's a shared mTLS identity). "If you have a Pod that doesn't need to access the API server, it's recommended that you not provision the token secret".
- **Service-account abuse is the first post-RCE move**: read the mounted token, then `kubectl auth can-i --list`. "The Kubernetes API server shouldn't be accessible to any client that doesn't directly require it", including pods. Moving the token path is obscurity.
- **Bound (projected) tokens**: legacy secret-based tokens "never expire". Bound tokens add expiry and audience, but rotation "only protects the service account after the attack has completed".
- **Never bind workloads or broad groups to `cluster-admin`.** One book's examples bind all `system:serviceaccounts`, or an app SA, to `cluster-admin`, which makes every pod a cluster admin. Use a namespaced Role with minimal verbs. A ClusterRoleBinding to `cluster-admin` for a workload is a critical finding.
- **Dangerous RBAC grants to flag** (reviewer judgment from Kubernetes RBAC good practice; HK covers them only lightly): `*` verbs or resources; `create pods`/workloads in privileged namespaces; `get/list/watch secrets`; `pods/exec`, `pods/attach`, `nodes/proxy`; `escalate`, `bind`, `impersonate`; write access to admission webhooks, CRDs of policy engines or RBAC objects; `serviceaccounts/token create`. *Why:* each lets a principal reach cluster admin or read every secret.
- **Test Operators' RBAC** (they're "often highly privileged") and alert when it changes.
- **Labels are security-relevant and unvalidated.** A typo silently excludes a pod from network and admission policy. Don't rely on apply ordering (policy in the same YAML may land after the workload).

## 7. Network

- **Default-deny ingress *and* egress per namespace**, then allow explicitly. "You should never, ever run a Kubernetes cluster without restricting network traffic in some form or shape." Every pod can reach every other pod, the nodes and cloud metadata by default.
- **Policies need an enforcing CNI** ("Kubernetes does not itself enforce them"). Policies combine as a union, so review them all together; declare both Ingress and Egress types.
- **Block pod → node and pod → cloud metadata** (IMDS); follow provider guidance. *Why:* SSRF or RCE in a pod steals node or cloud credentials (Capital One pattern).
- **Encrypt pod traffic** (CNI WireGuard/IPsec or a mesh); by default it's unencrypted. Give workloads cryptographic identity (SPIFFE/SPIRE).
- **Mesh caveats**: it protects only pods with the sidecar; in Envoy meshes UID 1337 bypasses the sidecar; the Envoy admin port is reachable from the app container. Keep L3/L4 policy underneath.
- **Cluster DNS enumerates every service by default**; the kubelet read-only port (10255) leaks pod data, so close it. Internal services use ClusterIP, never LoadBalancer.

## 8. Secrets and storage

- **Kubernetes Secrets are base64, stored unencrypted in etcd by default.** Enable encryption at rest with the KMS provider (aescbc keeps the key beside the data); external stores (Vault, cloud KMS) for rotation and audit.
- **Files on in-memory volumes over env vars.** Env vars show up in crash dumps, `inspect`/`describe` and `/proc/<pid>/environ`. ConfigMaps are cleartext and not for credentials.
- **Anyone who can create pods in a namespace can read its secrets; node root reads every pod's secrets.** "root on the node is as powerful as all the workloads it's running". Keep sensitive workloads on dedicated nodes.
- **Volumes are where isolation leaks**: avoid cross-pod persistent-volume access, mount read-only when possible, and remove deprecated risky volume types (`gitRepo` ran git on the host as the kubelet).

## 9. Admission and policy

- **Enforce image and pod policy at admission**: scanned, signed, from trusted registries, non-root, no privileged. "If there isn't a check to ensure that only scanned images can be deployed, it would be relatively easy to bypass the vulnerability scanner."
- **Admission webhooks fail open by default.** Gatekeeper and Kyverno let requests through when the engine is down. Set `failurePolicy: Fail`, run the engine highly available, and test policies in CI. Policy code has its own bugs (loose regexes, image-name prefix checks).
- **PodSecurityPolicy is gone** (removed in 1.25). Use Pod Security Admission (Baseline/Restricted) or a policy engine.
- **GitOps**: humans get Git credentials only; "only the automated GitOps operator has permissions for modifying the running system".

## 10. Control plane and nodes

- **The API server and etcd are cluster root.** Firewall etcd so only the API server reaches it ("etcd should be secured by firewalling it to the API server only"), don't run etcd as in-cluster pods, and integrate KMS. The controller-manager node holds `ca.key`/`sa.key`.
- **NodeRestriction**, so a compromised kubelet can't relabel its node to attract sensitive pods.
- **Hardened, immutable hosts**: dedicated, minimal OS, CIS benchmarks, replace rather than patch ("Treating hosts as immutable makes intrusions easier to detect.").
- **Kubernetes can't revoke client certificates**: "Kubernetes does not support certificate revocation". Use OIDC or short-lived credentials for humans.
- **Repave long-lived workloads.** "Sensitive workloads running for more than 30 days will be safer if they're rebuilt in CI/CD".

## 11. Runtime detection

- **Profile expected behavior per image** (one job per image): network flows, executables, files, UIDs, syscalls. Alert on unexpected shells ("there is very little difference between an attacker opening a reverse shell... and an administrator opening a shell"), on unexpected root, and on drift (fingerprint-based drift prevention).
- **eBPF detection (Falco/Tracee) detects but doesn't block**; pair it with enforcement. Auto-kill has costs (lost forensic evidence, kill/recreate loops).
- **Audit for persistence**: new static pods, mutating webhooks, CronJobs, lifecycle hooks, exec probes, shadow API servers. Ship audit logs off-host via the webhook backend (local logs can be blackholed; payloads > 256 KB evade storage).
- **Detection disabled because "too noisy" is itself a finding.**
- **Log container events**: start and stop with image and user, secret access, privilege changes, drift, connections, mounts, and failed actions as reconnaissance signals.

## 12. Review checklist (condensed)

- [ ] Non-root everywhere; user namespaces or rootless where possible
- [ ] No `privileged`, host namespaces, writable hostPath, runtime sockets
- [ ] Capabilities dropped (`ALL`), `allowPrivilegeEscalation: false`, RuntimeDefault seccomp, read-only root FS
- [ ] Resource limits set
- [ ] Minimal images, pinned by digest, scanned at build and daily, signed, admitted only if compliant
- [ ] Per-workload SA, no token automount unless needed, no `cluster-admin` bindings for workloads, no wildcard RBAC
- [ ] Default-deny network policy on an enforcing CNI; metadata and nodes blocked; traffic encrypted
- [ ] Secrets as files, etcd encryption with KMS, no secrets in images, env or ConfigMaps
- [ ] Admission webhooks `failurePolicy: Fail`, policies tested in CI
- [ ] Runtime detection with audit logs shipped off-host

## 13. Disagreements and source issues

| Topic | Positions | Apply |
|---|---|---|
| etcd encryption default | MSiA ch. 11: encrypted by default since 1.7. CSF, HK, ASiA: not by default. | MSiA is wrong. Verify `EncryptionConfiguration` with the KMS provider. |
| Default capabilities | CSF text says the default set includes `CAP_SYS_ADMIN`; its own output and current runtimes exclude it. | Treat any `SYS_ADMIN` add as privileged-equivalent. |
| User namespaces | CSF: strongly recommended. HK ch. 3: historically a rich source of kernel bugs. | Use them (Kubernetes `hostUsers: false`, now beta/GA) for untrusted workloads, alongside seccomp; keep kernels patched. |
| mTLS everywhere | CSF: mTLS between containers broadly. ASiA: mTLS adds value only when the identity is used for authorization. | Mesh mTLS plus AuthorizationPolicy on principals. mTLS alone isn't access control. |
| Outdated tooling in the books | PSP, Notary v1/DCT, Kritis, cgroup v1-only claims, seccomp "alpha". | Use PSA/Kyverno/Gatekeeper, cosign/Notation, cgroup v2, GA seccompProfile. |
