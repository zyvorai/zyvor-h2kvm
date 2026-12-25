# h2kvm: why, and how it compares

Why h2kvm, landing on Kairon instead of KubeVirt or on Machina instead of OpenStack, and h2kvm next to Forklift.

[Back to the README](../README.md)

## Why h2kvm

Hypervisor exit fails when the bootloader is wrong, or Windows still points at the old hypervisor, **after** you cut over. h2kvm picks up a disk from wherever the VM lives today, repairs the guest **offline** so it boots on KVM the first time, converts it to qcow2, and lands it on **Kairon** or **Machina**. Nothing is powered on until the disk is fixed.

Leaving VMware should not mean signing up for the next heavyweight: a pod per VM on KubeVirt, or a six-week OpenStack project and a full-time team to run it.

![Where it lands: Kairon + Veyron on Kubernetes, Machina as the private cloud, KubeVirt and OpenStack as legacy targets](ux/readme-where-it-lands.jpg)

| When this happens… | h2kvm gives you… |
|---|---|
| The exit is planned as an 18-month "migration project" | One pipeline: browse → migrate → deploy |
| Guest drivers break on first KVM boot | **GuestKit** offline fix for 35+ OS versions |
| Windows needs a war room of tribal scripts | Automated VirtIO / hivex / RDP path |
| No visibility mid-conversion | **h2kweb** progress · webhooks · email |
| K8s teams are told "VMs on Kubernetes means KubeVirt" | Straight to **Kairon**: no KubeVirt, no CDI, no PVC upload, **0 pods per VM** |
| The private-cloud plan is "stand up OpenStack" | **Machina**: one `machinactl deploy`, a browser UI minutes later |
| Cutover outcomes are unowned | Enterprise: SLA, LTS and CVE under contract, plus PowerShell runbooks |

![Capabilities at a glance: Pick up, Repair, Convert, Land](ux/readme-capabilities.jpg)

<table>
<tr>
<td valign="top" width="33%">
<b>Pick up from anywhere</b><br>
vSphere (govc, datastore, ovftool), ESXi over SSH, Azure, or any VMDK, VHD(X), OVA/OVF or raw file.<br>
<a href="how-it-works.md#where-disks-come-from">Where disks come from</a>
</td>
<td valign="top" width="33%">
<b>Repair offline</b><br>
GuestKit fixes fstab, bootloader, initramfs and hypervisor-aware config before power-on; h2kvm injects cloud-init, first-boot, network, user, service and hostname config.<br>
<a href="guestkit-integration.md">GuestKit in h2kvm</a>
</td>
<td valign="top" width="33%">
<b>Convert and check</b><br>
<code>qemu-img convert</code> to qcow2, then <code>qemu-img check</code> on the result. Or keep the file.<br>
<a href="how-it-works.md#what-happens-to-the-disk">What happens to the disk</a>
</td>
</tr>
<tr>
<td valign="top" width="33%">
<b>Land it on KVM</b><br>
<b>Kairon</b> through Veyron (<code>--deploy-kairon</code>) or a <b>Machina</b> libvirt host (<code>--emit-domain-xml</code>). One target per run.<br>
<sub>Legacy: KubeVirt (<code>--deploy-k8s</code>), OpenStack (<code>--deploy-openstack</code>).</sub><br>
<a href="how-it-works.md#where-the-vm-lands">Where the VM lands</a>
</td>
<td valign="top" width="33%">
<b>Web dashboard</b><br>
The h2kweb dashboard shows progress, with webhooks and email.<br>
<a href="install-and-quick-start.md#quick-start">Quick start</a>
</td>
<td valign="top" width="33%">
<b>Operator and Helm</b><br>
A Kubernetes / OpenShift operator and production Helm charts.<br>
<a href="install-and-quick-start.md#quick-start">Surfaces</a>
</td>
</tr>
</table>

<a id="why-not-kubevirt"></a>

## Why not KubeVirt? Land on Kairon

KubeVirt turns every VM into a Pod. That puts a scheduler round-trip, an image pull, a `virt-launcher` container, libvirt and domain XML on the path to every boot, and h2kvm's own KubeVirt path adds a CDI upload or a PVC copy on top. [Kairon](https://github.com/zyvorai/kairon), driven through [Veyron](https://github.com/zyvorai/veyron), runs each VM straight on KVM as a `Machine`: no pod, no libvirt, no CDI.

<table>
<tr>
<td align="center" width="33%"><h2>14x</h2>lighter idle control plane<br><sub>63 MiB vs 905 MiB</sub></td>
<td align="center" width="33%"><h2>7.4x</h2>faster to SSH, 5 VMs at once<br><sub>24.8 s vs 184.7 s (p50)</sub></td>
<td align="center" width="33%"><h2>10 / 10</h2>VMs up at N=10<br><sub>KubeVirt: 0 of 10 in 600 s</sub></td>
</tr>
</table>

![Kairon vs KubeVirt benchmark: 14x lighter idle control plane, 2.9x faster to SSH for one VM, 7.4x for five, 10 of 10 vs 0 of 10 at ten](assets/stack/veyron-benchmark.jpg)

| | **h2kvm → Kairon** (`--deploy-kairon`) | **h2kvm → KubeVirt** (`--deploy-k8s`, legacy) |
|---|---|---|
| Pods per running VM | **0** | 1 (`virt-launcher`) |
| Getting the disk in | Veyron import; the node fetches it over HTTP(S), pinned by sha256 | containerDisk build, CDI `virtctl image-upload` or a PVC copy |
| libvirt on the boot path | **No** | Yes |
| Hypervisors | **QEMU, Cloud Hypervisor, Firecracker, FluxVM** | QEMU |
| Console, day-2 ops, SSO, SOC | **Veyron, built in** | Bring your own UI |

```bash
h2kvmctl --config vmware-web01.yaml \
  --deploy-kairon \
  --kairon-veyron-url https://veyron.example:30151 \
  --kairon-namespace prod --kairon-cpus 4 --kairon-memory 8Gi \
  --kairon-serve 0.0.0.0:8099 --kairon-advertise-url http://10.0.0.5:8099
```

Benchmark: same node, same Ubuntu 24.04 guest, run back to back against KubeVirt v1.9.0 on 2026-10-04; method and raw data in the [Kairon benchmark](https://github.com/zyvorai/kairon/blob/main/docs/benchmarks/kairon-vs-kubevirt.md). All flags: [Deploy to Kairon](deployment/kairon-deployment.md).

<a id="why-not-openstack"></a>

## Why not OpenStack? Land on Machina

OpenStack is a six-week project and a full-time team before the first VM boots: Keystone, Nova, Neutron, Glance, Cinder, Placement, Horizon, Heat and Octavia, on top of MariaDB/Galera, RabbitMQ and Memcached. [Machina](https://zyvor.dev/machina?utm_source=github&utm_medium=h2kvm&utm_campaign=readme_machina) gives you the same private-cloud primitives from four Rust services on plain Linux + KVM, installed with one command. h2kvm defines the repaired VM on a libvirt host with `--emit-domain-xml`, and Machina runs it from there.

![Machina, the private cloud you install before lunch](assets/stack/machina-share-card.jpg)

![Machina vs OpenStack: same private-cloud primitives, a fraction of the moving parts](assets/stack/machina-vs-openstack.jpg)

| | **Machina** | **OpenStack** (typical IaaS) |
|---|---|---|
| Services to run | **4** Rust services | 9+ services |
| Backing infrastructure | **Embedded SQLite**; optional NATS | MariaDB/Galera, RabbitMQ, Memcached |
| Install | **`./machinactl deploy`** | Kolla-Ansible / OpenStack-Ansible project |
| Smallest useful footprint | **A single KVM host** | A multi-node control plane |
| Network datapath | **Native eBPF**, lease-gated enforcement | Neutron agents + OVS/OVN |
| HA failover and DRS | **Built in** | Masakari + Watcher (separate projects) |
| Browser consoles | **Built into the daemon** | noVNC/SPICE proxy services |
| AI operations | **Zyra AI**, approval-gated | Not included |
| Idle VMs | **Scale to zero**, wake on the first packet | Shelve and unshelve by hand |
| EC2 compatibility | **EC2-compatible endpoint** (`aws` / boto3) | Not included |

<table>
<tr>
<td width="50%"><img src="assets/stack/machina-dashboard-dark.png" alt="Machina dashboard"><br><sub>Dashboard: fleet health, hosts and VMs at a glance.</sub></td>
<td width="50%"><img src="assets/stack/machina-fleet-cloud-dark.png" alt="Machina Fleet Cloud"><br><sub>Fleet Cloud: flavors, images, volumes, security groups and stacks.</sub></td>
</tr>
<tr>
<td width="50%"><img src="assets/stack/machina-native-ebpf-dark.png" alt="Machina native eBPF datapath"><br><sub>Native eBPF: load balancing, DDoS shield, VM isolation and flows.</sub></td>
<td width="50%"><img src="assets/stack/machina-zyra-dark.png" alt="Machina Zyra AI operations"><br><sub>Zyra AI: diagnoses, proposes the fix, waits for approval.</sub></td>
</tr>
</table>

![Kairon vs KubeVirt and Machina vs OpenStack, side by side](ux/readme-vs-kubevirt-openstack.jpg)

## h2kvm vs Forklift (MTV)

![h2kvm vs Forklift (MTV): fix the guest offline, land it where you run KVM](ux/readme-vs.jpg)

| | **h2kvm** | **Forklift / Migration Toolkit for Virtualization** |
|---|---|---|
| Deploy targets | **Kairon** (via Veyron) or a **Machina** libvirt host; legacy KubeVirt and OpenStack; one per run | KubeVirt (OpenShift Virtualization) only |
| Sources | vSphere (govc, datastore, ovftool), ESXi over SSH, Azure, local VMDK / VHD(X) / OVA / OVF / raw files | Source providers such as vSphere, oVirt, OpenStack and OVA |
| Guest conversion | GuestKit `run_migrate_repair` on the disk image, then h2kvm injectors | virt-v2v |
| Output | qcow2, checked with `qemu-img check`; or keep the file | Disks imported into the cluster |
| Where it runs | CLI on a Linux host, h2kweb console, or the Kubernetes / OpenShift operator | An operator inside the cluster |
| VMs on Kubernetes | Kairon: 0 pods per VM | A `virt-launcher` pod per VM |
| Outside Kubernetes | Same pipeline to a Machina libvirt host (`virsh define`); legacy OpenStack (Glance, Nova) | Kubernetes only |
| **Choose Forklift when** | | You are already committed to OpenShift Virtualization and want warm migration from vSphere |

h2kvm is a converter, not a VM platform. With `--deploy-kairon` it calls the Veyron API to create the Kairon `Machine`; with `--emit-domain-xml` it defines the VM on a libvirt host that Machina manages afterwards.

<a id="see-it-in-action"></a>
