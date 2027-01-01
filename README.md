<div align="center">

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/hero.png">
  <img src="docs/assets/hero.gif" width="100%" alt="h2kvm: a disk is picked up from vSphere, ESXi, Azure or a file, repaired while powered off, converted to qcow2 and only then powered on under KVM.">
</picture>

[![Release](https://img.shields.io/github/v/release/zyvorai/zyvor-h2kvm?label=release&color=0071e3)](https://github.com/zyvorai/zyvor-h2kvm/releases)
[![License: Zyvor Production Licence v2.0](https://img.shields.io/badge/license-Zyvor_Production_Licence_v2.0-0071e3)](LICENSE)

**Move a VM to KVM and fix the guest before it ever boots there.**

[See it run](#see-it-run) &nbsp;·&nbsp; [Quickstart](#quickstart) &nbsp;·&nbsp; [How it works](#how-it-works) &nbsp;·&nbsp; [Status](#maturity) &nbsp;·&nbsp; [Documentation](docs/README.md) &nbsp;·&nbsp; [Comparisons](docs/comparisons.md)

</div>

h2kvm picks up a disk from wherever the VM lives today, repairs the guest **offline** so it boots on KVM, converts it to qcow2, and can deploy it. Nothing is powered on until the disk is fixed. ([License](#licence)).

<a id="see-it-in-action"></a>

## See it run

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="docs/assets/demo.png">
  <img src="docs/assets/demo.gif" width="100%" alt="Terminal replay of the local VMDK quickstart: sanity checks pass, a disk controller mismatch is found, GuestKit repairs the guest offline, the disk is converted to qcow2 and checked, and a libvirt domain XML is written.">
</picture>

<sub>The libvirt command from the quickstart, on a stand-in disk made from an Ubuntu 24.04 cloud image in [CI](.github/workflows/quickstart.yml). Lines are selected and shortened; playback speed is not run time.</sub>

<a id="install"></a><a id="quick-start"></a><a id="60-second-quick-start"></a>

## Quickstart

On a Debian or Ubuntu x86_64 host with Python 3.10 or newer:

```bash
# Prerequisites, and h2kvm in its own virtual environment (system pip refuses to install on current releases)
sudo apt-get update
sudo apt-get install -y python3-venv qemu-utils libvirt-daemon-system libvirt-clients
python3 -m venv h2kvm-venv
./h2kvm-venv/bin/pip install "h2kvm[guestkit,vsphere] @ https://github.com/zyvorai/zyvor-h2kvm/releases/download/v1.5.3/h2kvm-1.5.3-py3-none-any.whl"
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

Replace the disk, vCenter and Veyron names with yours; [govc](https://github.com/vmware/govmomi/releases) is a separate download. The host needs `qemu-img`, `qemu-nbd` and `losetup`. More: [install, artifacts and surfaces](docs/install-and-quick-start.md) · [remote lab deploy](docs/deployment/deploy-remote.md) · [GuestKit](docs/guestkit-integration.md).

<a id="guestkit"></a><a id="remote-lab-deploy"></a><a id="why-h2kvm"></a>

## What you get

<table>
<tr>
<td width="33%" valign="top">

**Pick up anywhere**

vSphere (govc, datastore, ovftool), ESXi over SSH, Azure, or any VMDK, VHD(X), OVA/OVF or raw file. [Sources](docs/how-it-works.md#where-disks-come-from)

</td>
<td width="33%" valign="top">

**Repair offline**

GuestKit fixes fstab, bootloader, initramfs and hypervisor-aware config before power-on. [GuestKit](docs/guestkit-integration.md)

</td>
<td width="33%" valign="top">

**Make it yours**

Inject cloud-init, first-boot, network, user, service and hostname config into the powered-off disk.

</td>
</tr>
<tr>
<td width="33%" valign="top">

**Convert and check**

`qemu-img convert` to qcow2, then `qemu-img check` on the result. `--flatten` merges a snapshot chain.

</td>
<td width="33%" valign="top">

**Deploy, or stop**

Kairon through Veyron, or a Machina libvirt host, one target per run; or just keep the file. [Targets](docs/how-it-works.md#where-the-vm-lands)

</td>
<td width="33%" valign="top">

**Run it your way**

CLI, h2kweb dashboard with webhooks and email, or a Kubernetes / OpenShift operator and Helm charts. [Surfaces](docs/install-and-quick-start.md#quick-start)

</td>
</tr>
</table>

<a id="how-it-works"></a>

## How it works

```mermaid
flowchart LR
  subgraph SRC["Pick up"]
    VS["vSphere"]
    ESX["ESXi over SSH"]
    AZ["Azure"]
    F["VMDK, VHD(X), OVA/OVF, raw"]
  end
  subgraph H["h2kvm, disk powered off"]
    I["Inspect and flatten"] --> R["GuestKit repair<br/>+ h2kvm injectors"] --> C["qemu-img convert<br/>+ qemu-img check"]
  end
  VS --> I
  ESX --> I
  AZ --> I
  F --> I
  C --> Q[("qcow2")]
  Q -->|"--deploy-kairon"| K["Kairon Machine<br/>via Veyron API"]
  Q -->|"--emit-domain-xml<br/>--virsh-define"| M["libvirt / Machina host"]
  Q -.->|"--deploy-k8s"| KV["KubeVirt (legacy)"]
  Q -.->|"--deploy-openstack"| OS["OpenStack (legacy)"]
```

There are no subcommands: `--cmd` picks the mode. Details: [how h2kvm works](docs/how-it-works.md).

<a id="why-not-kubevirt"></a><a id="why-not-openstack"></a>

## Web console

<img src="docs/client-presentations/screenshots/04-migrate.png" width="100%" alt="h2kvm web console, Migrate page: start from a provider VM or a disk image on the server, or from a built-in preset.">

<sub>The Migrate page of the web console. The [status table](#maturity) below says which sources and targets are implemented. [Console tour](docs/console-and-stack.md).</sub>

## Maturity

**Know before you start**

- CI runs the local quickstart on every pull request and checks the qcow2 with `qemu-img check`. **It does not boot the converted disk.**
- The vSphere-to-Veyron command is only checked as far as connecting: CI has no vCenter or Veyron.
- On a sparse VMDK the pre-migration inspection can log `[FATAL] Extent size mismatch` and the run still continues (seen in CI).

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

## Documentation

| Topic | Pages |
|---|---|
| Start | [All documents](docs/README.md) · [Install and surfaces](docs/install-and-quick-start.md) · [Shell Completion](completions/README.md) (argcomplete) · [Examples](examples/) |
| Migrate | [How it works](docs/how-it-works.md) · [Deploy to Kairon](docs/deployment/kairon-deployment.md) · [Remote deploy](docs/deployment/deploy-remote.md) · [GuestKit](docs/architecture/GUESTKIT.md) |
| Background | [Comparisons](docs/comparisons.md) · [Console tour and stack](docs/console-and-stack.md) · [Editions](docs/editions.md) · [Client overview (PDF)](docs/h2kvm-Client-Overview.pdf) |
| Help | [GitHub Issues](https://github.com/zyvorai/zyvor-h2kvm/issues) · [sales@zyvor.dev](mailto:sales@zyvor.dev) · [Product](https://zyvor.dev/h2kvm?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_footer) |

<a id="where-this-fits-the-zyvor-suite"></a><a id="enterprise"></a><a id="why-teams-upgrade"></a>

This repository converts and lands the VM. [The enterprise version](docs/editions.md) adds a readiness gate, a boot check, single sign-on and supported releases.

<a id="licensing"></a>

A signed licence key is optional to run: enforcement is soft and nothing is sent to Zyvor. [Licence keys and the 30-day trial](docs/LICENSING.md#licence-key-30-day-trial).

## Licence

**Free** on up to 3 nodes for your own use, production included.\
**Free to evaluate** for 60 days on any number of nodes (not for production).\
**Anything else** needs a paid order: [pricing](https://zyvor.dev/pricing) · sales@zyvor.dev

Source-available under the [Zyvor Production Licence v2.0](LICENSE) with the
[Free Use Addendum](FREE-USE-ADDENDUM.md). Those files are the terms; this is a summary.
Earlier releases keep the licence they shipped with.

Contributions: [CLA.md](CLA.md) + [DCO.md](DCO.md) (`git commit -s`); see [CONTRIBUTING.md](CONTRIBUTING.md). New source files need the `LicenseRef-Zyvor-Production-2.0` SPDX header. Report vulnerabilities privately per [SECURITY.md](SECURITY.md).
