---
sidebar_position: 1
---

# Quickstart

h2kvm converts a VM from another hypervisor onto KVM. The `guestkit` extra installs GuestKit, which repairs the guest before the VM is powered on.

```bash
pip install "h2kvm[guestkit] @ https://github.com/zyvorai/zyvor-h2kvm/releases/download/v1.5.0/h2kvm-1.5.0-py3-none-any.whl"
h2kvmctl --help
```

The host needs Linux with `qemu-img`. Repair and disk mounts often need root, or `H2KVM_USE_SUDO=1`.

## A disk you already have

```bash
h2kvmctl --cmd local --vmdk ubuntu.vmdk --to-output ubuntu.qcow2 --backend guestkit
```

That converts the disk and runs GuestKit repair. On Debian or Ubuntu, `chown libvirt-qemu:kvm` the qcow2 before `virsh start`.

## From source

```bash
git clone https://github.com/zyvorai/zyvor-h2kvm.git
cd zyvor-h2kvm
pip install -e ".[full]"
```

## Where to go next

| You want | Go here |
|---|---|
| Product page | [zyvor.dev/h2kvm](https://zyvor.dev/h2kvm) |
| Source | [github.com/zyvorai/zyvor-h2kvm](https://github.com/zyvorai/zyvor-h2kvm) |
| Package | [GitHub releases](https://github.com/zyvorai/zyvor-h2kvm/releases) |
