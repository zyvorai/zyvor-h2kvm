# shellcheck shell=bash
# Shared by the k3s demo scripts: never install over, or remove, a cluster we did not create.
# K3S_ROOT prefixes every path checked here; the tests use it, leave it empty otherwise.

K3S_ROOT="${K3S_ROOT:-}"
K3S_MARKER="${K3S_ROOT}/var/lib/h2kvm/k3s-installed-by-h2kvm"

# Prints the first trace of an existing k3s or kubeadm install; fails if there is none.
existing_k8s_path() {
    local p
    for p in /etc/rancher/k3s /var/lib/rancher/k3s /usr/local/bin/k3s \
        /usr/local/bin/k3s-uninstall.sh /usr/local/bin/k3s-agent-uninstall.sh \
        /etc/systemd/system/k3s.service /etc/systemd/system/k3s-agent.service \
        /etc/kubernetes/admin.conf /etc/kubernetes/kubelet.conf; do
        if [ -e "${K3S_ROOT}${p}" ]; then
            echo "${p}"
            return 0
        fi
    done
    return 1
}

mark_k3s_installed() {
    mkdir -p "$(dirname "$K3S_MARKER")"
    date > "$K3S_MARKER"
}
