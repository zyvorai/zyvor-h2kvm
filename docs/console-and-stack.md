# Console tour and the Zyvor stack

Screenshots, demo videos and where h2kvm fits among the other Zyvor tools.

[Back to the README](../README.md)

## See it live

<div align="center">

<img src="client-presentations/screenshots/02-dashboard.png" alt="h2kvm migration console dashboard" width="820">

<sub>Dashboard: getting-started checklist, start a migration, and migration counts.</sub>

<img src="client-presentations/screenshots/04-migrate.png" alt="h2kvm Migrate hub" width="820">

<sub>Migrate: start from a provider VM or a disk image, or open a built-in preset.</sub>

<img src="client-presentations/screenshots/03-providers.png" alt="h2kvm Providers page" width="820">

<sub>Providers: connect vSphere, Azure or AWS to discover VMs.</sub>

</div>

**Demos:** [live console tour](https://www.youtube.com/watch?v=lQP1sd5Ftkc) · [full tutorial](https://www.youtube.com/watch?v=SF8N7gFPS0Q) · [feature deep dive](https://www.youtube.com/watch?v=etel7HPgm-U) · [all demos](demos.md)

<a id="how-it-works"></a>

## Part of the Zyvor stack

GuestKit and h2kvm fix the disk and land the VM. Where it lands decides the Zyvor product you run it on: on Kubernetes that is [Kairon](https://github.com/zyvorai/kairon) with [Veyron](https://github.com/zyvorai/veyron) as the command center; for a private cloud it is [Machina](https://zyvor.dev/machina?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_suite). The full role table is in [docs/zyvor-suite.md](zyvor-suite.md).

| Product | Role next to h2kvm | Operates the VM afterwards |
|---|---|---|
| **h2kvm** | Any hypervisor to KVM: pick up, repair offline, convert, deploy | |
| **[GuestKit](https://github.com/zyvorai/zyvor-guestkit)** | The offline repair engine h2kvm calls (`h2kvm[guestkit]`, `run_migrate_repair`) | |
| **[Transiva](https://github.com/zyvorai/zyvor-transiva)** | Exports VMs (including Nutanix AHV); feed its file to `--cmd local` | |
| **[Kairon](https://github.com/zyvorai/kairon)** | The VM engine `--deploy-kairon` lands on: a `Machine` on KVM, 0 pods per VM | Yes, on Kubernetes |
| **[Veyron](https://github.com/zyvorai/veyron)** | The API h2kvm calls for `--deploy-kairon`, and the console, CLI and day-2 ops for Kairon | Yes, on Kubernetes |
| **[Machina](https://zyvor.dev/machina?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_suite)** | Private cloud for the libvirt hosts `--emit-domain-xml` lands on: Fleet Cloud, HA/DRS, eBPF, Zyra AI | Yes, on your own hosts |
| [Zorvia](https://github.com/zyvorai/zyvor-zorvia) · [Zeus OS](https://zyvor.dev/zeus-os?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_suite) | For VMs on the legacy KubeVirt target (`--deploy-k8s`); no API link from h2kvm | Legacy |

<div align="center">

<img src="social/migration-path-dark.jpg" alt="VMware to Kairon or Machina, one path: Transiva exports, h2kvm converts and deploys, GuestKit repairs, then the VM lands on Kairon via Veyron or on Machina. KubeVirt and OpenStack remain as legacy targets." width="820">

</div>

**VMware to Kairon or Machina:** [Transiva](https://github.com/zyvorai/zyvor-transiva) (export) → h2kvm (convert and deploy, Zyvor Production Licence) → GuestKit (repair) → [Kairon](https://github.com/zyvorai/kairon) + [Veyron](https://github.com/zyvorai/veyron) on Kubernetes, or [Machina](https://zyvor.dev/machina?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_suite) on your own hosts. Each is a separate tool with its own licence; h2kvm needs a paid licence beyond the free grants of the [Free Use Addendum](https://github.com/zyvorai/zyvor-h2kvm/blob/main/FREE-USE-ADDENDUM.md) for production use.

→ [zyvor.dev](https://zyvor.dev)
