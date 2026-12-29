# Research: Kubernetes and AKS

Checked 28 Dec 2026. claim | number | URL

Kubernetes origin and what it does not do | 2014 | https://kubernetes.io/docs/concepts/overview/
Spec and status |  | https://kubernetes.io/docs/concepts/overview/working-with-objects/
Image tag default; digest fixed | latest | https://kubernetes.io/docs/concepts/containers/images/
Later layers rebuild when one changes |  | https://docs.docker.com/build/cache/
Microservices benefits and challenges |  | https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/microservices
Start with a monolith |  | https://martinfowler.com/bliki/MonolithFirst.html
StatefulSet identity, ordered start, headless Service |  | https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/
DaemonSet one per node |  | https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/
CronJob runs about once |  | https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/
Unreachable node wait before pod removal | 5 min | https://kubernetes.io/docs/concepts/architecture/nodes/
NodePort range | 30000 to 32767 | https://kubernetes.io/docs/concepts/services-networking/service/
Pods reach pods without NAT |  | https://kubernetes.io/docs/concepts/services-networking/
DNS search uses own namespace |  | https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/
RBAC only adds |  | https://kubernetes.io/docs/reference/access-authn-authz/rbac/
CNI Overlay recommended; kubenet retires | 31 Mar 2028 | https://learn.microsoft.com/en-us/azure/aks/concepts-network-cni-overview
Quickstart commands |  | https://learn.microsoft.com/en-us/azure/aks/learn/quick-kubernetes-deploy-cli
attach-acr gives AcrPull to kubelet identity |  | https://learn.microsoft.com/en-us/azure/aks/cluster-container-registry-integration
Azure Disk RWO, Files shared, reclaim Delete |  | https://learn.microsoft.com/en-us/azure/aks/concepts-storage
Entra, Azure RBAC, cluster and kubelet identity |  | https://learn.microsoft.com/en-us/azure/aks/concepts-identity
API server SLA | 99.95% / 99.9% | https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers
System pool nodes min / recommended | 2 / 3 | https://learn.microsoft.com/en-us/azure/aks/use-system-pools
Reserved CPU on 4 cores | 140 m | https://learn.microsoft.com/en-us/azure/aks/node-resource-reservations
HPA sync, scale rules, down window | 15 s; 100% or 4 pods; 300 s | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
Cluster autoscaler scan, unneeded | 10 s; 10 min | https://learn.microsoft.com/en-us/azure/aks/cluster-autoscaler
Upgrade order, no skipping, node skew | 3 minor | https://learn.microsoft.com/en-us/azure/aks/upgrade-aks-cluster
Document Intelligence analyze limit | 15 / s | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/service-limits
Check model en-US only |  | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-bank-check?view=doc-intel-4.0.0

Invented: Pine Shop, its traffic, image sizes, start times, 3 min per new node, all cheque volumes.
