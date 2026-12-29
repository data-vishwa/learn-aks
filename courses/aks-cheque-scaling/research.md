# Research: AKS and cheque processing

Checked 28 Dec 2026. claim | number | URL

Control plane parts and what they do |  | https://kubernetes.io/docs/concepts/overview/components/
Controllers compare desired and current state |  | https://kubernetes.io/docs/concepts/architecture/controller/
Restart backoff doubles, capped | 10 s to 5 min | https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/
Default termination grace | 30 s | https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/
Pending includes scheduling and image download |  | https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/
Failed readiness removes pod from Service; failed liveness restarts container |  | https://kubernetes.io/docs/concepts/workloads/pods/probes/
Rolling update defaults maxSurge / maxUnavailable | 25% / 25% | https://kubernetes.io/docs/concepts/workloads/controllers/deployment/
Ingress API frozen, Gateway recommended |  | https://kubernetes.io/docs/concepts/services-networking/ingress/
Secrets unencrypted in etcd by default |  | https://kubernetes.io/docs/concepts/configuration/secret/
Eviction order BestEffort, Burstable, Guaranteed |  | https://kubernetes.io/docs/concepts/workloads/pods/pod-qos/
CPU limit throttles, memory limit OOM kills |  | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/
HPA formula, sync 15 s, tolerance, scale-down window | ceil(n x real/target); 10%; 300 s | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
HPA scale-up default | 100% or 4 pods per 15 s | https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/
KEDA polling / cooldown / max | 30 s / 300 s / 100 | https://keda.sh/docs/2.17/reference/scaledobject-spec/
Service Bus scaler default messageCount; needs Manage rights | 5 | https://keda.sh/docs/2.17/scalers/azure-service-bus/
KEDA handles 0 to 1, HPA 1 to N |  | https://keda.sh/docs/latest/concepts/scaling-deployments/
AKS tiers SLA | 99.95% with zones, 99.9% without | https://learn.microsoft.com/en-us/azure/aks/free-standard-pricing-tiers
System pool minimum / recommended nodes; user pool can be zero | 2 / 3 | https://learn.microsoft.com/en-us/azure/aks/use-system-pools
Kube-reserved CPU on 4 cores | 140 m | https://learn.microsoft.com/en-us/azure/aks/node-resource-reservations
Cluster autoscaler scan, unneeded time, threshold | 10 s, 10 min, 0.5 | https://learn.microsoft.com/en-us/azure/aks/cluster-autoscaler
Autoscaler acts on pending pods; pool backoff | up to 30 min | https://learn.microsoft.com/en-us/azure/aks/cluster-autoscaler-overview
NAP default in AKS Automatic |  | https://learn.microsoft.com/en-us/azure/aks/node-auto-provisioning
No skipping minor versions unless LTS; node skew | 3 minor | https://learn.microsoft.com/en-us/azure/aks/upgrade-aks-cluster
Federated credentials per identity; pod token life | 20; 3600 s | https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview
KEDA guide role: Service Bus Data Owner |  | https://learn.microsoft.com/en-us/azure/aks/keda-workload-identity
Lock default / max | 1 min / 5 min | https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-transfers-locks-settlement
Max delivery count default | 10 | https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues
Duplicate detection window default / max | 10 min / 7 days | https://learn.microsoft.com/en-us/azure/service-bus-messaging/duplicate-detection
Analyze POST / GET limits S0, adjustable | 15 / 50 per s | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/service-limits
Polling: not more than once per 2 s; pattern | 2-5-13-34 | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/service-limits
Check model, en-US only, image size limits | 50 to 10,000 px | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/concept-bank-check?view=doc-intel-4.0.0
Check model fields |  | https://github.com/Azure-Samples/document-intelligence-code-samples/blob/main/schema/2024-11-30-ga/bank-check.md
Batch files per request; results after whole batch | 10,000 | https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/batch-analysis?view=doc-intel-4.0.0
Prebuilt / custom price per 1,000 pages (THIRD PARTY, verify on azure.com) | $10 / $30 | https://superdupr.com/blog/azure-document-intelligence-pricing
Container Apps supports KEDA scale rules |  | https://learn.microsoft.com/en-us/azure/container-apps/scale-app

## Our own numbers

Invented or assumed: 8 s per cheque, 4 at once, 3 min per new node, 4% review rate, 60 reviews an hour, 360m for own agents.
Surge timings come from `simulate.py` in this folder.
