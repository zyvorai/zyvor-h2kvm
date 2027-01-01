# h2kvm Roadmap

This directory collects ideas for future h2kvm work.

## Implemented

Advanced Windows support (license, Active Directory, application compatibility and performance handling) is implemented under `h2kvm/fixers/windows/`. See the [Windows migration guide](../guides/windows-migration-guide.md) and the [configuration schema](../reference/windows-configuration-schema.md).

## Future Roadmap Ideas

### 1. Enhanced Linux Support
**Target**: v0.3.0
**Estimated Effort**: 2-3 weeks

- Advanced systemd service management
- UEFI Secure Boot handling
- Custom initramfs generation
- Network bonding and bridging migration
- SELinux/AppArmor policy preservation
- LVM snapshot-based migrations

### 2. Cloud Provider Integrations
**Target**: v0.4.0
**Estimated Effort**: 4-6 weeks

- AWS Direct Connect for low-latency transfers
- Azure ExpressRoute integration
- GCP interconnect support
- Multi-cloud batch migrations
- Cloud-native backup integration (AWS Backup, Azure Backup)
- Cost estimation and optimization

### 3. Advanced Networking
**Target**: v0.5.0
**Estimated Effort**: 3-4 weeks

- SR-IOV network configuration
- DPDK-enabled VirtIO
- Complex VLAN topologies
- Network QoS preservation
- Multi-NIC bonding configurations
- IPv6 full support

### 4. Kubernetes Operator Enhancements
**Target**: v0.3.0
**Estimated Effort**: 2-3 weeks

- GitOps integration (FluxCD, ArgoCD)
- Horizontal Pod Autoscaling based on queue depth
- Multi-tenancy with namespace isolation
- Custom Resource Definitions for complex workflows
- Prometheus metrics and Grafana dashboards
- Admission webhooks for validation

### 5. Performance & Scalability
**Target**: v0.4.0
**Estimated Effort**: 3-4 weeks

- Parallel disk conversion pipeline
- Delta migration support (incremental sync)
- Compression optimization (zstd tuning)
- Memory-mapped I/O for large VMs
- GPU passthrough preparation
- NUMA topology preservation

### 6. Security & Compliance
**Target**: v0.5.0
**Estimated Effort**: 2-3 weeks

- FIPS 140-2 compliance mode
- Encryption at rest for staged artifacts
- LUKS key escrow integration
- Audit logging with SIEM integration
- SOC 2 compliance features
- PCI-DSS migration workflows

### 7. Advanced Validation
**Target**: v0.3.0
**Estimated Effort**: 2 weeks

- Automated smoke testing (boot validation)
- Application-level health checks
- Performance regression detection
- Filesystem integrity verification
- Network connectivity validation
- Database connection testing (SQL Server, Oracle, PostgreSQL)

### 8. Disaster Recovery
**Target**: v0.4.0
**Estimated Effort**: 2-3 weeks

- Checkpoint/snapshot support during migration
- Automated rollback on failure
- Point-in-time recovery
- Multi-site replication
- Disaster recovery orchestration
- RTO/RPO monitoring

### 9. Multi-Hypervisor Support Expansion
**Target**: v0.5.0
**Estimated Effort**: 4-5 weeks

- XenServer/Citrix Hypervisor support
- Proxmox VE integration
- Oracle VM VirtualBox support
- Nutanix AHV support
- OpenStack integration enhancements
- VMware Cloud Foundation compatibility

### 10. Enterprise Integrations
**Target**: v0.6.0
**Estimated Effort**: 3-4 weeks

- ServiceNow integration (change management)
- Jira ticket automation
- Slack/Teams notifications
- Webhook-based event streaming
- CMDB synchronization
- License management system integration

---

## Prioritization Criteria

Features are prioritized based on:

1. **Business Value**: Impact on user productivity and enterprise adoption
2. **User Demand**: Community requests and customer feedback
3. **Implementation Complexity**: Development effort and testing requirements
4. **Dependencies**: Required infrastructure or external integrations
5. **Strategic Fit**: Alignment with product vision and roadmap

## Contributing to the Roadmap

We welcome community input on roadmap priorities:

- 🐛 **Report Issues**: [GitHub Issues](https://github.com/zyvorai/zyvor-h2kvm/issues)
- 💡 **Feature Requests**: [GitHub Discussions](https://github.com/zyvorai/zyvor-h2kvm/discussions)
- 🗳️ **Vote on Features**: Upvote issues/discussions you care about
- 📝 **Submit Proposals**: Create detailed feature proposals in `docs/roadmap/`

## Versioning Strategy

- **v0.x.x**: Active development, breaking changes possible
- **v1.0.0**: Production-ready, stable API, backward compatibility guarantees
- **v1.x.x**: Minor releases with new features, backward compatible
- **v2.0.0+**: Major releases with breaking changes, migration guides provided

---

**Last Updated**: 2026-03-29
**Roadmap Maintainers**: h2kvm core team
