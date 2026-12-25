<!-- Copyright (c) 2026 ZyvorAI Labs Private Limited. -->
<!-- SPDX-License-Identifier: LicenseRef-Zyvor-Production-2.0 -->
# Licensing

> **Free, with no order** ([Free Use Addendum](https://github.com/zyvorai/zyvor-h2kvm/blob/main/FREE-USE-ADDENDUM.md)): evaluate on any number of nodes for 60 days (no production use), or run up to 3 nodes for your own internal operations, production included. Where this page says a paid order or licence is needed, it means use beyond these grants.

> **Note:** Zyvor is moving to an enterprise subscription model for new quotes: an annual subscription that includes updates and the stated support level. See `docs/SUBSCRIPTION-MODEL.md` in this repository. Rates below apply to existing agreements; contact [sales@zyvor.dev](mailto:sales@zyvor.dev) for current rates.


h2kvm is licensed under the **[Zyvor Production Licence v2.0](../LICENSE)**.

- Under the [Free Use Addendum](https://github.com/zyvorai/zyvor-h2kvm/blob/main/FREE-USE-ADDENDUM.md), evaluation is free for 60 days on any number of nodes (no production use), and use on up to 3 nodes for your own internal operations, production included, is free; beyond that a paid Order is needed.

SPDX identifier used in source headers and package metadata:
`LicenseRef-Zyvor-Production-2.0` (see [`LICENSES/`](../LICENSES/),
[`NOTICE`](../NOTICE)).

Contributions require the [CLA](../CLA.md) and [DCO](../DCO.md) (`git commit -s`). New source files need the `LicenseRef-Zyvor-Production-2.0` SPDX header.

Full text: [`LICENSE`](../LICENSE).



## Commercial license

Production use beyond 3 nodes (see the [Free Use Addendum](https://github.com/zyvorai/zyvor-h2kvm/blob/main/FREE-USE-ADDENDUM.md)) requires a paid commercial license. For a known estate, pay per VM. For support at a quoted price, buy Enterprise.

| License type | Price | Support and updates | Best for |
| --- | --- | --- | --- |
| Per migrated VM | INR 8,499 per migrated VM, one-time, including 18% GST in India; USD 86 per migrated VM excluding tax elsewhere; included at no extra charge in a Transiva project | No ongoing support | Converting N VMs |
| Enterprise subscription | Quoted by Zyvor ([sales@zyvor.dev](mailto:sales@zyvor.dev)) | Updates and the stated support level | Continuous updates and support |

The Enterprise subscription is one quoted price, not metered by VM count. Buy / get a quote: [zyvor.dev/buy](https://zyvor.dev/buy). Contact [sales@zyvor.dev](mailto:sales@zyvor.dev) for custom pricing. Prices: INR incl. 18% GST in India; US dollars excl. tax elsewhere (VAT, GST or sales tax added where applicable). Pay online by UPI, card or netbanking where a buy page exists; international cards work (charged in rupees); or request a US-dollar invoice by bank transfer. A 30-day trial key is available for production evaluation. h2kvm is included at no charge in a Transiva migration project.

Details: [`COMMERCIAL_LICENSE.md`](../COMMERCIAL_LICENSE.md).

## Licence key (30-day trial)

h2kvm verifies a signed licence key (`ZYV1.`) offline against a public key built in; nothing is sent to Zyvor. A 30-day trial key from [sales@zyvor.dev](mailto:sales@zyvor.dev) applies to the paid production licence and support. Enforcement is soft: nothing is disabled when a trial or licence ends or when there is no key. Set `H2KVM_LICENCE_KEY` or put the key in `~/.config/h2kvm/licence.key` (or the file named by `H2KVM_LICENCE_FILE`). The status (`licensed`, `trial`, `licence_expired`, `unlicensed`, `invalid`) is logged at the start of each run and returned as `licence` by the daemon `status` control command.
