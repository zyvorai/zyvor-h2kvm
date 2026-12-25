<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/social/h2kvm-banner-dark.png">
  <img src="docs/social/h2kvm-banner-light.png" width="840" alt="h2kvm: any hypervisor to KVM, fixed before first boot.">
</picture>

[![Release](https://img.shields.io/github/v/release/zyvorai/zyvor-h2kvm?label=release&color=0071e3)](https://github.com/zyvorai/zyvor-h2kvm/releases)
[![License: Zyvor Production Licence v2.0](https://img.shields.io/badge/license-Zyvor_Production_Licence_v2.0-0071e3)](LICENSE)

[Quickstart](#quickstart) &nbsp;·&nbsp; [Documentation](docs/README.md) &nbsp;·&nbsp; [How it works](docs/how-it-works.md) &nbsp;·&nbsp; [Comparisons](docs/comparisons.md) &nbsp;·&nbsp; [Demos](docs/demos.md)

</div>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/social/h2kvm-flow-dark.svg">
  <img src="docs/social/h2kvm-flow.svg" alt="h2kvm picks up disks from vSphere, ESXi, Azure and local files, repairs them offline with GuestKit, converts to qcow2, then deploys to Kairon through the Veyron API or a Machina libvirt host, with KubeVirt and OpenStack as legacy targets." width="100%">
</picture>

h2kvm picks up a disk from wherever the VM lives today, repairs the guest **offline** so it boots on KVM, converts it to qcow2, and can deploy it. Nothing is powered on until the disk is fixed. **Production use beyond 3 nodes (see the [Free Use Addendum](FREE-USE-ADDENDUM.md)) needs a paid licence** ([License](#license)).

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
  --vc-password-env VC_PASSWORD --vs-action export_vm --vm-name web-prod-01 \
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

## Production licence

Production use beyond 3 nodes (see the [Free Use Addendum](FREE-USE-ADDENDUM.md)) needs a commercial licence. Pricing and terms are in [COMMERCIAL_LICENSE.md](COMMERCIAL_LICENSE.md), [docs/LICENSING.md](docs/LICENSING.md) and [docs/SUBSCRIPTION-MODEL.md](docs/SUBSCRIPTION-MODEL.md); a 30-day trial key is available from [sales@zyvor.dev](mailto:sales@zyvor.dev).

## Licence key (30-day trial)

**Free, with no order** ([h2kvm Free Use Addendum](FREE-USE-ADDENDUM.md)): evaluate on any number of nodes for 60 days (no production use), or run up to 3 nodes, production included. This applies where other text here says a paid order is needed.

h2kvm verifies a signed licence key (`ZYV1.`) offline against a public key built in; nothing is sent to Zyvor. A 30-day trial key from [sales@zyvor.dev](mailto:sales@zyvor.dev) applies to the paid production licence and support. Enforcement is soft: nothing is disabled when a trial or licence ends or when there is no key. Set `H2KVM_LICENCE_KEY` or put the key in `~/.config/h2kvm/licence.key` (or the file named by `H2KVM_LICENCE_FILE`). The status (`licensed`, `trial`, `licence_expired`, `unlicensed`, `invalid`) is logged at the start of each run and returned as `licence` by the daemon `status` control command.

## License

h2kvm is source-available under the **[Zyvor Production Licence v2.0](LICENSE)** (SPDX `LicenseRef-Zyvor-Production-2.0`).

- **Evaluation:** Under the [Free Use Addendum](FREE-USE-ADDENDUM.md), evaluation is free for 60 days on any number of nodes (no production use), and use on up to 3 nodes for your own internal operations, production included, is free; beyond that a paid Order is needed.
- **Production and any other use** (customer workloads, SaaS, managed services, OEM, redistribution, and other revenue-generating use) needs a paid Order under the Zyvor Production Licence v2.0, as an annual enterprise subscription. Plans, support levels and terms: [docs/SUBSCRIPTION-MODEL.md](docs/SUBSCRIPTION-MODEL.md) · [licensing](docs/LICENSING.md) · [licensing model](docs/legal/LICENSING-MODEL.md) · [Pricing](https://zyvor.dev/pricing?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_license) · [sales@zyvor.dev](mailto:sales@zyvor.dev).

Commercial terms are issued separately: [https://zyvor.dev](https://zyvor.dev?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_footer). New quotes follow an annual enterprise subscription model (see `docs/SUBSCRIPTION-MODEL.md`); the published price is **INR 8,499 per migrated VM, one-time, including 18% GST in India, or USD 86 per migrated VM excluding tax elsewhere** (included at no charge in a Transiva project), or an Enterprise subscription quoted by Zyvor. A 30-day trial key is available for production evaluation. Buy / get a quote: [zyvor.dev/buy](https://zyvor.dev/buy#h2kvm) or [sales@zyvor.dev](mailto:sales@zyvor.dev) for custom pricing. Prices: INR incl. 18% GST in India; US dollars excl. tax elsewhere (VAT, GST or sales tax added where applicable). Pay online by UPI, card or netbanking where a buy page exists; international cards work (charged in rupees). Orders of USD 5,000 or more and quotes are invoiced in USD through Skydo. See [COMMERCIAL_LICENSE.md](COMMERCIAL_LICENSE.md) and [docs/LICENSING.md](docs/LICENSING.md).

Contributions: [CLA.md](CLA.md) + [DCO.md](DCO.md) (`git commit -s`); see [CONTRIBUTING.md](CONTRIBUTING.md). New source files need the `LicenseRef-Zyvor-Production-2.0` SPDX header. Report vulnerabilities privately per [SECURITY.md](SECURITY.md).
