# h2kvm and h2kvm Enterprise

What the enterprise version adds to this repository.

[Back to the README](../README.md)

## h2kvm Enterprise: what is different

This repository converts and lands the VM. **[The enterprise version](https://zyvor.dev/h2kvm?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_edition)** adds proof around it: a readiness gate before conversion, a boot check after it, single sign-on and supported releases.

| | **This repository** | **h2kvm Enterprise** |
|---|---|---|
| **Before conversion** | — | **Readiness gate**: a GuestKit check that can stop the run below a score you set |
| **After conversion** | `qemu-img check` on the disk | Adds a **boot test** of a throwaway copy (Linux with systemd); an unhealthy guest fails the run |
| **Source disk and data disks** | Guest fixes on the disk you give it | **Fixes on an overlay** by default, so the input is never written; a **data-disk** mode |
| **Guest setup** | cloud-init from config files | Adds **static IP, DNS, user and SSH key** from the command line |
| **Web console sign-in** | Linux accounts, optional API key | Adds **OIDC single sign-on** |
| **AI agents** | — | **MCP server** for the web console |
| **Where it lands** | **Kairon**, libvirt (Machina), KubeVirt, OpenStack | libvirt, KubeVirt, OpenStack. Kairon deploy is in this repository |
| **Support** | GitHub Issues | **Enterprise subscription** with response targets, up to 24x7 critical intake |

Production use of either needs a paid licence beyond the free grants of the [Free Use Addendum](https://github.com/zyvorai/zyvor-h2kvm/blob/main/FREE-USE-ADDENDUM.md). Plans: [docs/SUBSCRIPTION-MODEL.md](SUBSCRIPTION-MODEL.md)
