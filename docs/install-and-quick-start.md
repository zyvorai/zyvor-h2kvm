# Install and quick start

Install h2kvm, run the first conversion, and find the surfaces (CLI, web, operator, Helm). Moved from the README, wording unchanged.

[Back to the README](../README.md) · [Documentation index](README.md)

---

## Install

**v1.5.1** — wheel on [GitHub releases](https://github.com/zyvorai/zyvor-h2kvm/releases). GuestKit, the offline repair engine, is the `guestkit` extra.

```bash
pip install "h2kvm[guestkit] @ https://github.com/zyvorai/zyvor-h2kvm/releases/download/v1.5.1/h2kvm-1.5.1-py3-none-any.whl"
```

From source (extras / development):

```bash
git clone https://github.com/zyvorai/zyvor-h2kvm.git
cd zyvor-h2kvm
pip install -e ".[full]"
```

Host needs Linux with `qemu-img`, `qemu-nbd`, and `losetup`. Repair and NBD mounts often need root or `H2KVM_USE_SUDO=1`.

Shell Completion is optional. Install argcomplete, then see [docs/getting-started/01-Installation.md](getting-started/01-Installation.md#shell-completion-optional).

| Artifact | Where |
|----------|--------|
| **h2kvm 1.5.1** | [GitHub releases](https://github.com/zyvorai/zyvor-h2kvm/releases) |
| **hypersdk-guestkit ≥ 1.2.0** | [PyPI](https://pypi.org/project/hypersdk-guestkit/) |
| **Operator image** | `ghcr.io/zyvorai/zyvor-h2kvm/operator:v1.5.0` |

## Quick start

```bash
# Local VMDK → qcow2 (GuestKit repair is the default backend)
h2kvmctl --cmd local --vmdk ubuntu.vmdk --to-output ubuntu.qcow2 --backend guestkit

# vSphere → repair → Kairon through Veyron (there are no subcommands; --cmd picks the mode)
h2kvmctl --cmd vsphere --vcenter vc.example.com --vc-user admin \
  --vc-password-env VC_PASSWORD --vs-vm web-prod-01 \
  --output-dir ./out --to-output web-prod-01.qcow2 --flatten \
  --deploy-kairon --kairon-veyron-url https://veyron.example:30151 \
  --kairon-namespace vms \
  --kairon-serve 0.0.0.0:8099 --kairon-advertise-url http://10.0.0.5:8099
# Legacy KubeVirt target: replace the --kairon-* flags with --deploy-k8s --k8s-namespace vms

# Web dashboard (Go; build it from a source checkout)
make -C web && ./web/h2kweb
# → https://localhost:5070 (self-signed certificate by default)

# Kubernetes operator
make -C operator deploy   # first set the image in operator/config/manager/
```

| Surface | What you get |
|---------|----------------|
| **CLI** | `h2kvmctl` (`scripts/h2k` wraps the Kubernetes workflow) |
| **Web** | h2kweb dashboard — `web/` |
| **Operator** | K8s / OpenShift — `operator/`, `olm/` |
| **Helm** | Production charts — `helm/` |
| **Fix engine** | GuestKit `run_migrate_repair` + h2kvm injectors |

| You want… | Go here |
|-----------|---------|
| Full docs | [docs/README.md](README.md) |
| Remote SSH deploy | [docs/deployment/deploy-remote.md](deployment/deploy-remote.md) |
| GuestKit wiring | [docs/architecture/GUESTKIT.md](architecture/GUESTKIT.md) |
| Examples | [examples/](../examples/) |
| Licensing | [docs/LICENSING.md](LICENSING.md) |
