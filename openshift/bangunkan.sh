#!/bin/bash
# Sandbox mematikan pod secara berkala. Jalankan sebelum demo/rekaman:
#   bash openshift/bangunkan.sh
set -e
oc scale deployment/db --replicas=1
oc rollout status deployment/db --timeout=300s
oc scale deployment/api deployment/web --replicas=2
oc scale deployment/adminer deployment/prometheus deployment/grafana --replicas=1
for d in api web adminer prometheus grafana; do
  oc rollout status "deployment/$d" --timeout=300s
done
oc get pods,hpa