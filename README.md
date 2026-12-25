<div align="center">

<img src="docs/assets/hero.svg" width="100%" alt="h2kvm: any hypervisor to KVM, fixed before first boot.">

[![Release](https://img.shields.io/github/v/release/zyvorai/zyvor-h2kvm?label=release&color=0071e3)](https://github.com/zyvorai/zyvor-h2kvm/releases)
[![License: Zyvor Production Licence v2.0](https://img.shields.io/badge/license-Zyvor_Production_Licence_v2.0-0071e3)](LICENSE)

[Quickstart](#quickstart) &nbsp;·&nbsp; [Documentation](docs/README.md) &nbsp;·&nbsp; [How it works](docs/how-it-works.md) &nbsp;·&nbsp; [Comparisons](docs/comparisons.md) &nbsp;·&nbsp; [Demos](docs/demos.md)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/social/h2kvm-flow-dark.svg">
  <img src="docs/social/h2kvm-flow.svg" alt="h2kvm picks up disks from vSphere, ESXi, Azure and local files, repairs them offline with GuestKit, converts to qcow2, then deploys to Kairon through the Veyron API or a Machina libvirt host, with KubeVirt and OpenStack as legacy targets." width="100%">
</picture>

h2kvm picks up a disk from wherever the VM lives today, repairs the guest **offline** so it boots on KVM, converts it to qcow2, and can deploy it. Nothing is powered on until the disk is fixed. ([License](#licence)).

<a id="install"></a><a id="quick-start"></a><a id="60-second-quick-start"></a>

## Quickstart

On a Debian or Ubuntu x86_64 host with Python 3.10 or newer:

```bash
# Prerequisites, and h2kvm in its own virtual environment (system pip refuses to install on current releases)
sudo apt-get update
sudo apt-get install -y python3-venv qemu-utils libvirt-daemon-system libvirt-clients
python3 -m venv h2kvm-venv
./h2kvm-venv/bin/pip install "h2kvm[guestkit,vsphere] @ https://github.com/zyvorai/zyvor-h2kvm/releases/download/v1.5.0/h2kvm-1.5.0-py3-none-any.whl"
export PATH="$PWD/h2kvm-venv/bin:$PATH"

# Local VMDK → qcow2 (GuestKit repair is the default backend). Repair mounts the disk, so it runs as root.
sudo env "PATH=$PATH" h2kvmctl --cmd local --vmdk ubuntu.vmdk --to-output ubuntu.qcow2 --backend guestkit

# vSphere → repair → Kairon via Veyron (there are no subcommands; --cmd picks the mode). Needs govc on PATH.
export VC_PASSWORD='your-vcenter-password'
sudo env "PATH=$PATH" "VC_PASSWORD=$VC_PASSWORD" h2kvmctl --cmd vsphere --vcenter vc.example.com --vc-user admin \
  --vc-password-env VC_PASSWORD --vs-action export_vm --vs-vm web-prod-01 --vm-name web-prod-01 \
  --output-dir ./out --to-output web-prod-01.qcow2 --flatten \
  --deploy-kairon --kairon-veyron-url https://veyron.example:30151 \
  --kairon-serve 0.0.0.0:8099 --kairon-advertise-url http://10.0.0.5:8099

# Local VMDK → repair → libvirt domain defined on a Machina host
sudo env "PATH=$PATH" h2kvmctl --cmd local --vmdk web.vmdk --to-output web.qcow2 --emit-domain-xml --virsh-define
```

Replace the disk, vCenter and Veyron names with yours; [govc](https://github.com/vmware/govmomi/releases) is a separate download. The host needs `qemu-img`, `qemu-nbd` and `losetup`. More: [install, artifacts and surfaces](docs/install-and-quick-start.md) · [remote lab deploy](docs/remote-lab-deploy.md) · [GuestKit](docs/guestkit-integration.md).

<a id="guestkit"></a><a id="remote-lab-deploy"></a><a id="why-h2kvm"></a><a id="how-it-works"></a>

## What you get

| Feature | What it does |
|---|---|
| **Pick up** | vSphere (govc, datastore, ovftool), ESXi over SSH, Azure, or any VMDK, VHD(X), OVA/OVF or raw file. [Sources](docs/how-it-works.md#where-disks-come-from) |
| **Repair offline** | GuestKit fixes fstab, bootloader, initramfs and hypervisor-aware config before power-on; h2kvm injects cloud-init, first-boot, network, user, service and hostname config. [GuestKit](docs/guestkit-integration.md) |
| **Convert and check** | `qemu-img convert` to qcow2, then `qemu-img check` on the result. `--flatten` merges a snapshot chain. |
| **Deploy, or stop** | Kairon through Veyron (`--deploy-kairon`) or a Machina libvirt host (`--emit-domain-xml`), one target per run; or keep the file. [Targets](docs/how-it-works.md#where-the-vm-lands) |
| **Web dashboard** | h2kweb shows progress, with webhooks and email. |
| **Operator and Helm** | A Kubernetes / OpenShift operator and Helm charts. [Surfaces](docs/install-and-quick-start.md#quick-start) |

<a id="why-not-kubevirt"></a><a id="why-not-openstack"></a><a id="see-it-in-action"></a>

## Documentation

| Topic | Pages |
|---|---|
| Start | [All documents](docs/README.md) · [Install and surfaces](docs/install-and-quick-start.md) · [Shell Completion](completions/README.md) (argcomplete) · [Examples](examples/) |
| Migrate | [How it works](docs/how-it-works.md) · [Deploy to Kairon](docs/deployment/kairon-deployment.md) · [Remote deploy](docs/remote-lab-deploy.md) · [GuestKit](docs/architecture/GUESTKIT.md) |
| Background | [Comparisons](docs/comparisons.md) · [Console tour and stack](docs/console-and-stack.md) · [Editions](docs/editions.md) · [Client overview (PDF)](docs/h2kvm-Client-Overview.pdf) |
| Help | [GitHub Issues](https://github.com/zyvorai/zyvor-h2kvm/issues) · [sales@zyvor.dev](mailto:sales@zyvor.dev) · [Product](https://zyvor.dev/h2kvm?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_footer) |

<a id="where-this-fits-the-zyvor-suite"></a><a id="enterprise"></a><a id="why-teams-upgrade"></a>

This repository converts and lands the VM. [The enterprise version](docs/editions.md) adds a readiness gate, a boot check, single sign-on and supported releases.

## Maturity

The source table in [docs/how-it-works.md](docs/how-it-works.md#where-disks-come-from) states what is implemented:

| Source or target | Status |
|---|---|
| vSphere (govc, datastore, ovftool), ESXi over SSH, Azure, local files, folder daemon and manifests | Implemented (ovftool is an external binary) |
| Nutanix AHV | Via [Transiva](https://github.com/zyvorai/zyvor-transiva), then `--cmd local` |
| AWS, Proxmox Backup Server | Library modules only, not reachable from the CLI |
| GCP, Xen, VirtualBox, remote Hyper-V | No pickup code; their disk files (VDI, VHDX) work as local files |
| Kairon deploy via Veyron (`--deploy-kairon`) | Implemented; see [Deploy to Kairon](docs/deployment/kairon-deployment.md) |
| libvirt / Machina host (`--emit-domain-xml`, `--virsh-define`) | Implemented |

<a id="legacy-targets"></a>

### Legacy targets

Kept for teams that cannot move yet. New deployments should land on Kairon or Machina.

| Target | Status |
|---|---|
| KubeVirt (`--deploy-k8s`) | Implemented; containerDisk, CDI upload or PVC copy, then a `kubevirt.io/v1` VirtualMachine with its `virt-launcher` pod |
| OpenStack (`--deploy-openstack`) | Implemented; a failed Glance or Nova step is logged and the run still succeeds by default |

<a id="licensing"></a>

## Licence key (30-day trial)

h2kvm verifies a signed licence key (`ZYV1.`) offline against a public key built in; nothing is sent to Zyvor. A 30-day trial key from [sales@zyvor.dev](mailto:sales@zyvor.dev) applies to the paid production licence and support. Enforcement is soft: nothing is disabled when a trial or licence ends or when there is no key. Set `H2KVM_LICENCE_KEY` or put the key in `~/.config/h2kvm/licence.key` (or the file named by `H2KVM_LICENCE_FILE`). The status (`licensed`, `trial`, `licence_expired`, `unlicensed`, `invalid`) is logged at the start of each run and returned as `licence` by the daemon `status` control command.

## Licence

**Free** on up to 3 nodes for your own use, production included.\
**Free to evaluate** for 60 days on any number of nodes (not for production).\
**Anything else** needs a paid order: [pricing](https://zyvor.dev/pricing) · sales@zyvor.dev

Source-available under the [Zyvor Production Licence v2.0](LICENSE) with the
[Free Use Addendum](FREE-USE-ADDENDUM.md). Those files are the terms; this is a summary.
Earlier releases keep the licence they shipped with.

Contributions: [CLA.md](CLA.md) + [DCO.md](DCO.md) (`git commit -s`); see [CONTRIBUTING.md](CONTRIBUTING.md). New source files need the `LicenseRef-Zyvor-Production-2.0` SPDX header. Report vulnerabilities privately per [SECURITY.md](SECURITY.md).
